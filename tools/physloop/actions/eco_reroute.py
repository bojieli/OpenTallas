#!/usr/bin/env python3
"""eco_reroute: PHYSLOOP action for class DRC-RESIDUAL (few markers, route otherwise complete).

ECO on the EXISTING routed database, no rebuild: copy -> rip the marker nets -> incremental GRT + detail route -> verify
(post_edit_drc: added markers against the seed, plus the full drt::check_drc count) and climb the ladder until 0 markers:
  nets  (the nets the markers name) -> box 0.5 um -> box 2 um (neighbours) -> move (shift unfixed std cells, legalise)
  -> clock (the marker nets including a clock net a marker names; re-routed clock = timing must be signed off again)
The input is never modified.  Everything is a report: no gate, no publication, no counting.

  eco_reroute.py classify --db R.odb --drc-rpt 5_route_drc.rpt --work DIR [--die D --type T]   -> DIR/phys_request.json
  eco_reroute.py run      --db R.odb [--drc-rpt R] --work DIR [--kit KITDIR] [--timing]        -> DIR/phys_response.json
                          [--keepouts BOXES.tsv [--keepout-bottom M1] [--keepout-top M9]] [--rip-nets NETS.txt]   (R37: boxes the re-route must stay out of; extra nets to rip)
  eco_reroute.py apply    --request phys_request.json --out DIR      (PHYSLOOP registry contract; exit 0 applied, 3 refused)
  eco_reroute.py verify   --db SEED.odb --edited E.odb --work DIR                              (control (a) / (b))
  eco_reroute.py plant    --db R.odb --work DIR                                                (control (b): planted short)
pass = router DRVs 0, 0 geometry shorts on all layers (short_scan.py, also required of an "already clean" seed), no marker added against the seed, no original marker left (post_edit_drc on a clean route reports a few
standalone-only markers, so the full count alone cannot be 0).
IMPROVED (T45-32, 12-11) = never APPLIED, exit 1: 0 added vs the seed, 0 geometry shorts, strictly fewer check_drc markers than the seed and a fresh whole-database drc_truth real 0; a pointer to a better database, booked only after an independent fresh drc_truth; every router residual is listed with its check_drc agreement.
exit 0 = pass (verify: 0 added) / request written or none needed, 1 = markers remain (STUCK) / added (apply: 3), 2 = error.
M4 deck line-end markers (merged_drc M4.S.3/4/5) are not router markers: that ladder is tools/die_plan/m4_tip_repair.py."""
import argparse, collections, hashlib, json, os, re, shlex, shutil, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent / "die_plan"))
from post_edit_drc import drc_markers          # noqa: E402
import post_edit_drc                           # noqa: E402
import drc_truth                               # noqa: E402
import eco_loop                                # noqa: E402

OR = post_edit_drc.OR
MAX_MARKERS = 50
CLASSES = ("DRC-RESIDUAL", "DRC-PG", "DRC-VIEW-PIN")
ROUTED = ("6_final.odb", "5_2_route.odb", "5_route.odb")
LADDER = [("nets", "nets", 0.0), ("box0.5", "box", 0.5), ("box2", "box", 2.0), ("move", "move", 0.5), ("clock", "nets", 0.0)]
# WIDE BOX RUNGS (QC-SWEEP-FIX 12-12, COORD): box4 / box8 rip every signal net within 4 / 8 um of a marker.  OPT-IN: they are NOT in the default --rungs
# (LADDER is the default ladder); name them in --rungs to use them, e.g. --rungs nets,box0.5,box2,box4,box8.  They run after box2 and before move/clock.
# The 8 um rung can ADD standalone check_drc markers (router status stays REFUSED, 'added vs seed' > 0) while a fresh whole-database drc_truth says real 0
# (sta_cland_w515_s_s10: box4 left 1 real marker, box8 removed it and added 6 artifact-class standalone markers).  The judge is a fresh drc_truth of
# rung_box8/edited.odb, never the REFUSED status alone; the tool prints that drc_truth number for the wide rungs (refused_truth_note).
WIDE_RUNGS = [("box4", "box", 4.0), ("box8", "box", 8.0)]
ALL_RUNGS = LADDER[:3] + WIDE_RUNGS + LADDER[3:]


def rung_list(spec):
    """--rungs spec (comma list) -> [(name, mode, margin_um)] in ladder order, wide rungs only when named"""
    names = [x for x in spec.split(",") if x]
    return [x for x in ALL_RUNGS if x[0] in names]


def refused_truth_note(name, added, real):
    """the line for a wide rung that cleared every original marker with no router DRV and no short but ADDED standalone markers"""
    if real < 0:
        return "ECO_WIDE rung %s: %d standalone markers added vs seed, fresh drc_truth NOT MEASURED: status stays REFUSED" % (name, added)
    return ("ECO_WIDE rung %s: %d standalone markers added vs seed, fresh drc_truth real %d: tool status stays REFUSED; the judge is a fresh "
            "drc_truth of rung_%s/edited.odb (real %s)" % (name, added, real, name, "0 = DRC clean" if real == 0 else ">0 = not clean"))


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def parse_markers(text):
    """TritonRoute report -> [{rule, srcs, bbox_um, layer}]"""
    out = []
    for e in text.split("violation type: ")[1:]:
        rule = e.split("\n", 1)[0].strip()
        s = re.search(r"srcs:\s*(.*)", e)
        b = re.search(r"bbox\s*=\s*\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*-\s*\(\s*([-\d.]+),\s*([-\d.]+)\s*\)\s*on Layer\s+(\S+)", e)
        if b:
            out.append({"rule": rule, "srcs": s.group(1).split() if s else [], "bbox_um": [float(b.group(i)) for i in range(1, 5)],
                        "layer": b.group(5)})
    return out


def write_marks(path, markers):
    seen, lines = set(), []
    for m in markers:
        k = (m["layer"], tuple(m["bbox_um"]), tuple(m["srcs"]))
        if k not in seen:
            seen.add(k)
            lines.append("\t".join([m["layer"]] + ["%.4f" % v for v in m["bbox_um"]] + [" ".join(m["srcs"])]))
    Path(path).write_text("".join(x + "\n" for x in lines))
    return len(lines)


def layer_level(name):
    """routing level of a layer name M1..M13 (exactly, no blanks / case / suffix), else None"""
    m = re.fullmatch(r"M([1-9]|1[0-3])", name or "")
    return int(m.group(1)) if m else None


def env_ok(a):
    """OT_HEI_* may be read: the repair route (run / apply) started by an operator; NEVER on the far side of a remote apply (apply --local):
    there the ssh / ot-run shell's own environment is not the operator's choice, only the forwarded flags count"""
    return getattr(a, "op", "run") in ("run", "apply") and not getattr(a, "local", False)


