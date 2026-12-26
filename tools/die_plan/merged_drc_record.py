#!/usr/bin/env python3
"""Full merged-layout DRC of one routed block that contains macros (OWNER 11-30: required before such a block counts as signed
off), plus the static view check that explains the C-HIDDEN-MACRO-SHORT class without a DRC run.

  merged_drc_record.py --odb 6_final.odb --def 6_final.def[.zst] [--cores DIR]... --out OUT [--static-only] [--rom-only-empty]

--rom-only-empty includes SRAM, PHY and logic wrappers in the search for physical cores. Only generated ROM leaves
may remain empty at the parent or underneath a selected core. Use a fresh output directory for a separate audit.

DIR holds one sub-directory per candidate core build, each with its signed 6_final.odb (+ optionally 6_final.def[.zst]).
Steps: (1) dump every block-macro master AS THE ROUTER SAW IT from the block's own ODB (geometry + LEF); (2) for every
hard-core master pick the core DB whose size and signal pins match that view; (3) static check: every PG port rect of the
view must lie on same-class PG metal of that core DB (a port that does not is stale/false: the parent PDN lands on it and
cuts into the core); (4) merged_gds_drc.py run with the real core geometry.  -> OUT/record.json, verdict one of
  PASS         every hard core filled with its real layout, no new marker
  FAIL         new markers at a hard core (real violation of the assembled layout)
  LANDING-FAIL --landing-check found a parent shape on another net's macro pin or an open macro pin while the deck itself passed,
               was not needed (NA) or could not run (UNVERIFIABLE); record.deck keeps the deck's own result (NOT-RUN for UNVERIFIABLE)
  UNVERIFIABLE a hard-core view has no matching core layout (fix: regenerate the core GDS from the core DB that built the view)
  NA           the only macros are generated memory / hard-IP abstracts, for which no layout exists
  ERROR        the check did not finish
"""
import argparse
import fcntl
import hashlib
import importlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:            # run as python3 -I: the script directory is not on the path
    sys.path.append(str(HERE))
try:
    import view_sources as VS  # noqa: E402
    VS_ERROR = None
except ImportError as _e:                # reported as an ERROR verdict by main(): a core pick without it is not trusted
    VS, VS_ERROR = None, str(_e)
IMAGE = "openroad/orfs:asap7lock"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
# generated memory models and third-party hard IP: their LEF is the only model, there is no layout to merge
GENERATED = r"^(ot_sram_|ot_rom_|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g|ot_s81_pma_|ot_qkvd_ucie_)"
TOL = 0.002


def generated(master):
    return re.match(GENERATED, master) is not None


def generated_rom(master):
    """The memory compiler's ROM leaf names. Logic wrappers need their own layout."""
    return re.fullmatch(r"ot_rom_\d+x\d+_m\d+", master) is not None


def nested_non_rom_empty(mgd):
    """--rom-only-empty: -> {core master: [non-ROM cells its layout built in this run carries empty]}.  Core builds take no
    --allow-empty, and merged_gds_drc lets generated memories stay empty inside a core; this policy does not."""
    got = {}
    for p in sorted(Path(mgd).glob("core_*.gds.json")):
        cells = sorted(c for c in json.loads(p.read_text()).get("empty_cells") or []
                       if not generated_rom(re.sub(r"\$\d+$", "", c)))    # KLayout renames repeated nested leaves NAME$N
        if cells:
            got[p.name[len("core_"):-len(".gds.json")]] = cells
    return got