def allow_arg(a, env=True):
    """the above-M9 exception: --allow-above-m9, else (env=True) OT_HEI_ALLOW_ABOVE_M9; blank = unset"""
    v = (getattr(a, "allow_above_m9", None) or "").strip()
    if not v and env:
        v = (os.environ.get("OT_HEI_ALLOW_ABOVE_M9") or "").strip()
    return v


def max_layer_arg(a, env=True):
    """(value, source) of the routing-ceiling override: --max-layer, else (env=True: the repair route only, run / apply) OT_HEI_MAX_LAYER.
    Blank / whitespace-only = unset.  OT_HEI_MAX_LAYER is PROCESS-WIDE: a stray export in an operator shell would change every repair run
    started from it, so it is read only for the repair route (run / apply), never for classify / verify / plant, and every run prints and
    records the ceiling it used (ECO_REROUTE ceiling ... / response tool.ceiling)."""
    v = (getattr(a, "max_layer", None) or "").strip()
    if v:
        return v, "--max-layer"
    v = (os.environ.get("OT_HEI_MAX_LAYER") or "").strip() if env else ""
    return (v, "OT_HEI_MAX_LAYER") if v else ("", "")


class Kit:
    """image, routing layers and DRT args of the kit that made the database (defaults when no --kit)"""
    def __init__(self, kit, image, max_layer=None, max_layer_src="--max-layer", allow_above_m9=""):
        self.dir = Path(kit).resolve() if kit else None
        # routing ceiling override (max_layer_arg(): --max-layer, else OT_HEI_MAX_LAYER on the repair route); see ceiling()
        self.max_layer = (max_layer or "").strip()
        self.max_layer_src = max_layer_src if self.max_layer else ""
        self.allow_above_m9 = (allow_above_m9 or "").strip()
        self.image = image or (eco_loop.kit_image(self.dir) if self.dir else "openroad/orfs:asap7lock")
        self.vars = {}
        if self.dir:
            names = "FASTROUTE_TCL MIN_ROUTING_LAYER MAX_ROUTING_LAYER VIA_IN_PIN_MIN_LAYER VIA_IN_PIN_MAX_LAYER MIN_CLK_ROUTING_LAYER ROUTING_LAYER_ADJUSTMENT SET_RC_TCL RCX_RULES TC_LIB_FILES BC_LIB_FILES".split()
            sh = "source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; for v in %s; do echo \"$v=$(make --no-print-directory -s -C /OpenROAD-flow-scripts/flow DESIGN_CONFIG=/work/config.mk print-$v 2>/dev/null | sed -n \"s/^$v *[:=] *//p\" | tail -n 1)\"; done" % " ".join(names)
            txt = subprocess.run(["docker", "run", "--rm", "--network", "none", "-v", "%s:/work:ro" % self.dir, self.image, "bash", "-lc", sh],
                                 capture_output=True, text=True, check=True).stdout
            self.vars = dict(x.split("=", 1) for x in txt.splitlines() if "=" in x and x.split("=", 1)[0] in names)

    def ceiling(self):
        """(layer, source) of the routing ceiling: config.mk's MAX_ROUTING_LAYER, unless --max-layer / OT_HEI_MAX_LAYER RAISES it, e.g. for a
        database that already carries wires above it (hd_lep0N_w 12-17: a stage-2 clock ECO left M9 guides on an M8 kit -> DRT-0155 on
        every rung).  Refused (ValueError, loud): a value that is not exactly M1..M13; above M9 unless the exception (--allow-above-m9 /
        OT_HEI_ALLOW_ABOVE_M9=<unit-or-1>) is also given (M10+ belong to the die: owner 12-08 stack rule); below config.mk's MAX_ROUTING_LAYER
        (raise only) or below MIN_ROUTING_LAYER; any override on a Kit without routing layers (no --kit: nothing to raise)."""
        top = self.vars.get("MAX_ROUTING_LAYER", "")
        if not self.max_layer:
            return top, "config.mk"
        bad = "eco_reroute: %s=%r refused: " % (self.max_layer_src, self.max_layer)
        if not self.vars.get("MIN_ROUTING_LAYER"):
            raise ValueError(bad + "no kit routing layers to raise (run with --kit); the session would use the tcl's default ceiling")
        lv, kv, mv = layer_level(self.max_layer), layer_level(top), layer_level(self.vars.get("MIN_ROUTING_LAYER", ""))
        if lv is None:
            raise ValueError(bad + "not a routing layer name M1..M13")
        allow = self.allow_above_m9
        if lv > 9 and not allow:
            raise ValueError(bad + "above M9 needs --allow-above-m9 / OT_HEI_ALLOW_ABOVE_M9=<unit-or-1> as well")
        if kv is None or lv < kv:
            raise ValueError(bad + "below config.mk's MAX_ROUTING_LAYER %s (the override only raises the ceiling)" % (top or "(none)"))
        if mv is not None and lv < mv:
            raise ValueError(bad + "below MIN_ROUTING_LAYER %s" % self.vars["MIN_ROUTING_LAYER"])
        return self.max_layer, "%s (config.mk %s)%s" % (self.max_layer_src, top, " OT_HEI_ALLOW_ABOVE_M9=%s" % allow if lv > 9 else "")

    def env(self):
        v, e = self.vars, {}
        if v.get("MIN_ROUTING_LAYER"):
            top, src = self.ceiling()
            e.update(ER_MIN_LAYER=v["MIN_ROUTING_LAYER"], ER_MAX_LAYER=top, MIN_ROUTING_LAYER=v["MIN_ROUTING_LAYER"], MAX_ROUTING_LAYER=top,
                     ER_MAX_LAYER_SRC=src)
        if v.get("FASTROUTE_TCL"):          # the variables a platform FASTROUTE_TCL reads (as eco2_run.sh)
            e.update(ER_FASTROUTE_TCL=v["FASTROUTE_TCL"], MIN_CLK_ROUTING_LAYER=v.get("MIN_CLK_ROUTING_LAYER") or v.get("MIN_ROUTING_LAYER", "M2"),
                     ROUTING_LAYER_ADJUSTMENT=v.get("ROUTING_LAYER_ADJUSTMENT", ""))
        a = []
        for k, f in (("VIA_IN_PIN_MIN_LAYER", "-via_in_pin_bottom_layer"), ("VIA_IN_PIN_MAX_LAYER", "-via_in_pin_top_layer")):
            if v.get(k):
                a += [f, v[k]]
        e["ER_DRT_ARGS"] = " ".join(a)
        return e