def extract(odb, out, mem_gb=48, *, views_only=False):
    """records that run at once share the core cache: one extracts a directory at a time, the others wait and reuse it"""
    out = Path(out).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(str(out) + ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        return _extract(odb, out, mem_gb, views_only=views_only)


def _extract(odb, out, mem_gb, *, views_only):
    out = Path(out).resolve()
    log = out / "extract.log"
    if (out / "views.json").is_file():
        if (out / "self.json").is_file() or (
            views_only and log.is_file() and "MDRC_EXTRACT_DONE" in log.read_text()
        ):
            return out
    out.mkdir(parents=True, exist_ok=True)
    odb = Path(odb).resolve()
    cmd = ["docker", "run", "--rm", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
           "-v", "%s:/o" % out, "-v", "%s:/db:ro" % odb.parent, "-v", "%s:/tool:ro" % HERE,
           "-e", "MDRC_ODB=/db/%s" % odb.name, "-e", "MDRC_OUT=/o",
           "-e", "MDRC_VIEWS_ONLY=%d" % views_only, IMAGE, OPENROAD, "-python", "-no_splash", "-exit",
           "/tool/mdrc_extract.py"]
    with log.open("w") as fh:
        subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if "MDRC_EXTRACT_DONE" not in log.read_text():
        (out / "views.json").unlink(missing_ok=True)
        raise RuntimeError("extract failed: %s" % log)
    return out


def _bins(rects, step=2.0):
    g = {}
    for r in rects:
        for i in range(int(r[0] // step), int(r[2] // step) + 1):
            for j in range(int(r[1] // step), int(r[3] // step) + 1):
                g.setdefault((i, j), []).append(r)
    return g


def _near(g, r, step=2.0):
    out = set()
    for i in range(int(r[0] // step), int(r[2] // step) + 1):
        for j in range(int(r[1] // step), int(r[3] // step) + 1):
            out.update(g.get((i, j), ()))
    return out


def uncovered_area(rect, boxes):
    """area of rect (x0, y0, x1, y1) not covered by the union of boxes"""
    x0, y0, x1, y1 = rect
    clip = []
    for a, b, c, d in boxes:
        a, b, c, d = max(a, x0), max(b, y0), min(c, x1), min(d, y1)
        if c - a > 1e-9 and d - b > 1e-9:
            clip.append((a, b, c, d))
    xs = sorted({x0, x1, *[v for r in clip for v in (r[0], r[2])]})
    free = 0.0
    for a, c in zip(xs, xs[1:]):
        if c - a <= TOL:
            continue
        mid = (a + c) / 2
        y = y0
        for b, d in sorted((r[1], r[3]) for r in clip if r[0] <= mid <= r[2]):
            if b > y + TOL:
                free += (c - a) * (b - y)
            y = max(y, d)
        if y1 > y + TOL:
            free += (c - a) * (y1 - y)
    return free


def _local_view(view, rect):
    ox, oy = view["origin"]
    return (rect[1] + ox, rect[2] + oy, rect[3] + ox, rect[4] + oy)


def _local_core(core, rect):
    x, y = core["die"][0], core["die"][1]
    return (rect[1] - x, rect[2] - y, rect[3] - x, rect[4] - y)


def pin_match(view, core):
    """-> (matched, total) signal pins of the view that land on the core DB's BTerm of the same name and layer; (0, n) on a size mismatch"""
    sig = [(n, p) for n, p in view["pins"].items() if p["use"] not in ("POWER", "GROUND") and p["rects"]]
    die = core["die"]
    if abs(view["size"][0] - (die[2] - die[0])) > TOL or abs(view["size"][1] - (die[3] - die[1])) > TOL:
        return 0, len(sig) or 1
    ok = 0
    for n, p in sig:
        t = core["bterms"].get(n)
        if not t:
            continue
        have = [(r[0], _local_core(core, r)) for r in t["rects"]]
        for r in p["rects"]:
            v = _local_view(view, r)
            if any(l == r[0] and v[0] <= c[2] + TOL and v[2] >= c[0] - TOL and v[1] <= c[3] + TOL and v[3] >= c[1] - TOL for l, c in have):
                ok += 1
                break
    return ok, len(sig)


def extra_pin_metal(view, core):
    """core signal-BTerm rects (of the view's signal pins) that the view's pin shapes of that layer do not fully cover: a core carrying pin metal
    its view does not list is not the core the view was cut from (S81-NNFD-R3 12-03: dsfd_node_NNfd 7446189f's dead clk[0] M4 box)."""
    n = 0
    for name, p in view["pins"].items():
        if p["use"] in ("POWER", "GROUND") or not p["rects"] or name not in core["bterms"]:
            continue
        have = [(r[0], _local_view(view, r)) for r in p["rects"]]
        for r in core["bterms"][name]["rects"]:
            c = _local_core(core, r)
            if uncovered_area(c, [v for layer, v in have if layer == r[0]]) > 1e-5:
                n += 1
    return n


def false_pg_ports(view, core):
    """PG port rects of the view not lying on the core DB's metal of the same class.  -> dict(ports, false, area_um2, by_layer, examples)"""
    metal = {}
    for cls in ("POWER", "GROUND"):
        for r in core["pg"].get(cls, []):
            metal.setdefault((cls, r[0]), []).append(_local_core(core, r))
        for t in core["bterms"].values():
            if t["use"] == cls:
                for r in t["rects"]:
                    metal.setdefault((cls, r[0]), []).append(_local_core(core, r))
    index = {k: _bins(v) for k, v in metal.items()}
    n = bad = 0
    area, layers, examples = 0.0, {}, []
    for name, p in view["pins"].items():
        if p["use"] not in ("POWER", "GROUND"):
            continue
        for r in p["rects"]:
            n += 1
            v = _local_view(view, r)
            g = index.get((p["use"], r[0]))
            miss = uncovered_area(v, _near(g, v)) if g else (v[2] - v[0]) * (v[3] - v[1])
            if miss > 1e-5:
                bad += 1
                area += miss
                layers[r[0]] = layers.get(r[0], 0) + 1
                if len(examples) < 5:
                    examples.append([name, r[0], [round(q, 3) for q in v], round(miss, 6)])
    return dict(ports=n, false=bad, area_um2=round(area, 4), by_layer=layers, examples=examples)


def view_key(view):
    import hashlib
    return hashlib.sha256(json.dumps([view["size"], view["origin"], view["pins"], view["obs"]], sort_keys=True).encode()).hexdigest()[:12]


def plain_def(src, dst):
    src = Path(src)
    if src.suffix == ".zst":
        subprocess.run(["zstd", "-d", "-q", "-f", "-o", str(dst), str(src)], check=True)
    else:
        if Path(dst).exists():
            Path(dst).unlink()
        os.link(src, dst)
    return dst


def write_def(odb, out):
    odb = Path(odb).resolve()
    (out / "def.tcl").write_text("read_db /db/%s\nwrite_def /o/parent.def\n" % odb.name)
    with open(out / "def.log", "w") as fh:
        subprocess.call(["docker", "run", "--rm", "--memory", "48g", "--user", "%d:%d" % (os.getuid(), os.getgid()),
                         "-v", "%s:/o" % out, "-v", "%s:/db:ro" % odb.parent, IMAGE, OPENROAD, "-no_init", "-exit", "/o/def.tcl"],
                        stdout=fh, stderr=subprocess.STDOUT)
    if not (out / "parent.def").is_file():
        raise RuntimeError("DEF export failed: %s" % (out / "def.log"))
    return out / "parent.def"


def core_odb_map(chosen, out):
    """write out/core_odb_map.json {master: signed core ODB} for the chosen core dirs, over any map the caller already set"""
    got = {m: str(Path(d).resolve() / "6_final.odb") for m, d in chosen.items()}
    given = os.environ.get("OT_MDRC_CORE_ODB_MAP")
    if given and Path(given).is_file():
        got.update(json.loads(Path(given).read_text()))
    p = Path(out) / "core_odb_map.json"
    p.write_text(json.dumps(got, indent=1))
    return p


def named_source(master, view, registry, libs):
    """-> (the database the bound view was cut from or None, why not, view geometry).  Never raises: a flag, not a gate"""
    if VS is None:
        return None, "view_sources.py is not beside this tool", None
    try:
        geom = VS.geom_of_view(view)
        res = VS.resolve(master, registry, libs, geom)
        return res["odb"], None if res["odb"] else res["why"], geom
    except Exception as e:  # noqa: BLE001
        return None, "source database not looked up: %s: %s" % (type(e).__name__, e), None


_DIGESTS = {}


def odb_sha(path):
    try:
        st = os.stat(path)
        key = (str(path), st.st_size, st.st_mtime_ns)
        if key not in _DIGESTS:
            h = hashlib.sha256()
            with open(path, "rb") as fh:
                for chunk in iter(lambda: fh.read(1 << 22), b""):
                    h.update(chunk)
            _DIGESTS[key] = h.hexdigest()
        return _DIGESTS[key]
    except OSError:
        return None


def real_pin_metal(chosen, cache, mem_gb=48):
    """{master: {pin: [[layer, x0, y0, x1, y1] nm from the core lower left]}}: all metal of each signal port net of the chosen core
    databases (merged_landing_check.port_metal), extracted once per core into its cache directory"""
    out = {}
    for m, d in chosen.items():
        db = (Path(d) / "6_final.odb").resolve()
        # v2: with the wire RECT patches (merged_landing_check.wire_patches); a v1 cache lacks them and reports false opens
        got = Path(cache) / Path(d).name / "port_metal.v2.json"
        if not got.exists():
            got.parent.mkdir(parents=True, exist_ok=True)
            tmp = got.with_suffix(".%d" % os.getpid())
            cmd = ["docker", "run", "--rm", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
                   "-v", "%s:/o" % got.parent.resolve(), "-v", "%s:/db:ro" % db.parent, "-v", "%s:/tool:ro" % HERE,
                   "-e", "MLC_ODB=/db/%s" % db.name, "-e", "MLC_PORTS=/o/%s" % tmp.name, IMAGE,
                   "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad", "-python", "-no_init", "-exit", "/tool/merged_landing_check.py"]
            r = subprocess.run(cmd, capture_output=True, text=True, timeout=7200)
            if r.returncode != 0 or not tmp.exists():
                raise RuntimeError("port metal of %s: rc %d: %s" % (m, r.returncode, (r.stdout + r.stderr)[-400:]))
            os.replace(tmp, got)
        out[m] = json.loads(got.read_text())
    return out


def landing_check(odb, out, mem_gb=48, real=None):
    """parent metal on a macro pin of another net (merged_landing_check.py) -> its report, or None when the check is not beside us"""
    odb = Path(odb).resolve()
    if not (HERE / "merged_landing_check.py").is_file():
        return None
    got = Path(out) / "landing.json"
    got.unlink(missing_ok=True)
    env = []
    if real:
        (Path(out) / "real_pins.json").write_text(json.dumps(real))
        env = ["-e", "MLC_REAL=/o/real_pins.json"]
    cmd = ["docker", "run", "--rm", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/o" % out,
           "-v", "%s:/db:ro" % odb.parent, "-v", "%s:/tool:ro" % HERE, "-e", "MLC_ODB=/db/%s" % odb.name, "-e", "MLC_OUT=/o/landing.json",
           *env, IMAGE, OPENROAD, "-python", "-no_init", "-exit", "/tool/merged_landing_check.py"]
    with open(Path(out) / "landing.log", "w") as fh:
        subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if not got.is_file():
        raise RuntimeError("landing check failed: %s" % (Path(out) / "landing.log"))
    return json.loads(got.read_text())


def view_gap_um2(view_lef, core_dir, cache, mem_gb=24):
    """M4/M5 metal of this core database that the bound view covers by neither OBS nor PIN, um2.  The database a view was cut
    from has 0: it separates builds with identical pins (dsfd_qbank_S 9449f1c8 0, 21dc0752 41 um2 of false SHORT.M5)."""
    if str(HERE) not in sys.path:                          # run as python3 -I: the script directory is not on the path
        sys.path.append(str(HERE))
    AG = importlib.import_module("abstract_gapfill")      # runner copies only (guarded by the caller); not a kit-staged sibling
    exact = Path(cache) / "exact.lef"
    Path(cache).mkdir(parents=True, exist_ok=True)
    with open(str(exact) + ".lock", "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        if not exact.is_file():
            (Path(cache) / "exact.tcl").write_text("read_db /db/6_final.odb\nwrite_abstract_lef -bloat_factor 0 /o/exact.part.lef\n")
            with open(Path(cache) / "exact.log", "w") as fh:
                rc = subprocess.call(["docker", "run", "--rm", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
                                      "-v", "%s:/o" % cache, "-v", "%s:/db:ro" % Path(core_dir).resolve(), IMAGE, OPENROAD, "-no_init",
                                      "-exit", "/o/exact.tcl"], stdout=fh, stderr=subprocess.STDOUT)
            if rc:
                raise RuntimeError("exact abstract failed: %s" % cache)
            os.replace(Path(cache) / "exact.part.lef", exact)
    return sum((r[2] - r[0]) * (r[3] - r[1]) for rs in AG.gap_rects(view_lef, exact).values() for r in rs) / 1e6


def candidates(master, core_dirs):
    out = []
    for root in core_dirs:
        for d in sorted(Path(root).iterdir()):
            if d.is_dir() and d.name.split("__")[0] == master and (d / "6_final.odb").is_file():
                out.append(d)
    return out


def fold_landing(rec):
    """the landing-check result into the record (in place) -> the final verdict.
    DECK-MARK 12-15 (S81-RECORD-BOUND): the deck's own result and the landing check's are recorded apart.  A measured short / open
    outranks a missing layout or a clean deck, but the deck is never called FAIL for it: the record is LANDING-FAIL (a decisive non-PASS,
    so it still holds), `deck` keeps the deck's own result (PASS / NA / NOT-RUN) and deck_why the deck's own reason.  A deck FAIL keeps
    FAIL and states the landing result, clean or not, beside its markers: the stage-1 tally marks a spacing-only deck FAIL only with a
    stated clean landing (routed_tier.column_deck_classes)."""
    verdict = rec.get("verdict")
    land = rec.get("landing") or {}
    bad, opens = land.get("violations"), land.get("opens")
    rec["deck"] = {"UNVERIFIABLE": "NOT-RUN"}.get(verdict, verdict)
    # a clean landing is stated only when both counts were measured against real pin metal: no "opens" key (v1 report) or no real pin
    # checked (no core pin metal given) is "not measured", never "0 opens" (the stage-1 tally reads the stated counts)
    # re-review of PR 29: real_pins_checked must be present and plausible (at least 100 pins and a tenth of the pins in the view)
    real, pins = land.get("real_pins_checked"), land.get("pins")
    measured = ("violations" in land and "opens" in land and isinstance(real, int) and real >= 100
                and (not isinstance(pins, int) or real * 10 >= pins))
    said = ("landing check: %d parent shapes on a macro pin of another net; %d macro pins whose net never reaches the real pin metal" % (
        bad or 0, opens or 0)) if measured or bad or opens else "landing check: open pins not measured (no real pin metal checked)"
    if land:
        rec["landing_verdict"] = "+".join(k for k, n in (("SHORT", bad), ("OPEN", opens)) if n) or ("PASS" if measured else "NOT-MEASURED")
    if (bad or opens) and verdict in ("PASS", "NA", "UNVERIFIABLE"):
        deck_said = {"PASS": "merged deck PASS", "NA": "merged deck not needed (NA)", "UNVERIFIABLE": "merged deck not run"}[verdict]
        rec.update(deck_why=rec.get("why"))
        verdict = "LANDING-FAIL"
        rec.update(verdict=verdict, why="%s; %s%s" % (said, deck_said, ": %s" % rec["deck_why"] if rec.get("deck_why") else ""))
    elif land and verdict == "FAIL":
        rec.update(why="%s; %s" % (rec.get("why"), said))
    return verdict


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--def", dest="def_", help="routed DEF (.def or .def.zst); not needed with --static-only")
    ap.add_argument("--cores", action="append", default=[])
    ap.add_argument("--exact-cores", action="append", default=[], help="builds offered only to a view that names exactly them")
    ap.add_argument("--view-sources", help="view registry (view_sources.py scan) naming the database each view was cut from")
    ap.add_argument("--signoff", help="the block's sign-off record (default: signoff.json beside --odb)")
    ap.add_argument("--core-cache", help="where core extractions are kept (default OUT/cores)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--rom-only-empty", action="store_true",
                    help="require physical interiors for every instantiated non-ROM master, including nested cells")
    ap.add_argument("--static-only", action="store_true")
    ap.add_argument("--landing-check", action="store_true",
                    help="also require every parent shape on a macro pin to be on that pin's net (merged_landing_check.py)")
    ap.add_argument("--need-all-cores", action="store_true",
                    help="a logic macro without a layout can never PASS: answer UNVERIFIABLE without running the deck")
    ap.add_argument("--mem-gb", type=int, default=64)
    a = ap.parse_args(argv)
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    cache = Path(a.core_cache or out / "cores").resolve()
    rec = dict(schema="opentallas.merged_drc_record.v1", odb=str(a.odb))
    if os.path.isfile(a.odb):
        rec["odb_sha256"] = odb_sha(a.odb)
    libs, registry = {}, []
    if VS is not None:
        try:
            so = Path(a.signoff) if a.signoff else Path(a.odb).resolve().parent / "signoff.json"
            libs = VS.parent_libs(json.loads(so.read_text())) if so.is_file() else {}
            registry = VS.load(a.view_sources) if a.view_sources else []
        except Exception as e:  # noqa: BLE001 - flags only
            print("MDRC_RECORD sources not read: %s: %s" % (type(e).__name__, e))

    def done(verdict, **kw):
        rec.update(verdict=verdict, **kw)
        verdict = fold_landing(rec)
        (out / "record.json").write_text(json.dumps(rec, indent=1))
        print("MDRC_RECORD", verdict, json.dumps({k: rec.get(k) for k in ("design", "why")}))
        return 0 if verdict in ("PASS", "NA") else 1

    try:
        if VS is None:
            return done("ERROR", why="view_sources did not import (%s): the core build each view was cut from cannot be chosen" % VS_ERROR)
        parent = json.loads((extract(a.odb, out / "p", views_only=True) / "views.json").read_text())
        views = parent["views"]
        rec.update(design=parent["design"], macros={m: v["insts"] for m, v in views.items()})
        if a.rom_only_empty:
            rec["empty_policy"] = "rom-only"
        exempt = generated_rom if a.rom_only_empty else generated
        hard = sorted(m for m in views if not exempt(m))
        if not hard:
            if a.landing_check:
                rec["landing"] = landing_check(a.odb, out)
            reason = "only generated ROM macros" if a.rom_only_empty else "only generated memory / hard-IP abstract macros (no layout exists)"
            return done("NA", why=reason if views else "no macro instances")
        chosen, missing, static, usual = {}, {}, {}, {}      # usual[m] = the pick without database knowledge, where it differs
        depth, todo = {m: 0 for m in hard}, list(hard)
        nview = {m: views[m] for m in hard}
        for m in todo:                                # grows: the logic macros inside each chosen core are appended
            want, unnamed, geom = named_source(m, nview[m], registry, libs.get(m))
            best, tried, matched = None, [], []
            for d in candidates(m, a.cores):
                try:
                    c = json.loads((extract(d / "6_final.odb", cache / d.name) / "self.json").read_text())
                except RuntimeError as e:
                    tried.append("%s: %s" % (d.name, e))
                    continue
                ok, total = pin_match(nview[m], c)
                tried.append("%s: %d/%d signal pins" % (d.name, ok, total))
                if ok == total:
                    chk = false_pg_ports(nview[m], c)
                    chk["extra_pin_metal"] = extra_pin_metal(nview[m], c)
                    matched.append((d, c, chk))
                    if best is None or (chk["false"], chk["extra_pin_metal"]) < (best[2]["false"], best[2]["extra_pin_metal"]):
                        best = (d, c, chk)
            gaps = {}
            if len(matched) > 1:                      # several builds fit the pins: the view must cover the real one's metal
                try:
                    gaps = {x[0].name: view_gap_um2(out / "p" / "lef" / (m + ".lef"), x[0], cache / x[0].name) for x in matched} \
                        if m in views else {}
                except Exception as e:  # noqa: BLE001 - never fall back silently to a build the view may not be cut from
                    raise RuntimeError("view coverage of %s not compared: %s: %s" % (m, type(e).__name__, e)) from e
                if gaps:
                    best = min(matched, key=lambda x: (round(gaps[x[0].name], 4), x[2]["false"], x[2]["extra_pin_metal"]))
            if want:                                  # the build the view was cut from, when offered, goes ahead of the pin ranking
                exact = next((x for x in matched if odb_sha(x[0] / "6_final.odb") == want), None)
                for d in candidates(m, a.exact_cores) if exact is None else []:
                    if odb_sha(d / "6_final.odb") != want:
                        continue
                    try:
                        c = json.loads((extract(d / "6_final.odb", cache / d.name) / "self.json").read_text())
                        ok, total = pin_match(nview[m], c)
                        tried.append("%s: %d/%d signal pins" % (d.name, ok, total))
                        if ok != total:
                            continue
                        chk = false_pg_ports(nview[m], c)
                        chk["extra_pin_metal"] = extra_pin_metal(nview[m], c)
                    except Exception as e:  # noqa: BLE001 - an extra build that cannot be read is not offered
                        tried.append("%s: %s: %s" % (d.name, type(e).__name__, e))
                        continue
                    exact = (d, c, chk)
                    break
                if exact and (best is None or exact[0] != best[0]):
                    usual[m] = (best, tried, want)
                best = exact or best
            got = odb_sha(best[0] / "6_final.odb") if best else None
            static[m] = dict(view=view_key(nview[m]), view_geom=geom, view_lib_sha256=libs.get(m) or {}, view_src_odb_sha256=want,
                             core_odb_sha256=got, exact="unknown" if not want or not got else "true" if want == got else "false")
            if unnamed:
                static[m]["exact_why"] = unnamed
            if best is None:
                missing[m] = tried or ["no signed core DB found"]
            else:
                chosen[m] = best[0]
                static[m].update(core=best[0].name, pg_ports=best[2])
                if gaps:
                    static[m]["view_gap_um2"] = {k: round(v, 4) for k, v in gaps.items()}
            if best is not None:
                inner = cache / best[0].name / "views.json"
                for n, nv in (json.loads(inner.read_text())["views"].items() if inner.is_file() else ()):
                    if not exempt(n) and n not in depth:
                        depth[n], nview[n] = depth[m] + 1, nv
                        todo.append(n)
        flags = {v["exact"] for v in static.values()}
        rec.update(static=static, missing_cores=missing,
                   exact="false" if "false" in flags else "unknown" if "unknown" in flags else "true")
        if a.static_only:
            return done("STATIC", why=None)
        if a.landing_check:
            land = landing_check(a.odb, out, real=real_pin_metal(chosen, cache) if chosen else None)
            if land is None:
                raise RuntimeError("--landing-check: merged_landing_check.py is not beside this tool")
            rec["landing"] = land
        if not chosen or (a.need_all_cores and missing):
            return done("UNVERIFIABLE", why="no matching core layout for %s: regenerate the core GDS from the core DB that built the view"
                        % ", ".join(sorted(missing)))
        if a.def_ and Path(a.def_).is_file():
            pdef = plain_def(a.def_, out / "parent.def")
        else:                                       # old exports carry only the database
            pdef = write_def(a.odb, out)

        def merged():
            """one merged run with the cores in `chosen` -> the merged_gds_drc verdict"""
            lefs = {m: out / "p" / "lef" / (m + ".lef") for m in views}
            cores = []
            # S81-MDRC-R3 12-03: the same-pin witness needs each core's signed ODB; a DEF core carries none, so every SHORT of such a
            # core stayed gating.  Name the ODB beside the chosen DEF (merged_gds_drc.core_odbs reads OT_MDRC_CORE_ODB_MAP).
            odb_map = core_odb_map(chosen, out)
            for m, d in sorted(chosen.items(), key=lambda x: (depth.get(x[0], 0), x[0])):      # outer cores first
                ext = cache / d.name
                for lef in sorted((ext / "lef").glob("*.lef")):          # macros inside the core (SRAMs): LEF needed to read its DEF
                    lefs.setdefault(lef.stem, lef)
                src = next((d / f for f in ("6_final.def", "6_final.def.zst") if (d / f).is_file()), None)
                if src is None:
                    cores.append("%s=%s" % (m, d / "6_final.odb"))
                else:
                    (out / "coredef" / m).mkdir(parents=True, exist_ok=True)
                    cores.append("%s=%s" % (m, plain_def(src, out / "coredef" / m / (m + ".def"))))
            empty = sorted(m for m in set(lefs) - set(chosen) if not a.rom_only_empty or generated_rom(m))
            cmd = [sys.executable, "-I", str(HERE / "merged_gds_drc.py"), "run", "--parent-def", str(pdef), "--design", parent["design"],
                   "--out", str(out / "mgd"), "--mem-gb", str(a.mem_gb)]
            for c in cores:
                cmd += ["--core", c]
            for lef in lefs.values():
                cmd += ["--lef", str(lef)]
            if empty:
                cmd += ["--allow-empty", "^(%s)$" % "|".join(re.escape(m) for m in empty)]
            (out / "mgd_cmd.json").write_text(json.dumps(cmd))
            subprocess.call(cmd, env=dict(os.environ, OT_MDRC_CORE_ODB_MAP=str(odb_map)))
            v = json.loads((out / "mgd" / "verdict.json").read_text())
            return v

        v, error, raised = None, None, None
        try:
            v = merged()
            if v["verdict"] not in ("PASS", "FAIL") and not v.get("nested_logic_empty"):
                error = str(v.get("problems"))[:300]
        except Exception as e:  # noqa: BLE001
            raised, error = e, "%s: %s" % (type(e).__name__, str(e)[:300])
        if error and usual:                          # the exact pick gave no measured verdict: once more with the usual pick
            if (out / "mgd").is_dir():
                shutil.rmtree(out / "mgd.exact", ignore_errors=True)
                os.replace(out / "mgd", out / "mgd.exact")
            reason = "the run with the exact build gave no measured verdict (%s); judged with the usual pick" % error
            for m, (first, tried, want) in usual.items():
                got = odb_sha(first[0] / "6_final.odb") if first else None
                static[m].update(exact="false", exact_why=reason, core_odb_sha256=got, core=None, pg_ports=None)
                chosen.pop(m, None)
                if first is None:
                    missing[m] = tried or ["no signed core DB found"]
                else:
                    chosen[m] = first[0]
                    static[m].update(core=first[0].name, pg_ports=first[2])
            rec.update(static=static, missing_cores=missing, exact="false", exact_reason=reason)
            if not chosen:
                return done("UNVERIFIABLE", why="no matching core layout for %s: regenerate the core GDS from the core DB that built the view"
                            % ", ".join(sorted(missing)))
            v = merged()
        elif raised is not None:
            raise raised
        rec.update(mgd={k: v.get(k) for k in ("verdict", "problems", "new_hardcore", "gating_categories", "new_parent", "new_unchecked",
                                              "parent_def_sha256", "core_sha256", "core_db_sha256", "tool_sha256", "deck_sha256", "hard_cores",
                                              "nested_logic_checked", "nested_logic_empty", "pin_cut_places")})
        if v["verdict"] in ("PASS", "FAIL"):
            Path(pdef).unlink(missing_ok=True)
            shutil.rmtree(out / "coredef", ignore_errors=True)
            for g in ("merged.gds", "parent_only.gds"):
                (out / "mgd" / g).unlink(missing_ok=True)
        if v["verdict"] == "FAIL":
            return done("FAIL", why="%s new markers at hard cores %s" % (v.get("new_hardcore"), v.get("gating_categories")))
        if v.get("nested_logic_empty"):         # COUNT-INTEG 12-05: the form retry_ready() reads
            names = sorted({c for cells in v["nested_logic_empty"].values() for c in cells})
            return done("UNVERIFIABLE", why="no matching core layout for %s: these logic cells are empty inside the filled core(s) %s"
                        % (", ".join(names), ", ".join(sorted(v["nested_logic_empty"]))))
        if v["verdict"] != "PASS":
            return done("ERROR", why=str(v.get("problems"))[:600])
        inner = nested_non_rom_empty(out / "mgd") if a.rom_only_empty else {}
        if inner:
            names = sorted({c for cells in inner.values() for c in cells})
            rec["rom_only_nested_empty"] = inner
            return done("UNVERIFIABLE", why="no matching core layout for %s: non-ROM cells empty inside the filled core(s) %s"
                        % (", ".join(names), ", ".join(sorted(inner))))
        if missing:
            return done("UNVERIFIABLE", why="cores checked pass; no matching core layout for %s: regenerate the core GDS"
                        % ", ".join(sorted(missing)))
        return done("PASS", why=None)
    except Exception as e:  # noqa: BLE001
        return done("ERROR", why="%s: %s" % (type(e).__name__, str(e)[:600]))


if __name__ == "__main__":
    sys.exit(main())