def session(kit, db, out, mode, a, extra=None):
    """one OpenROAD session of eco_reroute.tcl; db -> out/{edited.odb,drt.rpt,facts.tsv,session.log}"""
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "eco_reroute.tcl", out / "eco_reroute.tcl")
    shutil.copy2(HERE.parent.parent / "die_plan" / "clk_freeze.tcl", out / "clk_freeze.tcl")
    # S81-LEAF-OVF F5: the die pad keepout of a block routed with it (eco_reroute.tcl ot_pad_eco_begin / _end; other blocks: no-op)
    shutil.copy2(HERE.parent.parent / "die_plan" / "pad_keepout.tcl", out / "pad_keepout.tcl")
    db = Path(db).resolve()
    env = dict(kit.env(), ER_DB="/db/" + db.name, ER_OUT="/out", ER_MODE=mode, ER_THREADS=str(a.threads), **(extra or {}))
    # R37 (HEAD die clock spots, QC clock/reset pads): keepout boxes the incremental route must not enter, and extra nets to rip without a marker
    if getattr(a, "keepouts", None):
        shutil.copy2(a.keepouts, out / "keepouts.tsv")
        env["ER_KEEPOUTS"] = "/out/keepouts.tsv"
        env["ER_KEEPOUT_TOP"] = getattr(a, "keepout_top", None) or "M9"
        env["ER_KEEPOUT_BOTTOM"] = getattr(a, "keepout_bottom", None) or "M1"
    if getattr(a, "rip_nets", None):
        shutil.copy2(a.rip_nets, out / "rip_nets.txt")
        env["ER_RIPNETS"] = "/out/rip_nets.txt"
    if getattr(a, "thaw_nets", None):
        shutil.copy2(a.thaw_nets, out / "thaw.txt")
        env["ER_THAW"] = "/out/thaw.txt"
    sdc = Path(getattr(a, "sdc", None) or "")
    if sdc.is_file() and kit.vars.get("TC_LIB_FILES") and mode not in ("facts", "plant"):
        shutil.copy2(sdc, out / "kit.sdc")
        env.update(ER_SDC="/out/kit.sdc", ER_LIBS=kit.vars["TC_LIB_FILES"])
    cmd = ["docker", "run", "--rm", "--network", "none", "--cpus=%s" % a.threads, "--memory=%sg" % a.mem, "--memory-swap=%sg" % a.mem,
           "--user", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/db:ro" % db.parent, "-v", "%s:/out" % out]
    if kit.dir:
        cmd += ["-v", "%s:/work:ro" % kit.dir]
    for k, v in env.items():
        cmd += ["-e", "%s=%s" % (k, v)]
    cmd += [kit.image, OR, "-threads", str(a.threads), "-no_init", "-exit", "/out/eco_reroute.tcl"]
    with open(out / "session.log", "w") as f:
        rc = subprocess.run(cmd, stdout=f, stderr=subprocess.STDOUT).returncode
    log = (out / "session.log").read_text(errors="replace")
    return rc, log


def short_scan(kit, db, out, a):
    """geometry short scan of db on all layers (short_scan.py) -> its report, or {"error": ...} when it could not be measured.
    The router's own count is not enough: an ECO route that reported 0 violations carried 6 clock-vs-data M2 shorts, the clock nets
    being held on their pre-ECO fixed wires (DRC-INTEG 12-05, record c72dabec9742)."""
    out, db = Path(out).resolve(), Path(db).resolve()
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "short_scan.py", out / "short_scan.py")
    shutil.copy2(HERE.parent.parent / "die_plan" / "odb_short_scan.py", out / "odb_short_scan.py")
    rep = out / "short_scan.json"
    if rep.is_file():
        rep.unlink()
    cmd = ["docker", "run", "--rm", "--network", "none", "--memory=%sg" % a.mem, "--memory-swap=%sg" % a.mem, "--user", "%d:%d" % (os.getuid(), os.getgid()),
           "-v", "%s:/db:ro" % db.parent, "-v", "%s:/out" % out, "-e", "SS_DB=/db/" + db.name, "-e", "SS_OUT=/out/short_scan.json",
           kit.image, OR, "-python", "-no_init", "-exit", "/out/short_scan.py"]
    p = subprocess.run(cmd, capture_output=True, text=True)
    (out / "short_scan.log").write_text(p.stdout + p.stderr)
    if p.returncode not in (0, 1) or not rep.is_file():          # 1 = scanned, shorts found
        return {"error": "short scan rc %d (%s/short_scan.log)" % (p.returncode, out)}
    return json.loads(rep.read_text())


def verify_pins(kit, db, out, a, before_db):
    """--verify-pins: every pin of the listed instances must be on a net whose wire touches it (verify_pins.py); the leaf nets of --thaw-nets get
    their wire length before / after.  -> dict(ok, clones, clones_ok, pins, pins_ok, expected, open, lens) or {"error": ...}"""
    out, db = Path(out).resolve(), Path(db).resolve()
    shutil.copy2(HERE / "verify_pins.py", out / "verify_pins.py")
    shutil.copy2(a.verify_pins, out / "vp_insts.txt")
    env = ["-e", "VP_DB=/db/" + db.name, "-e", "VP_INSTS=/out/vp_insts.txt", "-e", "VP_OUT=/out/verify_pins.json"]
    mounts = ["-v", "%s:/db:ro" % db.parent, "-v", "%s:/out" % out]
    if getattr(a, "thaw_nets", None):
        shutil.copy2(a.thaw_nets, out / "vp_len_nets.txt")
        bdb = Path(before_db).resolve()
        env += ["-e", "VP_LEN_NETS=/out/vp_len_nets.txt", "-e", "VP_BEFORE_DB=/bdb/" + bdb.name]
        mounts += ["-v", "%s:/bdb:ro" % bdb.parent]
    rep = out / "verify_pins.json"
    if rep.is_file():
        rep.unlink()
    cmd = ["docker", "run", "--rm", "--network", "none", "--memory=%sg" % a.mem, "--memory-swap=%sg" % a.mem, "--user", "%d:%d" % (os.getuid(), os.getgid())] + mounts + env + \
          [kit.image, OR, "-python", "-no_init", "-exit", "/out/verify_pins.py"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    (out / "verify_pins.log").write_text(r.stdout + r.stderr)
    if r.returncode != 0 or not rep.is_file():
        return {"error": "verify_pins rc %d (%s/verify_pins.log)" % (r.returncode, out)}
    j = json.loads(rep.read_text())
    expected = len([l for l in Path(a.verify_pins).read_text().splitlines() if l.strip() and not l.startswith("#")])
    j["expected"] = expected
    j["ok"] = bool(expected) and j["clones"] == expected and j["clones_ok"] == expected and j["pins_ok"] == j["pins"] and j["pins"] > 0
    print("VERIFY_PINS clones connected %d/%d pins %d/%d (expected clones %d) %s" % (j["clones_ok"], j["clones"], j["pins_ok"], j["pins"], expected, "OK" if j["ok"] else "FAIL"), flush=True)
    for l in j.get("lens", []):
        print("VERIFY_LEN %s before %s after %s changed %s" % (l["net"], l["before"], l["after"], l["changed"]), flush=True)
    return j


def short_markers(ss):
    """short-scan examples in the marker form of parse_markers()"""
    return [{"rule": "Geometry Short", "layer": e["layer"], "bbox_um": e["bbox_um"], "srcs": ["net:" + n for n in e["nets"]]} for e in ss.get("examples", [])]


def full_check(kit, db, a):
    return post_edit_drc.check(str(Path(db).resolve()), kit.image, str(a.threads), str(a.mem))


def still_there(markers, originals):
    """markers of a full check that sit on an original route marker (same layer, same rule, boxes intersect).  T45-30 (LAUNCH-PREFLIGHT 12-11): the
    rule must match too; a different rule at the same layer and box is a different marker (the original is gone, the new one counts as added).
    A marker that carries no rule (hand-made rows) is matched on layer and box only, as before."""
    def hit(a, b):
        p, q = a["bbox_um"], b["bbox_um"]
        if a.get("rule") is not None and b.get("rule") is not None and a["rule"] != b["rule"]:
            return False
        return a["layer"] == b["layer"] and p[0] <= q[2] and q[0] <= p[2] and p[1] <= q[3] and q[1] <= p[3]
    return [m for m in markers if any(hit(m, o) for o in originals)]


def totals(text):
    return dict(collections.Counter(m["rule"] + " " + m["layer"] for m in parse_markers(text)))


def route_report_markers(path):
    """-> (markers, note) of the router's DRC report named by --drc-rpt.  A report that is missing or empty gives ([], note): never a crash, and
    never a silent narrowing (see accounting_originals)."""
    if not path:
        return [], "no route report given"
    f = Path(path)
    if not f.is_file():
        return [], "route report %s is missing" % path
    ms = parse_markers(f.read_text(errors="replace"))
    return ms, ("" if ms else "route report %s has no markers (empty)" % path)


def accounting_originals(route_ms, seed_ms, short_ms):
    """-> (originals, basis): the markers 'original left' is counted against.  T45-31 (HEAD-FIX hd_st_n3_turn / transit refusals 12-11): with an empty
    or missing route report (or --rip-only) the old code fell back to the 2 geometry shorts, so 'original left 0' meant 'those 2 are gone' while
    90 check_drc markers of the seed stood.  Order: the router report, else the seed's own check_drc markers, else the geometry shorts."""
    if route_ms:
        return list(route_ms), "route-report"
    if seed_ms:
        return list(seed_ms), "seed-check_drc"
    return list(short_ms), "geometry-shorts"


def residual_agreement(drt_ms, check_ms):
    """every router (detail route) residual with whether the independent check_drc of the same database also marks it (same layer, boxes intersect;
    same_rule says the rule names agree too)"""
    out = []
    for m in drt_ms:
        p = m["bbox_um"]
        hits = [c for c in check_ms if c["layer"] == m["layer"] and p[0] <= c["bbox_um"][2] and c["bbox_um"][0] <= p[2] and p[1] <= c["bbox_um"][3] and c["bbox_um"][1] <= p[3]]
        out.append({"rule": m["rule"], "layer": m["layer"], "bbox_um": m["bbox_um"], "check_drc_agrees": bool(hits),
                    "same_rule": any(c["rule"] == m["rule"] for c in hits)})
    return out


def pick_improved(passes, seed_check_n):
    """the pass that qualifies for IMPROVED (never APPLIED): no marker added against the seed, 0 geometry shorts, strictly fewer check_drc markers than
    the seed's own check_drc; of several the one with the fewest markers (first on a tie).  None when no pass qualifies."""
    best = None
    for p in passes:
        n = p.get("check_drc_markers")
        if p.get("added_vs_seed") == 0 and p.get("geometry_shorts") == 0 and isinstance(n, int) and 0 <= n < seed_check_n and p.get("edited"):
            if best is None or n < best["check_drc_markers"]:
                best = p
    return best


def classify_facts(rows):
    """marker facts -> class per marker, by the PHYSLOOP table"""
    out = []
    for r in rows:
        kinds = r["kinds"]
        if r["macros"] and any(k.endswith(":macro") or k in ("net:signal-macro", "obstruction") or k.startswith("blockage") for k in kinds):
            c = "DRC-VIEW-PIN"
        elif "net:pg" in kinds:
            c = "DRC-PG"
        else:
            c = "DRC-RESIDUAL"
        out.append(c)
    return out


def facts(kit, db, markers, out, a):
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    write_marks(out / "marks.tsv", markers)
    rc, log = session(kit, db, out, "facts", a, {"ER_MARKS": "/out/marks.tsv"})
    if rc:
        raise SystemExit("eco_reroute: facts session rc %d (%s/session.log)" % (rc, out))
    rows = []
    for l in (out / "facts.tsv").read_text().splitlines():
        k, layer, x0, y0, x1, y1, kinds, macros, fixed, movable, nets = (l.split("\t") + [""] * 11)[:11]
        rows.append({"layer": layer, "bbox_um": [float(x0), float(y0), float(x1), float(y1)], "kinds": [x for x in kinds.split(",") if x],
                     "macros": [x for x in macros.split(",") if x], "fixed_cells": int(fixed or 0), "movable_cells": int(movable or 0),
                     "nets": [x for x in nets.split(",") if x]})
    return rows


def cmd_classify(a):
    work = Path(a.work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    text = Path(a.drc_rpt).read_text(errors="replace")
    ms = parse_markers(text)
    if not ms:
        print("CLASSIFY markers 0: no request")
        return 0
    req = {"schema": "physloop.request.v1", "die": a.die, "type": a.type, "plan": "", "iter": 0,
           "kit": {"host": os.uname().nodename, "dir": str(a.kit or ""), "stage": "route", "db": str(Path(a.db).resolve()), "db_sha": sha(a.db), "rt": ""},
           "sensor": {"kind": "drt", "reports": [{"path": str(Path(a.drc_rpt).resolve()), "sha": sha(a.drc_rpt)}], "overflow_total": 0,
                      "markers_total": len(ms), "by_rule": totals(text)}, "requests": []}
    if len(ms) > MAX_MARKERS:
        req["requests"].append({"id": "p001", "class": "DRC-MASS", "action": "congestion-reclassify", "evidence": {}, "ask": {}, "alternatives": []})
    else:
        kit = Kit(a.kit, a.image, *max_layer_arg(a, env=False), allow_arg(a, env=False))
        rows = facts(kit, a.db, ms, work / "facts", a)
        by = collections.defaultdict(list)
        for m, r, c in zip(ms, rows, classify_facts(rows)):
            by[c].append({"rule": m["rule"], "layer": m["layer"], "bbox_um": m["bbox_um"],
                          "shapes": {"srcs": m["srcs"], "kinds": r["kinds"], "macros": r["macros"], "fixed_cells": r["fixed_cells"], "movable_cells": r["movable_cells"]}})
        for i, (c, mk) in enumerate(sorted(by.items())):
            bb = [min(x["bbox_um"][0] for x in mk), min(x["bbox_um"][1] for x in mk), max(x["bbox_um"][2] for x in mk), max(x["bbox_um"][3] for x in mk)]
            req["requests"].append({"id": "p%03d" % (i + 1), "class": c, "region": {"bbox_um": bb}, "evidence": {"markers": mk}, "action": "eco_reroute",
                                    "ask": {}, "alternatives": []})
    (work / "phys_request.json").write_text(json.dumps(req, indent=1) + "\n")
    print("CLASSIFY markers %d classes %s -> %s" % (len(ms), {r["class"]: len(r["evidence"].get("markers", [])) for r in req["requests"]}, work / "phys_request.json"))
    return 0


def timing(kit, db, sdc, out, a):
    """TT setup / FF hold WNS (ps) on the kit SDC + in-session extraction; information only"""
    out = Path(out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    shutil.copy2(HERE / "timing.tcl", out / "timing.tcl")
    res = {}
    for name, libs, delay in (("tt_setup", "TC_LIB_FILES", "max"), ("ff_hold", "BC_LIB_FILES", "min")):
        if not (kit.vars.get(libs) and kit.vars.get("RCX_RULES") and kit.vars.get("SET_RC_TCL") and sdc):
            return {"note": "not measured: kit libs / RCX rules / SDC not available"}
        db, s = Path(db).resolve(), Path(sdc).resolve()
        cmd = ["docker", "run", "--rm", "--network", "none", "--memory=%sg" % a.mem, "--user", "%d:%d" % (os.getuid(), os.getgid()),
               "-v", "%s:/db:ro" % db.parent, "-v", "%s:/sdc:ro" % s.parent, "-v", "%s:/out" % out, "-v", "%s:/work:ro" % kit.dir]
        for k, v in (("ER_LIBS", kit.vars[libs]), ("ER_DB", "/db/" + db.name), ("ER_SDC", "/sdc/" + s.name), ("ER_DELAY", delay),
                     ("ER_SETRC", kit.vars["SET_RC_TCL"]), ("ER_RCX", kit.vars["RCX_RULES"])):
            cmd += ["-e", "%s=%s" % (k, v)]
        p = subprocess.run(cmd + [kit.image, OR, "-threads", str(a.threads), "-no_init", "-exit", "/out/timing.tcl"], capture_output=True, text=True)
        (out / (name + ".log")).write_text(p.stdout + p.stderr)
        m = re.search(r"ER TIMING \w+ wns (\S+) tns (\S+)", p.stdout)
        res[name] = {"wns_ps": float(m.group(1)), "tns_ps": float(m.group(2))} if m else {"error": "rc %d (%s)" % (p.returncode, out / (name + ".log"))}
    return res


def cmd_run(a):
    work = Path(a.work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    req_sha, rid = "", "p001"
    if a.request:
        r = json.loads(Path(a.request).read_text())
        req_sha, rid = sha(a.request), r["requests"][0]["id"]
        a.db = a.db or r["kit"]["db"]
        if os.path.basename(a.db or "") not in ROUTED and "--db" not in sys.argv:
            a.db = kit_files(a.kit or r["kit"]["dir"])[0]
        if not a.db:
            raise SystemExit("eco_reroute: the request's kit has no routed database")
        a.drc_rpt = a.drc_rpt or r["sensor"]["reports"][0]["path"]
        a.kit = a.kit or r["kit"]["dir"] or None
    if a.kit and not a.sdc:
        a.sdc = kit_files(a.kit)[2] or None
    before = sha(a.db)
    seed = work / "seed.odb"
    if not seed.is_file():
        shutil.copy2(a.db, seed)
    kit = Kit(a.kit, a.image, *max_layer_arg(a, env=env_ok(a)), allow_arg(a, env=env_ok(a)))
    # a refused override (also: an override with no kit layers) stops here, before any session
    ceiling = list(kit.ceiling()) if (getattr(kit, "vars", {}).get("MIN_ROUTING_LAYER") or getattr(kit, "max_layer", "")) else None
    if ceiling:
        print("ECO_REROUTE ceiling %s from %s" % tuple(ceiling), flush=True)
    cached = work / "seed_check.rpt"          # of work/seed.odb, only ever written here: a re-run in the same --work keeps it
    seed_rpt = cached.read_text() if cached.is_file() else full_check(kit, seed, a)
    cached.write_text(seed_rpt)
    route_ms, route_note = route_report_markers(a.drc_rpt)
    seed_ms = parse_markers(seed_rpt)
    if route_note:
        print("SEED NOTE: %s; 'original left' is counted against the seed's own check_drc markers (%d)" % (route_note, len(seed_ms)), flush=True)
    # the router's own report is the DRC of record; a standalone check_drc also marks same-net line ends on a clean route
    # (post_edit_drc), so without a report the check's markers are the originals
    originals = [] if getattr(a, "rip_only", False) else (route_ms or parse_markers(seed_rpt))     # --rip-only: the --rip-nets are the whole job, no marker is a target
    targets = list(originals)
    seed_ss = None
    if not originals:                       # a route that claims 0 markers is believed only with a clean geometry scan
        seed_ss = short_scan(kit, seed, work / "seed_shorts", a)
        originals = short_markers(seed_ss)
        targets = list(originals)
    acct, acct_basis = accounting_originals(route_ms, seed_ms, originals)
    res = {"seed": {"original_basis": acct_basis, "geometry_shorts": None if seed_ss is None else seed_ss.get("shorts", seed_ss.get("error")), "db": str(a.db), "sha": before, "route_report_markers": len(route_ms), "check_drc_markers": len(parse_markers(seed_rpt)),
                    "by_rule": totals(seed_rpt)}, "passes": []}
    print("SEED route report %d, check_drc %d %s" % (len(route_ms), len(parse_markers(seed_rpt)), totals(seed_rpt)), flush=True)
    if seed_ss is not None and "error" in seed_ss:
        status, reason = "REFUSED", "SHORT-SCAN-FAILED: " + seed_ss["error"]
    elif not originals and not getattr(a, "rip_nets", None):
        status, reason = "ALREADY", "seed has 0 markers and 0 geometry shorts"
    elif len(originals) > MAX_MARKERS:
        status, reason = "REFUSED", "NOT-MY-CLASS"
    else:
        status, reason = "REFUSED", "STUCK"
        best_db, best_n = seed, len(originals)
        for name, mode, margin in rung_list(a.rungs):
            d = work / ("rung_" + name)
            d.mkdir(exist_ok=True)
            write_marks(d / "marks.tsv", targets)
            shutil.copy2(best_db, d / "in.odb")
            rc, log = session(kit, d / "in.odb", d, mode, a, {"ER_MARKS": "/out/marks.tsv", "ER_MARGIN_UM": str(margin), "ER_END_ITER": str(a.end_iter),
                                                              **({"ER_RIP_MARKER_CLOCK": "1"} if name == "clock" else {})})
            m = re.search(r"^ER RESULT (.*)$", log, re.M)
            p = {"rung": name, "rc": rc, "session": m.group(1) if m else "", "dir": str(d)}
            res["passes"].append(p)
            if rc or not (d / "edited.odb").is_file():
                print("RUNG %s: no result rc %d %s" % (name, rc, p["session"]), flush=True)
                (d / "in.odb").unlink()
                continue
            new = full_check(kit, d / "edited.odb", a)
            (d / "check.rpt").write_text(new)
            added = drc_markers(new) - drc_markers(seed_rpt)
            dm = re.search(r"drvs (\d+)", p["session"])
            n, drvs = len(parse_markers(new)), int(dm.group(1)) if dm else -1
            added_n, orig_left = sum(added.values()), still_there(parse_markers(new), acct)
            ss = short_scan(kit, d / "edited.odb", d, a)
            shorts = ss.get("shorts", -1)                  # -1 = not measured: never a pass
            p.update(geometry_shorts=shorts, short_scan_error=ss.get("error", ""))
            pins_ok = True
            if getattr(a, "verify_pins", None):
                vp = verify_pins(kit, d / "edited.odb", d, a, a.db)
                p["pins"] = {k: v for k, v in vp.items() if k != "lens"}
                p["lens"] = vp.get("lens", [])
                pins_ok = bool(vp.get("ok"))
            p.update(drt_drvs=drvs, check_drc_markers=n, added_vs_seed=added_n, original_left=len(orig_left), by_rule=totals(new), edited=str(d / "edited.odb"))
            (d / "in.odb").unlink()
            print("RUNG %s: drt %d, check_drc %d, added vs seed %d, original left %d (of %s), geometry shorts %d | %s" % (name, drvs, n, added_n, len(orig_left), acct_basis, shorts, p["session"]), flush=True)
            truth_ok = True
            if name in dict((w[0], w) for w in WIDE_RUNGS) and drvs == 0 and not orig_left and shorts == 0 and added_n > 0:
                try:
                    wtr = drc_truth.run(d / "edited.odb", kit.image, a.threads, a.mem)
                    p.update(drc_truth={k: v for k, v in wtr.items() if k not in ("real_first", "real_all")}, real_candidates=wtr["real_candidates"])
                    wreal = wtr["real_candidates"]
                except Exception as exc:  # noqa: BLE001 - not measured is never a pass
                    p.update(drc_truth_error="%s: %s" % (type(exc).__name__, str(exc)[:160]), real_candidates=-1)
                    wreal = -1
                print(refused_truth_note(name, added_n, wreal), flush=True)
            if drvs == 0 and added_n == 0 and not orig_left and shorts == 0:
                # DRC-TRUTH 12-08: an ABSOLUTE count of the edited database; a pass needs 0 real candidates (class A / B artifacts are not)
                try:
                    tr = drc_truth.run(d / "edited.odb", kit.image, a.threads, a.mem)
                    p.update(drc_truth={k: v for k, v in tr.items() if k not in ("real_first", "real_all")}, real_candidates=tr["real_candidates"])
                    truth_ok = tr["real_candidates"] == 0
                except Exception as exc:  # noqa: BLE001 - not measured is never a pass
                    p.update(drc_truth_error="%s: %s" % (type(exc).__name__, str(exc)[:160]), real_candidates=-1)
                    truth_ok = False
                print("RUNG %s: absolute count: %s" % (name, p.get("drc_truth_error") or "class A %d class B %d real %d" % (tr["class_a"], tr["class_b"], tr["real_candidates"])), flush=True)
            if drvs == 0 and added_n == 0 and not orig_left and shorts == 0 and truth_ok and pins_ok:
                status, reason, best_db, best_n = "APPLIED", "0 route markers, 0 added, 0 geometry shorts, 0 real candidates at rung " + name, d / "edited.odb", 0
                break
            drt_ms = parse_markers((d / "drt.rpt").read_text(errors="replace") if (d / "drt.rpt").is_file() else "")
            left = drt_ms + still_there(parse_markers(new), originals) + parse_markers("".join(post_edit_drc.raw_entries(new, added))) + short_markers(ss)
            if left:
                targets = left
            score = max(drvs, len(orig_left) + added_n, shorts, p.get("real_candidates", 0)) if shorts >= 0 else -1
            if score >= 0 and score < best_n:
                best_db, best_n = d / "edited.odb", score
        res["best"] = {"db": str(best_db), "markers": best_n}
        if status != "APPLIED":
            # IMPROVED (T45-32, COORD 12-11): fewer markers, nothing added, no shorts, and a fresh whole-database drc_truth with 0 real candidates.  A pointer
            # to a better database, NEVER a sign-off and never counted as APPLIED (exit 1): it is booked only after an independent fresh drc_truth of
            # the whole edited database shows real = 0.
            imp = pick_improved(res["passes"], len(seed_ms))
            if imp is not None:
                try:
                    tr = drc_truth.run(Path(imp["edited"]), kit.image, a.threads, a.mem)
                    real = tr["real_candidates"]
                except Exception as exc:  # noqa: BLE001 - not measured is never an improvement
                    tr, real = {"error": "%s: %s" % (type(exc).__name__, str(exc)[:160])}, -1
                d = Path(imp["dir"])
                drt_res = parse_markers((d / "drt.rpt").read_text(errors="replace") if (d / "drt.rpt").is_file() else "")
                chk = parse_markers((d / "check.rpt").read_text(errors="replace") if (d / "check.rpt").is_file() else "")
                res["improved_candidate"] = {"rung": imp["rung"], "db": imp["edited"], "seed_check_drc_markers": len(seed_ms),
                                             "check_drc_markers": imp["check_drc_markers"], "drc_truth_real": real,
                                             "drc_truth": {k: v for k, v in tr.items() if k not in ("real_first", "real_all")},
                                             "router_residuals": residual_agreement(drt_res, chk)}
                if real == 0:
                    status = "IMPROVED"
                    reason = ("IMPROVED, not APPLIED: %d -> %d check_drc markers, 0 added, 0 geometry shorts, fresh drc_truth real 0 at rung %s; "
                              "a pointer only, book it after an independent fresh drc_truth real=0 on the whole database") % (len(seed_ms), imp["check_drc_markers"], imp["rung"])
                    best_db = Path(imp["edited"])
                    res["best"] = {"db": str(best_db), "markers": imp["check_drc_markers"]}
                    res["improved"] = res["improved_candidate"]
                    print("ECO_IMPROVED rung %s: %d -> %d check_drc markers, drc_truth real 0, %d router residuals listed" %
                          (imp["rung"], len(seed_ms), imp["check_drc_markers"], len(res["improved"]["router_residuals"])), flush=True)
        if status not in ("APPLIED", "IMPROVED"):
            rows = facts(kit, best_db, targets, work / "stuck_facts", a)
            res["stuck"] = [{"class": c, **r} for r, c in zip(rows, classify_facts(rows))]
            reason = "STUCK: " + ", ".join("%s x%d" % kv for kv in collections.Counter(x["class"] for x in res["stuck"]).items())
    final = Path(res.get("best", {}).get("db", seed))
    if a.timing:
        sdc = a.sdc or ""
        res["timing_info"] = {"basis": "kit SDC + in-session extraction, NOT sign-off", "seed": timing(kit, seed, sdc, work / "timing_seed", a)}
        if final != seed:
            res["timing_info"]["edited"] = timing(kit, final, sdc, work / "timing_edited", a)
    after = sha(a.db)
    resp = {"schema": "physloop.response.v1", "request_sha": req_sha,
            "results": [{"id": rid, "status": status, "reason": reason,
                         "tool": {"path": "tools/physloop/actions/eco_reroute.py", "args": sys.argv[1:], "ceiling": ceiling},
                         "abs": {}, "monotone": {"checked": False, "violations": []}}],
            "outputs": [{"path": str(final), "sha_before": before, "sha_after": sha(final)}],
            "input_unchanged": after == before, "eco": res, "verify": {"kind": "eco_drc", "spec": ""}}
    out = Path(a.response) if a.response else work / "phys_response.json"
    out.write_text(json.dumps(resp, indent=1) + "\n")
    print("ECO_REROUTE %s %s -> %s" % (status, reason, out), flush=True)
    return 0 if status in ("APPLIED", "ALREADY") else 1


def kit_files(kit):
    """-> (routed db, route DRC report, kit sdc) of a kit directory; "" where the kit has none"""
    def newest(*pats):
        for pat in pats:
            hit = sorted(Path(kit).glob(pat), key=lambda p: p.stat().st_mtime)
            if hit:
                return str(hit[-1])
        return ""
    return (newest(*["run/results/asap7/*/base/" + n for n in ROUTED]), newest("run/reports/asap7/*/base/5_route_drc.rpt"),
            newest("run/results/asap7/*/base/5_1_grt.sdc"))


SSH = ["ssh", "-o", "ControlPath=none", "-o", "ConnectTimeout=20"]


def remote_host(host):
    """the ssh alias of the kit's host when it is not this machine, else "" (the driver calls adapters on the hub)"""
    if not host:
        return ""
    name = subprocess.run(SSH + ["-n", host, "hostname"], capture_output=True, text=True, timeout=60).stdout.strip()
    if not name:
        raise SystemExit("eco_reroute: cannot reach kit host %s" % host)
    return "" if name == os.uname().nodename else host


def routed_on(host, kdir):
    """does the kit on that host hold a routed database?"""
    if not kdir:
        return False
    pats = " ".join(shlex.quote(kdir) + "/run/results/asap7/*/base/" + n for n in ROUTED)
    p = subprocess.run(SSH + ["-n", host, "ls -d %s 2>/dev/null | head -1; true" % pats], capture_output=True, text=True, timeout=120)
    if p.returncode:
        raise SystemExit("eco_reroute: cannot list the kit on %s" % host)
    return bool(p.stdout.strip())


def apply_remote(a, req, host, out):
    """copy this tool + the request to the kit host, run apply there under ot-run on that host, fetch the response"""
    tag = "%s_%s_i%s" % (req["die"] or "die", req["type"] or "type", req.get("iter", 0))
    rd = "/srv/%s/claude/PHYSLOOP/drcres/auto/%s" % ("opentallas-scratch3" if host == "epyc2" else "opentallas-scratch2", re.sub(r"\W", "_", tag))
    ml, ml_src = max_layer_arg(a, env=env_ok(a))
    allow = allow_arg(a, env=env_ok(a))
    # The far side takes only flags.  Only the checks that need no kit are made here, before the tool tree is copied or ot-run starts: the
    # name form (M1..M13) and the above-M9 exception.  The checks against the far kit's config.mk (below its MAX_ROUTING_LAYER, below its
    # MIN_ROUTING_LAYER) can only run on the far side, after the copy and the ot-run start: they fail there loudly (non-zero exit, no
    # phys_response.json) and this returns 2.
    if ml:
        lv = layer_level(ml)
        if lv is None or (lv > 9 and not allow):
            raise ValueError("eco_reroute: %s=%r refused before the remote apply: %s" % (
                ml_src, ml, "not a routing layer name M1..M13" if lv is None else "above M9 needs --allow-above-m9 / OT_HEI_ALLOW_ABOVE_M9"))
    tools = HERE.parent.parent
    files = ["die_plan/post_edit_drc.py", "die_plan/eco_loop.py", "die_plan/clk_freeze.tcl", "physloop/actions/eco_reroute.py",
             "physloop/actions/eco_reroute.tcl", "physloop/actions/timing.tcl"]
    tar = subprocess.run(["tar", "-C", str(tools), "-cf", "-"] + files, capture_output=True, check=True).stdout
    subprocess.run(SSH + [host, "mkdir -p %s/tools && tar -C %s/tools -xf -" % (rd, rd)], input=tar, check=True)
    subprocess.run(SSH + [host, "cat > %s/phys_request.json" % rd], input=Path(a.request).read_bytes(), check=True)
    cmd = ("python3 -u -I %s/tools/physloop/actions/eco_reroute.py apply --local --request %s/phys_request.json --out %s/out --threads %d --mem %d"
           " --end-iter %d --rungs %s%s%s" % (rd, rd, rd, a.threads, a.mem, a.end_iter, a.rungs, " --timing" if a.timing else "",
                                                # the ceiling override travels as a flag: ssh / ot-run do not carry this shell's environment
                                                (" --max-layer %s" % shlex.quote(ml) if ml else "") +
                                                (" --allow-above-m9 %s" % shlex.quote(allow) if ml and allow else "")))
    # ot-run pins to the kit host: the routed database is host-local
    rc = subprocess.run(SSH + ["-n", host, "cd %s && $HOME/.local/bin/ot-run --mem %d --threads %d --hosts $(hostname) --dir %s -- %s"
                              % (rd, a.mem + 4, a.threads, rd, cmd)]).returncode
    got = subprocess.run(SSH + ["-n", host, "cat %s/out/phys_response.json" % rd], capture_output=True)
    if rc not in (0, 3) or got.returncode:
        print("eco_reroute: remote apply on %s rc %s (%s)" % (host, rc, rd), file=sys.stderr)
        return 2
    resp = json.loads(got.stdout)
    resp["remote"] = {"host": host, "dir": rd}
    (out / "phys_response.json").write_text(json.dumps(resp, indent=1) + "\n")
    return rc


def cmd_apply(a):
    """the registry entry: one ECO ladder over the kit's routed database answers every DRC marker entry of the request"""
    req = json.loads(Path(a.request).read_text())
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    mine = [q for q in req["requests"] if q["class"] in CLASSES]
    host = "" if a.local or not mine else remote_host(req["kit"].get("host", ""))
    kdir = a.kit or req["kit"].get("dir") or ""
    # only a ROUTED database counts (the classifier's request may name the GRT one); a refusal needs no heavy job: only a kit
    # that has a routed database is worked on, on its own host
    named = req["kit"].get("db") or ""
    named = named if os.path.basename(named) in ROUTED else ""
    if host and (named or routed_on(host, kdir)):
        return apply_remote(a, req, host, out)
    found = kit_files(kdir) if kdir and not host else ("", "", "")
    a.db = "" if host else (a.db or named or found[0])
    a.drc_rpt, a.sdc, a.kit = a.drc_rpt or found[1], a.sdc or found[2], kdir or None
    results = {q["id"]: ("REFUSED", "NOT-MY-CLASS: %s" % q["class"]) for q in req["requests"]}
    run = None
    if mine and not (a.db and Path(a.db).is_file()):
        results.update({q["id"]: ("REFUSED", "NO-TOOL: no routed database in the kit (route unfinished)") for q in mine})
    elif mine:
        a.work, a.response = str(out / "eco"), str(out / "eco" / "phys_response.json")
        a.request_in, a.request = a.request, None
        cmd_run(a)
        a.request = a.request_in
        run = json.loads(Path(a.response).read_text())
        st, why = run["results"][0]["status"], run["results"][0]["reason"]
        results.update({q["id"]: (st, why) for q in mine})
    resp = {"schema": "physloop.response.v1", "request_sha": hashlib.sha256(json.dumps(req, sort_keys=True, separators=(",", ":")).encode()).hexdigest()[:12],
            "die": req["die"], "type": req["type"], "iter": req.get("iter", 0),
            "results": [{"id": i, "status": st, "reason": why,
                         "tool": {"path": "tools/physloop/actions/eco_reroute.py", "args": sys.argv[1:], "ceiling": run["results"][0]["tool"].get("ceiling") if run else None},
                         "abs": {}, "monotone": {"checked": False, "violations": []}} for i, (st, why) in results.items()],
            "outputs": run["outputs"] if run else [], "verify": {"kind": "eco_drc", "spec": ""}}
    if run:
        resp["eco"] = run["eco"]
        resp["input_unchanged"] = run["input_unchanged"]
    (out / "phys_response.json").write_text(json.dumps(resp, indent=1) + "\n")
    return 3 if any(r["status"] == "REFUSED" for r in resp["results"]) else 0


def cmd_verify(a):
    kit = Kit(a.kit, a.image, *max_layer_arg(a, env=False), allow_arg(a, env=False))
    work = Path(a.work).resolve()
    work.mkdir(parents=True, exist_ok=True)
    seed, new = full_check(kit, a.db, a), full_check(kit, a.edited, a)
    (work / "seed_check.rpt").write_text(seed)
    (work / "edited_check.rpt").write_text(new)
    added = drc_markers(new) - drc_markers(seed)
    res = {"seed_markers": len(parse_markers(seed)), "edited_markers": len(parse_markers(new)), "added": sum(added.values()),
           "added_list": sorted(added.elements())[:20]}
    (work / "verify.json").write_text(json.dumps(res, indent=1) + "\n")
    print("VERIFY seed %(seed_markers)d edited %(edited_markers)d added %(added)d" % res)
    return 1 if added else 0


def cmd_plant(a):
    kit = Kit(a.kit, a.image, *max_layer_arg(a, env=False), allow_arg(a, env=False))
    rc, log = session(kit, a.db, a.work, "plant", a)
    print("".join(x + "\n" for x in log.splitlines() if x.startswith("ER ") or "Error" in x), end="")
    return 0 if rc == 0 else 2


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("op", choices=("classify", "run", "apply", "verify", "plant"))
    for f in ("db", "edited", "drc-rpt", "kit", "image", "sdc", "request", "response", "out", "work"):
        ap.add_argument("--" + f)
    ap.add_argument("--die", default="")
    ap.add_argument("--type", default="")
    ap.add_argument("--rungs", default=",".join(x[0] for x in LADDER))
    ap.add_argument("--keepouts", help="file of keepout boxes 'x0 y0 x1 y1' um (die frame): obstructions on M1..--keepout-top during the incremental route, removed before the database is written")
    ap.add_argument("--keepout-top", default="M9")
    ap.add_argument("--rip-only", action="store_true", help="with --rip-nets: the listed nets are the whole job; the seed check_drc markers are not targets (a pre-fill / just-edited db with hundreds of residual markers)")
    ap.add_argument("--verify-pins", help="file with instance names (one per line): every pin of each must be on a net whose wire touches it, else the rung is not a pass (prints 'clones connected C/N pins P/T')")
    ap.add_argument("--thaw-nets", help="file with clock net names that stay un-frozen and may be ripped / re-routed (use with --rip-nets listing them; run without --sdc so the name/type freeze census is used)")
    ap.add_argument("--keepout-bottom", default="M1", help="lowest keepout layer (QC clock / reset pads: M8)")
    ap.add_argument("--rip-nets", help="file with one net name per line: ripped and re-routed in addition to the marker nets (clock / supply nets stay frozen as always)")
    ap.add_argument("--end-iter", type=int, default=64)
    ap.add_argument("--threads", type=int, default=8)
    ap.add_argument("--mem", type=int, default=48)
    ap.add_argument("--timing", action="store_true")
    ap.add_argument("--local", action="store_true", help="apply: this machine holds the kit (set by the remote form)")
    ap.add_argument("--allow-above-m9", help="exception for a --max-layer above M9 (<unit-or-1>); default OT_HEI_ALLOW_ABOVE_M9 on the repair route")
    ap.add_argument("--max-layer", help="raise the routing ceiling above config.mk's MAX_ROUTING_LAYER (e.g. M9 for a database that already has M9 "
                                        "wires); run / apply default: OT_HEI_MAX_LAYER, else config.mk; see Kit.ceiling() for what is refused")
    a = ap.parse_args(argv)
    v, src = max_layer_arg(a, env=env_ok(a))
    if v and layer_level(v) is None:
        ap.error("%s %r is not a routing layer name M1..M13" % (src, v))
    if not (a.out if a.op == "apply" else a.work) or (a.op == "apply" and not a.request):
        ap.error("apply needs --request and --out; every other op needs --work")
    return {"classify": cmd_classify, "run": cmd_run, "apply": cmd_apply, "verify": cmd_verify, "plant": cmd_plant}[a.op](a)


if __name__ == "__main__":
    sys.exit(main())
