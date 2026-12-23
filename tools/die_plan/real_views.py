#!/usr/bin/env python3
"""REAL-VIEWS-1119 (DIE-LEVEL-CHECK-1119, COORD 11-19): die_sta_related real-view arguments for one die plan.

    real_views.py PLAN --out DIR [--view-root DIR ...] [--records JSON] [--fetch] [--digest JSON ...]
    real_views.py digest EXPORT --die DIE --out JSON [--names FILE]     (on the host holding the signed export)
    real_views.py report STA_DIR [--views real_views.json]              (measured vs contract hold per class)

Writes DIR/args.txt (one die_sta_related argument per line: --core-view MODULE=VIEWDIR / --kit TYPE=KIT.json) and
DIR/real_views.json (status per core module and per type).  Every view it passes is SIGNED and pin-matched to PLAN;
everything else stays on the plan contract (declared insertion / kit-contract window) and is listed with its reason.

Cores (plan hard_cores[].module): candidate view dirs = the plan's own lib dir, then every <MODULE>_tt.lib dir under
each --view-root (another plan's view of the same module counts when its pins match this plan).  A candidate needs
<MODULE>_tt.lib + <MODULE>_ff.lib and a SIGNED verdict (signoff.json beside the libs, or provenance.json verdict).
Pin identity: provenance.json kit.pins_sha256 (die_sta_related reads it as is), else the dir's own pins.json (a shadow
view dir DIR/core_views/<MODULE>/ links the libs and carries a provenance.json naming that pins.json).  The match is
die_sta_related.pins_relation (content, canonical or exact mirror) against every plan instance's pins_file; a module
passes when at least one instance matches (die_sta_related re-checks per instance and keeps the rest on contract).

Types: --records = {"signed_types": {TYPE: ["host:/path/signoff.json ...", ...]}} (release_tree_plan cache form, one
die).  A record counts when its signoff.json verdict is SIGNED, it has corners.{tt,ff}.insertion_pinflops, and its pins
(the record's face_guard.pins / inputs.pins, else <record>/../pins.json) cover every gen_phys.type_pins pin of the type in
PLAN with the same layer and position (1 nm).  Remote records are read with --fetch (ssh, 20 s timeout) into DIR/fetch/.
Kit JSON: lat_min/lat_max = insertion_pinflops min/max per corner (measured pin-register clock arrival); clkq/setup/hold
are left to die_sta_related's characterised pin register (kit_model fills absent arcs).
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import lib_corner_guard  # noqa: E402

NM = 1e-3
TANG_NM = 2.0       # along the face: same track (1 nm grid, rounding both sides)
FACE_NM = 1000.0    # across the face: DEF pin point sits <= ~0.5 um inside the edge
CORNERS = (("tt", "TT"), ("ff", "FF"))


def _json(p):
    try:
        return json.loads(Path(p).read_text())
    except (OSError, ValueError):
        return None


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def signed_verdict(d):
    """SIGNED verdict of a view dir: signoff.json verdict, else provenance.json verdict."""
    for f in ("signoff.json", "provenance.json"):
        j = _json(Path(d) / f)
        if isinstance(j, dict) and j.get("verdict"):
            v = str(j["verdict"])
            # provenance form: "SIGNED (signoff.py verdict SIGNED; routed LEC ...)" -- the signoff.py verdict decides
            return signed_verdict_str(v)
    return None


def signed_verdict_str(v):
    v = str(v) if v is not None else None
    if v and v.startswith("SIGNED (signoff.py verdict "):    # provenance form: the signoff.py verdict decides
        v = v[len("SIGNED (signoff.py verdict "):].split(";")[0].split(")")[0].strip()
    return v


# signed for view purposes = what the release counter credits: SIGNED, and LOCAL_PASS_NEEDS_PARENT (a block signed
# off locally whose remaining check is the die parent, i.e. this very die STA)
SIGNED_OK = ("SIGNED", "LOCAL_PASS_NEEDS_PARENT")


def view_meta(d):
    """the provenance meta die_sta_related.core_view_model builds (pins identity), or None."""
    p = _json(Path(d) / "provenance.json")
    if not isinstance(p, dict):
        return None
    k = p.get("kit") if isinstance(p.get("kit"), dict) else {}
    if not (k.get("pins_sha256") or k.get("pins_canon_sha256")):
        return None
    return dict(verdict=p.get("verdict"), pins_sha256=k.get("pins_sha256"), pins_file=k.get("pins_file"),
                pins_canon_sha256=k.get("pins_canon_sha256"), outline_um=k.get("outline_um"))


def shadow_view(module, src, pins, out):
    """DIR/core_views/<module>/: links to the signed libs (+ core.json) and a provenance.json naming the view's pins.json."""
    d = Path(out) / "core_views" / f"{module}__{hashlib.sha256(str(Path(src).resolve()).encode()).hexdigest()[:10]}"
    d.mkdir(parents=True, exist_ok=True)
    for f in (f"{module}_tt.lib", f"{module}_ff.lib", f"{module}.core.json"):
        s, t = Path(src) / f, d / f
        if s.exists() and not t.exists():
            t.symlink_to(s.resolve())
    prov = dict(verdict="SIGNED", source=str(Path(src).resolve()), note="REAL-VIEWS-1119 shadow: pins identity = the "
                "signed view dir's own pins.json", kit=dict(pins_sha256=_sha(pins), pins_file=str(Path(pins).resolve())))
    (d / "provenance.json").write_text(json.dumps(prov, indent=1) + "\n")
    return d


def core_candidates(module, plan_lib_dir, roots):
    seen, out = set(), []
    for d in [plan_lib_dir] + [p.parent for r in roots for p in sorted(Path(r).rglob(f"{module}_tt.lib"))]:
        if d is None:
            continue
        k = str(Path(d).resolve())
        if k not in seen:
            seen.add(k)
            out.append(Path(d))
    return out


def record_pins(d, spec_lines, out, fetch):
    """pins.json of a signed view dir whose signoff.json is byte-equal to one of the counter's signed_cores records
    (host:path): that record's inputs.pins / face_guard.pins, else <record>/../pins.json, read from the same host."""
    so = Path(d) / "signoff.json"
    if not so.exists():
        return None
    want = _sha(so)
    rec = _json(so) or {}
    for line in spec_lines or []:
        spec = line.split()[0]
        f = _fetch(spec, out, fetch)
        if f is None or _sha(f) != want:
            continue
        host = spec.split(":", 1)[0] if ":" in spec else ""
        fg = rec.get("face_guard") if isinstance(rec.get("face_guard"), dict) else {}
        inp = rec.get("inputs") if isinstance(rec.get("inputs"), dict) else {}
        for ps in [x for x in (fg.get("pins"), inp.get("pins")) if x] + [str(Path(spec.split(":", 1)[-1]).parent.parent / "pins.json")]:
            pf = _fetch(f"{host}:{ps}" if host else ps, out, fetch)
            if pf and _json(pf):
                return pf
    return None


def etm_problem(module, d):
    """None when die_sta_related can model both corner ETMs of the view (boundary out/setup/hold arcs), else the reason;
    one unusable signed view must leave that core on contract, not stop the die STA (S81 dsdv_bksel_c: no out arcs)."""
    import die_sta_related as R
    for c in ("tt", "ff"):
        try:
            R.parse_etm(Path(d) / f"{module}_{c}.lib", 1.0)
        except SystemExit as e:
            return f"{c}: {str(e).split(': ', 1)[-1][:120]}"
        except Exception as e:                         # unreadable / unparsable liberty
            return f"{c}: {type(e).__name__} {str(e)[:100]}"
    return None


def digest_core_pins(d, hs, plan_dir, digests):
    """the plan pins_file proven equal to the routed pins of the exported record whose signoff.json is byte-equal to the
    view dir's (digest DEF pins; same layer, along the face within TANG_NM, across it within FACE_NM), else None."""
    so = Path(d) / "signoff.json"
    if not so.exists() or not digests:
        return None
    want = _sha(so)
    defs = [v["pins"] for dg in digests for v in (dg.get("elements") or {}).values()
            if v.get("signoff_sha256") == want and v.get("pins")]
    for h in hs:
        pf = h.get("pins_file")
        pf = next((b / pf for b in (plan_dir, *plan_dir.parents) if pf and (b / pf).exists()), None)
        rows = _canon_rows(_json(pf)) if pf else {}
        for dp in defs if rows else []:
            ok = True
            for name, (layer, x, y) in rows.items():
                r = dp.get(name) or (dp.get(f"{name}[0]"))
                if r is None or r[0] != layer:
                    ok = False
                    break
                dx, dy = abs(r[1] / NM - x), abs(r[2] / NM - y)
                if max(dx, dy) > FACE_NM or min(dx, dy) > TANG_NM:
                    ok = False
                    break
            if ok:
                return pf
    return None


def _plan_pins_file(h, plan_dir):
    pf = h.get("pins_file")
    return next((b / pf for b in (plan_dir, *plan_dir.parents) if pf and (b / pf).exists()), None)


def hard_macro_view(mod, hs, plan_dir, roots, own, rec, out):
    """HARD_MACRO class (COORD 12-23): a vendor hard macro (SRAM) has a library, a LEF and a pin list but no signoff.  It is accepted under its OWN name
    (never REAL / signed) only when a view dir holds <mod>_tt.lib, <mod>_ff.lib and <mod>.lef whose sha256 equal the macro record's, the plan's pins_file
    has the record's pins sha256, the record names its source, and both ETMs parse.  -> (view dir | None, reasons)."""
    import die_sta_related as R
    why = []
    need = ("source", "lib_tt_sha256", "lib_ff_sha256", "lef_sha256", "pins_sha256")
    miss = [k for k in need if not (isinstance(rec, dict) and isinstance(rec.get(k), str) and rec[k])]
    if miss:
        return None, [f"hard macro record has no {','.join(miss)}"]
    pf = _plan_pins_file(hs[0], plan_dir)
    if pf is None or _sha(pf) != rec["pins_sha256"]:
        return None, [f"plan pins_file {hs[0].get('pins_file')} is not the pins the macro record names ({str(rec['pins_sha256'])[:12]})"]
    for d in core_candidates(mod, own, roots):
        d = Path(d)
        bad = [f for f, k in ((f"{mod}_tt.lib", "lib_tt_sha256"), (f"{mod}_ff.lib", "lib_ff_sha256"), (f"{mod}.lef", "lef_sha256"))
               if not (d / f).exists() or _sha(d / f) != rec[k]]
        if bad:
            why.append(f"{d}: {','.join(bad)} missing or not the record's sha256")
            continue
        e = etm_problem(mod, d)
        if e:
            why.append(f"{d}: ETM unusable ({e})")
            continue
        vdir = shadow_view(mod, d, pf, out)
        pj = json.loads((vdir / "provenance.json").read_text())
        pj["hard_macro"] = dict(source=rec["source"], lib_tt_sha256=rec["lib_tt_sha256"], lib_ff_sha256=rec["lib_ff_sha256"],
                                lef_sha256=rec["lef_sha256"], pins_sha256=rec["pins_sha256"])
        pj["note"] = "HARD_MACRO vendor view: no signoff; the record's shas equal the files, the plan pins equal the record's"
        (vdir / "provenance.json").write_text(json.dumps(pj, indent=1) + "\n")
        meta = view_meta(vdir)
        hit = [h for h in hs if meta is not None and R.pins_match(meta, h.get("pins_file"), plan_dir, h.get("outline_um")) is None]
        if not hit:
            why.append(f"{d}: pins mismatch")
            continue
        return (vdir, d, len(hit)), why
    return None, why or ["no view dir found"]


def resolve_cores(plan, plan_path, roots, out, records=None, fetch=False, digests=(), hard_macros=None):
    import schema as S
    import die_sta_related as R
    P = S.Plan(plan)
    plan_dir = Path(plan_path).parent
    inst = {}
    for n, p in P.parts.items():
        for h in P.types[p["type"]].get("hard_cores", []) or []:
            inst.setdefault(h["module"], []).append(h)
    args, status = [], {}
    for mod, hs in sorted(inst.items()):
        lib = hs[0].get("lib")
        own = None
        for base in (plan_dir, *plan_dir.parents):
            if lib and (base / lib).exists():
                own = (base / lib).parent
                break
        why = []
        chosen = None
        if mod in (hard_macros or {}):
            hv, hwhy = hard_macro_view(mod, hs, plan_dir, roots, own, hard_macros[mod], out)
            if hv:
                args.append(f"--core-view={mod}={hv[0]}")
                status[mod] = dict(status="HARD_MACRO", instances=len(hs), instances_pin_match=hv[2], view=str(hv[1]), via=str(hv[0]),
                                   source=hard_macros[mod]["source"], note="vendor view, no signoff: accepted only for these file and pin shas")
            else:
                status[mod] = dict(status="CONTRACT", instances=len(hs), reasons=hwhy)
            continue
        for d in core_candidates(mod, own, roots):
            if not ((d / f"{mod}_tt.lib").exists() and (d / f"{mod}_ff.lib").exists()):
                why.append(f"{d}: no tt+ff lib")
                continue
            v = signed_verdict(d)
            if v not in SIGNED_OK:
                why.append(f"{d}: verdict {v}")
                continue
            meta, vdir = view_meta(d), d
            if meta is None and (d / "pins.json").exists():
                vdir = shadow_view(mod, d, d / "pins.json", out)
                meta = view_meta(vdir)
            if meta is None:
                rp = record_pins(d, ((records or {}).get("signed_cores") or {}).get(mod), out, fetch)
                if rp is not None:
                    vdir = shadow_view(mod, d, rp, out)
                    meta = view_meta(vdir)
            if meta is None:
                dp = digest_core_pins(d, hs, plan_dir, digests)
                if dp is not None:
                    vdir = shadow_view(mod, d, dp, out)
                    meta = view_meta(vdir)
            if meta is None:
                why.append(f"{d}: signed, no pins identity (no provenance pins sha, no pins.json)")
                continue
            bad = etm_problem(mod, d)
            if bad:
                why.append(f"{d}: ETM unusable ({bad})")
                continue
            lc = lib_corner_guard.check(d / f"{mod}_tt.lib", d / f"{mod}_ff.lib")
            if lc["status"] == "REFUSED":
                why.append(f"{d}: FF library is not an FF library ({lc['reason']})")
                continue
            hit = [h for h in hs if R.pins_match(meta, h.get("pins_file"), plan_dir, h.get("outline_um")) is None]
            if not hit:
                r = R.pins_match(meta, hs[0].get("pins_file"), plan_dir, hs[0].get("outline_um"))
                why.append(f"{d}: pins mismatch ({r})")
                continue
            chosen = (vdir, d, len(hit), lc)
            break
        if chosen:
            args.append(f"--core-view={mod}={chosen[0]}")
            status[mod] = dict(status="REAL", verdict=signed_verdict(chosen[1]), view=str(chosen[1]), via=str(chosen[0]), instances=len(hs),
                               instances_pin_match=chosen[2], lib_corner={k: v for k, v in chosen[3].items() if k != "allowance"})
        else:
            status[mod] = dict(status="CONTRACT", instances=len(hs), reasons=why or ["no view dir found"])
    return args, status


def _canon_rows(doc):
    rows = doc if isinstance(doc, list) else (doc.get("pins", []) if isinstance(doc, dict) else [])
    out = {}
    for p in rows:
        name = p.get("name") or (f"{p['bus']}[{p['bit']}]" if p.get("bit") is not None else p.get("bus"))
        if name is None or "x" not in p or "y" not in p:
            continue
        out[str(name)] = (p.get("layer"), round(float(p["x"]) / NM), round(float(p["y"]) / NM))
    return out


def type_pins_match(P, tn, pins_doc):
    """None when every gen_phys.type_pins pin of tn is in pins_doc with the same layer and position, else the reason.
    pins_doc: a pins.json form, or {name: [layer, x_um, y_um]} from a routed DEF (def_pins).  Position: the coordinate
    along the face within TANG_NM, the coordinate across it within FACE_NM (a DEF pin point sits inside the edge)."""
    import gen_phys as G
    if isinstance(pins_doc, dict) and pins_doc and all(isinstance(v, list) and len(v) == 3 for v in pins_doc.values()):
        w, h = P.types[tn]["outline_um"]
        miss = bad = 0
        for bus, bit, layer, x, y, face in G.type_pins(P, tn):
            r = pins_doc.get(f"{bus}[{bit}]") or (pins_doc.get(bus) if bit in (0, None) else None)
            if r is None:
                miss += 1
                continue
            ta, tb = (r[2], y) if face in "EW" else (r[1], x)
            na, nb = (r[1], x) if face in "EW" else (r[2], y)
            if r[0] != layer or abs(ta - tb) * 1e3 > TANG_NM or abs(na - nb) * 1e3 > FACE_NM:
                bad += 1
        return None if not (miss or bad) else f"plan pins missing {miss}, moved {bad} (signed DEF)"
    have = _canon_rows(pins_doc)
    if not have:
        return "record pins empty/unreadable"
    miss = bad = 0
    for bus, bit, layer, x, y, _face in G.type_pins(P, tn):
        r = have.get(f"{bus}[{bit}]") or (have.get(bus) if bit in (0, None) else None)
        if r is None:
            miss += 1
        elif r[0] != layer or abs(r[1] - round(x / NM)) > 1 or abs(r[2] - round(y / NM)) > 1:
            bad += 1
    return None if not (miss or bad) else f"plan pins missing {miss}, moved {bad}"


def _fetch(spec, out, fetch):
    """'host:/path' -> local Path (read in place when local, copied with --fetch), or None."""
    host, _, path = spec.partition(":")
    if not path:
        host, path = "", spec
    lp = Path(path)
    if lp.exists():
        return lp
    if not fetch or not host:
        return None
    dst = Path(out) / "fetch" / host / path.lstrip("/")
    if dst.exists():
        return dst
    dst.parent.mkdir(parents=True, exist_ok=True)
    try:
        r = subprocess.run(["timeout", "20", "ssh", "-o", "ConnectTimeout=20", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", host,
                            f"cat {path}"], capture_output=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return None
    if r.returncode != 0 or not r.stdout:
        return None
    dst.write_bytes(r.stdout)
    return dst


class _open_def:
    """binary forward reader of a DEF, or of its .zst (signed exports are compressed since 11-29)."""
    def __init__(self, path):
        self.path = str(path)

    def __enter__(self):
        self.p = None
        if self.path.endswith(".zst"):
            self.p = subprocess.Popen(["zstd", "-dcq", self.path], stdout=subprocess.PIPE)
            return self.p.stdout
        self.fh = open(self.path, "rb")
        return self.fh

    def __exit__(self, *exc):
        if self.p is None:
            self.fh.close()
        else:
            self.p.kill()                              # stop early: only PINS (near the top) is needed
            self.p.stdout.close()
            self.p.wait()


def def_pins(path):
    """{name: (layer, x_um, y_um)} signal pins of a DEF, streamed up to END PINS (the routed DEF is ~1 GB; PINS is near
    the top).  Point = FIXED/PLACED origin + first LAYER rect centre, rotated by the pin orientation."""
    u, out, cur = 1000.0, {}, None
    rot = {"N": lambda x, y: (x, y), "S": lambda x, y: (-x, -y), "E": lambda x, y: (y, -x), "W": lambda x, y: (-y, x),
           "FN": lambda x, y: (-x, y), "FS": lambda x, y: (x, -y), "FE": lambda x, y: (y, x), "FW": lambda x, y: (-y, -x)}
    with _open_def(path) as fh:                        # PINS follows COMPONENTS: find it by byte search, parse it only
        buf, first, lines = b"", True, []
        while True:
            blk = fh.read(1 << 24)
            if not blk:
                return out
            if first:
                m = re.search(rb"\nUNITS DISTANCE MICRONS (\d+)", blk)
                u = float(m.group(1)) if m else u
                first = False
            buf = buf[-16:] + blk
            i = buf.find(b"\nPINS ")
            if i >= 0:
                buf = buf[i + 1:]
                break
        while True:                                    # from "PINS n" to END PINS, across block edges
            k = buf.find(b"\nEND PINS")
            if k >= 0:
                lines = buf[:k].decode(errors="replace").split("\n")
                break
            blk = fh.read(1 << 24)
            if not blk:
                lines = buf.decode(errors="replace").split("\n")
                break
            buf += blk
    for ln in lines:
            t = ln.split()
            if not t:
                continue
            if t[0] == "-":
                cur = dict(name=t[1], skip=("POWER" in t or "GROUND" in t or "SPECIAL" in t))
            elif cur is not None and not cur["skip"]:
                if "LAYER" in t and "rect" not in cur:
                    i = t.index("LAYER")
                    cur["layer"] = t[i + 1]
                    n = [int(v) for v in t[i + 2:] if v.lstrip("-").isdigit()]
                    if len(n) >= 4:
                        cur["rect"] = ((n[0] + n[2]) / 2.0, (n[1] + n[3]) / 2.0)
                if ("FIXED" in t or "PLACED" in t) and "rect" in cur:
                    i = t.index("FIXED") if "FIXED" in t else t.index("PLACED")
                    x, y, o = int(t[i + 2]), int(t[i + 3]), t[i + 5]
                    dx, dy = rot.get(o, rot["N"])(*cur["rect"])
                    out[cur["name"]] = (cur["layer"], (x + dx) / u, (y + dy) / u)
                    cur["skip"] = True
    return out


def final_def(d):
    """the element's routed DEF: plain, else the compressed copy, else None."""
    return next((f for f in (d / "6_final.def", d / "6_final.def.zst") if f.exists()), None)


def digest_key(name):
    """element key of a digest: auto_export's __ax_<sha> suffix is rewritten to the re-sign form __a<n>_0000, which the
    real_views.py copies pinned in older plan trees also strip (die jobs run the plan tree's copy)."""
    return re.sub(r"__ax_([0-9a-f]{6,})", lambda m: f"__a{int(m.group(1), 16)}_0000", name)


def digest(export, die, out, names=None, prev=None, jobs=1):
    """small per-element digest of a signed export (<export>/<die>/<element>/{signoff.json,6_final.def[.zst]}).  DEF pins
    are read only for SIGNED records with insertion data whose name (re-sign suffix stripped) is in names (when given);
    pins of an element whose signoff.json is unchanged since the prev digest are reused."""
    res, todo = {}, {}
    old = (prev or {}).get("elements") or {}
    for d in sorted((Path(export) / die).iterdir()):
        so = d / "signoff.json"
        rec = _json(so) if so.exists() else None
        if not isinstance(rec, dict):
            continue
        sha, key = _sha(so), digest_key(d.name)
        sc = _json(d / "signoff_ports.json") if (d / "signoff_ports.json").exists() else None
        if isinstance(sc, dict) and sc.get("record_sha256") not in (None, sha):
            sc = None                                   # a sidecar of another record: ignore
        kit = kit_from_record(rec, sc)
        df = final_def(d)
        want = kit and signed_verdict_str(rec.get("verdict")) in SIGNED_OK and (names is None or VARIANT.sub("", d.name) in names)
        res[key] = dict(verdict=rec.get("verdict"), name=rec.get("name"), signoff_sha256=sha, kit=kit,
                           record=f"{os.uname().nodename}:{so}", pins=None)
        rp = _json(d / "related_pairs.json") if (d / "related_pairs.json").exists() else None
        if isinstance(rp, dict) and rp.get("related_pairs"):
            res[key]["related_pairs"] = rp["related_pairs"]
        if want:
            o = old.get(key) or {}
            if o.get("signoff_sha256") == sha and o.get("pins"):
                res[key]["pins"] = o["pins"]
            elif df is not None:
                todo[key] = df
    if todo:
        with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:   # zstd runs in its own process
            for el, pins in zip(todo, pool.map(def_pins, todo.values())):
                res[el]["pins"] = {k: list(v) for k, v in pins.items()} or None
    tmp = Path(f"{out}.tmp")
    tmp.write_text(json.dumps(dict(schema="real_views.digest.v1", export=str(export), die=die, elements=res)) + "\n")
    tmp.replace(out)
    print(f"DIGEST {die}: {len(res)} records, {sum(1 for v in res.values() if v['pins'])} with DEF pins "
          f"({len(todo)} DEFs read) -> {out}")


def ports_from(rec, sidecar=None):
    """{clock port: {TT|FF: {lat_min_ps, lat_max_ps, n}}} from the record's own corners.<c>.port_pinflops (sign-offs
    after REAL-VIEWS-PORTS) or a MATCH signoff_ports.json sidecar of that record (existing sign-offs, signoff_ports.py).
    Port '-' (pin flops not traced to a clock port) is left out."""
    src = {}
    for c, C in CORNERS:
        pp = ((rec.get("corners") or {}).get(c) or {}).get("port_pinflops")
        if pp:
            src[C] = pp
    if not src and isinstance(sidecar, dict) and sidecar.get("verdict") == "MATCH":
        src = {C: v for C, v in (sidecar.get("corners") or {}).items() if v}
    out = {}
    for C, pp in src.items():
        for port, v in pp.items():
            if port == "-" or not v or v.get("min") is None:
                continue
            out.setdefault(port, {})[C] = dict(lat_min_ps=float(v["min"]), lat_max_ps=float(v["max"]), n=v.get("n"))
    return {p: v for p, v in out.items() if all(C in v for _, C in CORNERS)} or None


def related_pairs_for(spec, t, out, fetch, doc=None):
    """DIE-LEVEL-CHECK-1119: the kit-exported related tap pairs (related_pairs.json, kit_tap_related_pairs.tcl) beside a
    signed record -> <out>/related_pairs/<type>.json keyed by the plan TYPE (the export is keyed by the block name).
    Returns the pair count, or None when the record has no export."""
    if doc is None:
        if not spec:
            return None
        f = _fetch(str(Path(spec).with_name("related_pairs.json")), out, fetch)
        doc = _json(f) if f else None
    else:
        doc = {"related_pairs": doc}
    prs = list((doc or {}).get("related_pairs", {}).values()) if isinstance(doc, dict) else []
    if len(prs) != 1 or not isinstance(prs[0], list):
        return None
    d = Path(out) / "related_pairs"
    d.mkdir(parents=True, exist_ok=True)
    (d / f"{t}.json").write_text(json.dumps({"related_pairs": {t: prs[0]}}) + "\n")
    return len(prs[0])


def kit_from_record(rec, sidecar=None):
    corners = {}
    for c, C in CORNERS:
        ip = ((rec.get("corners") or {}).get(c) or {}).get("insertion_pinflops") or {}
        if ip.get("min") is None or ip.get("max") is None:
            return None
        corners[C] = dict(lat_min_ps=float(ip["min"]), lat_max_ps=float(ip["max"]), n=ip.get("n"))
    k = dict(schema="real_views.kit.v1", corners=corners)
    pts = ports_from(rec, sidecar)
    if pts:
        k["ports"] = pts
    return k


# count_hourly re-sign suffixes and auto_export's other-DB copies (__ax_<odb sha>) of the same type
VARIANT = re.compile(r"(__(a\d+_\d{4}|legalrows_\d+|ax_[0-9a-f]{6,}))+$")


def resolve_types(plan, records, out, fetch, digests=()):
    import schema as S
    P = S.Plan(plan)
    used = sorted({p["type"] for p in P.parts.values()})
    signed = (records or {}).get("signed_types") or {}
    args, status = [], {}
    (Path(out) / "kits").mkdir(parents=True, exist_ok=True)
    byname = {}
    for dg in digests:
        for el, v in (dg.get("elements") or {}).items():
            byname.setdefault(VARIANT.sub("", el), []).append((el, v))
    for t in used:
        recs = signed.get(t) or []
        # every pin-matched signed record is a candidate; the first one carrying per-port arrivals wins (else the
        # first one: a type-wide insertion range, i.e. a hold BOUND)
        why, cands, exported = [], [], {}
        for el, v in byname.get(t, []):
            if signed_verdict_str(v.get("verdict")) not in SIGNED_OK:
                why.append(f"export {el}: verdict {v.get('verdict')}")
                continue
            if not v.get("kit"):
                why.append(f"export {el}: no insertion_pinflops")
                continue
            if not v.get("pins"):
                why.append(f"export {el}: no DEF pins")
                continue
            r = type_pins_match(P, t, v["pins"])
            if r:
                why.append(f"export {el}: {r}")
                continue
            kit = dict(v["kit"], source=v.get("record"), signoff_sha256=v.get("signoff_sha256"))
            if v.get("related_pairs"):
                exported[v.get("record")] = v["related_pairs"]
            cands.append((kit, dict(record=v.get("record"), verdict=signed_verdict_str(v.get("verdict")),
                                    via="export DEF pins")))
            if kit.get("ports"):
                break
        for line in ([] if any(k.get("ports") for k, _ in cands) else recs):
            spec = line.split()[0]
            f = _fetch(spec, out, fetch)
            if f is None:
                why.append(f"{spec}: unreadable")
                continue
            rec = _json(f)
            if not isinstance(rec, dict) or signed_verdict_str(rec.get("verdict")) not in SIGNED_OK:
                why.append(f"{spec}: verdict {rec.get('verdict') if isinstance(rec, dict) else None}")
                continue
            scf = _fetch(str(Path(spec).with_name("signoff_ports.json")), out, fetch)
            sc = _json(scf) if scf else None
            if isinstance(sc, dict) and sc.get("record_sha256") not in (None, _sha(f)):
                sc = None
            kit = kit_from_record(rec, sc)
            if kit is None:
                why.append(f"{spec}: no insertion_pinflops")
                continue
            host = spec.split(":", 1)[0] if ":" in spec else ""
            fg = rec.get("face_guard") if isinstance(rec.get("face_guard"), dict) else {}
            inp = rec.get("inputs") if isinstance(rec.get("inputs"), dict) else {}
            pspecs = [x for x in (fg.get("pins"), inp.get("pins")) if x] + [str(Path(spec.split(":", 1)[-1]).parent.parent / "pins.json")]
            pdoc = None
            for ps in pspecs:
                pf = _fetch(f"{host}:{ps}" if host else ps, out, fetch)
                pdoc = _json(pf) if pf else None
                if pdoc:
                    break
            if pdoc is None:
                why.append(f"{spec}: pins unreadable")
                continue
            r = type_pins_match(P, t, pdoc)
            if r:
                why.append(f"{spec}: {r}")
                continue
            kit["source"] = spec
            cands.append((kit, dict(record=spec, verdict=signed_verdict_str(rec.get("verdict")), via="record pins")))
            if kit.get("ports"):
                break
        if not cands:
            status[t] = dict(status="CONTRACT", reasons=why or ["no signed record for this type"])
            continue
        kit, st = next((c for c in cands if c[0].get("ports")), cands[0])
        kf = Path(out) / "kits" / f"{t}.json"
        kf.write_text(json.dumps(kit, indent=1) + "\n")
        rp = related_pairs_for(kit.get("source"), t, out, fetch, exported.get(kit.get("source")))
        if rp is not None:
            st["related_pairs"] = rp
        args.append(f"--kit={t}={kf}")
        status[t] = dict(st, status="REAL", lat=kit["corners"], per_port=len(kit.get("ports") or {}),
                         candidates=len(cands))
    return args, status


def coverage(rv):
    """real_views.json -> {cores_real, cores, types_real, types, hard_macro_cores, contract_cores, contract_types (names), complete}; None when rv is not a real_views document.
    A HARD_MACRO core (vendor view, shas checked against its record, no signoff) is named apart and never counted as REAL; it does not break 'complete'."""
    if not isinstance(rv, dict) or not isinstance(rv.get("cores"), dict) or not isinstance(rv.get("types"), dict):
        return None
    ok = lambda v, st: isinstance(v, dict) and v.get("status") == st
    hm = sorted(n for n, v in rv["cores"].items() if ok(v, "HARD_MACRO"))
    cc = sorted(n for n, v in rv["cores"].items() if not ok(v, "REAL") and not ok(v, "HARD_MACRO"))
    ct = sorted(n for n, v in rv["types"].items() if not ok(v, "REAL"))
    return dict(cores_real=sum(ok(v, "REAL") for v in rv["cores"].values()), cores=len(rv["cores"]), types_real=len(rv["types"]) - len(ct),
                types=len(rv["types"]), hard_macro_cores=hm, contract_cores=cc, contract_types=ct,
                complete=bool(rv["cores"] or rv["types"]) and not cc and not ct)


def report(sta_dir, views=None):
    """measured vs contract hold per pair class of a die_sta_related run (FF corner holds, TT setup)."""
    r = _json(Path(sta_dir) / "die_sta_related.json")
    if not isinstance(r, dict):
        print(f"HOLD-REPORT {sta_dir}: no die_sta_related.json")
        return 1
    rv = _json(views) if views else None
    if isinstance(rv, dict):
        s = rv.get("summary", {})
        print(f"HOLD-REPORT views: cores {s.get('cores_real')}/{s.get('cores')} types {s.get('types_real')}/{s.get('types')} real")
        cv = coverage(rv)
        if cv and cv["hard_macro_cores"]:
            print(f"HOLD-REPORT views HARD_MACRO (vendor view, not signed): {','.join(cv['hard_macro_cores'])}")
        if cv and not cv["complete"]:
            print(f"HOLD-REPORT views CONTRACT (not measured): cores {','.join(cv['contract_cores']) or '-'} | types {','.join(cv['contract_types']) or '-'} "
                  f"-> the verdict reads PASS_CONTRACT, never PASS")
    # KV-DIE 12-01: on a count-aligned die timed with --physical-landings every landed pair is a ringed crossing, judged by
    # the ring margins (pair_slack_gate); its single-cycle slack is INFO.  WITHOUT --physical-landings the landed class can
    # hold plain single-cycle ports (KV: 1076 unringed data ports), so its status stays as measured.
    phys = bool(r.get("physical_landings"))
    ca = r.get("count_aligned") or {}
    rows = []
    for c, cr in (r.get("corners") or {}).items():
        for k, v in (cr.get("classes") or {}).items():
            if not v.get("pairs") or c != "FF":
                continue
            hm = v.get("hold_measured") or {}
            kc = v.get("kit_contract_hold") or {}
            status = hm.get("status")
            if ca and k.startswith("landed"):
                status = "INFO (count-aligned: judged by the CA crossings, not single-cycle hold)" if phys else \
                    f"{status} (may include unringed ports: re-run with --physical-landings)"
            rows.append(dict(cls=k, pairs=v["pairs"], contract_hold_ps=v.get("worst_hold_slack_ps"),
                             kit_contract_hold_ps=kc.get("worst_hold_bound_ps"),
                             measured_hold_ps=hm.get("hold_margin_ps"), measured_pairs=hm.get("pairs_measured"),
                             unmeasured_pairs=hm.get("pairs_unmeasured"), measured_neg=hm.get("neg_pairs"),
                             status=status))
            print(f"HOLD-REPORT FF {k:14s} pairs {v['pairs']:8d} | CONTRACT all-pair {v.get('worst_hold_slack_ps')} "
                  f"kit-contract {kc.get('worst_hold_bound_ps')} | MEASURED {hm.get('hold_margin_ps')} "
                  f"({hm.get('pairs_measured')} measured, {hm.get('pairs_unmeasured')} unmeasured, neg {hm.get('neg_pairs')}) "
                  f"{status}")
    for c, x in sorted(ca.items()):
        low = [y.get("margin_lo_ps") for y in (x.get("rows") or []) if y.get("margin_lo_ps") is not None]
        st = x.get("start_skew") or {}
        print(f"HOLD-REPORT {c} count-aligned  crossings {x.get('crossings')} worst lag margin {min(low) if low else None} "
              f"below {x.get('need_ps')} ps target {x.get('below_need')} | start-skew fail {st.get('fail')}")
    Path(sta_dir, "hold_report.json").write_text(json.dumps(rows, indent=1) + "\n")
    return 0


def plan_die(path, plan):
    """die name: plan 'die' (str, or the {name, label} form of plan_vt2_d), else the physical/die_plan/<die>/ path component (die_name.die_of)."""
    import die_name
    return die_name.die_of(plan, str(Path(path).resolve()))      # the resolved path: a relative plan path still finds its die_plan/<die>/ component


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("plan")
    ap.add_argument("--out", required=True)
    ap.add_argument("--view-root", action="append", default=[])
    ap.add_argument("--records", help="release_tree_plan cache entry for this die (signed_types)")
    ap.add_argument("--fetch", action="store_true", help="read remote records over ssh")
    ap.add_argument("--digest", action="append", default=[], help="signed-export digest JSON (real_views.py digest)")
    ap.add_argument("--hard-macros", help="ot_hard_macro_record/1 JSON {macros: {module: {source, lib_tt_sha256, lib_ff_sha256, lef_sha256, pins_sha256}}}: vendor hard macros "
                    "(SRAM) accepted as HARD_MACRO (own name, not REAL) when the view files and the plan pins have exactly these shas; default <store>/hard_macros_<die>.json")
    ap.add_argument("--store", help="dir with rec_<die>.json (counter signed_types/signed_cores) and digest_<die>.json")
    argv = sys.argv[1:] if argv is None else argv
    if argv and argv[0] == "report":
        rp = argparse.ArgumentParser(prog="real_views.py report")
        rp.add_argument("sta_dir"), rp.add_argument("--views")
        b = rp.parse_args(argv[1:])
        return report(b.sta_dir, b.views)
    if argv and argv[0] == "digest":
        dp = argparse.ArgumentParser(prog="real_views.py digest")
        dp.add_argument("export"), dp.add_argument("--die", required=True), dp.add_argument("--out", required=True)
        dp.add_argument("--names", help="file of type names (one per line): read DEF pins only for these")
        dp.add_argument("--prev", help="earlier digest: reuse pins of unchanged records (default: --out when present)")
        dp.add_argument("--jobs", type=int, default=4)
        b = dp.parse_args(argv[1:])
        digest(b.export, b.die, b.out, set(Path(b.names).read_text().split()) if b.names else None,
               _json(b.prev or b.out), b.jobs)
        return 0
    a = ap.parse_args(argv)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    plan = json.loads(Path(a.plan).read_text())
    try:
        die = plan_die(a.plan, plan)
    except ValueError as e:
        print(f"real_views: {a.plan}: {e}", file=sys.stderr)
        return 2
    if a.store:         # a store was asked for: its die must be known and its files present (never a silent skip)
        st = Path(a.store)
        if not die:
            print(f"real_views: --store {a.store} given but {a.plan} names no die (plan 'die' or a physical/die_plan/<die>/ path)", file=sys.stderr)
            return 2
        if not (st / f"rec_{die}.json").exists() and not (st / f"digest_{die}.json").exists() and not a.records:
            print(f"real_views: die {die}: no rec_{die}.json and no digest_{die}.json in --store {a.store}", file=sys.stderr)
            return 2
    if not a.view_root:
        a.view_root = [str(p) for p in Path(a.plan).resolve().parents if p.parent.name == "die_plan"][:1]
    if a.store and die:
        st = Path(a.store)
        if not a.records and (st / f"rec_{die}.json").exists():
            a.records = str(st / f"rec_{die}.json")
        if (st / f"digest_{die}.json").exists():
            a.digest.append(str(st / f"digest_{die}.json"))
    recs = _json(a.records) if a.records else None
    digests = [d for d in (_json(x) for x in a.digest) if d]
    # core records may be exported under another die (shared hard cores): every digest of the store is a pin source
    shared = [d for d in (_json(x) for x in sorted(Path(a.store).glob("digest_*.json")) if str(x) not in a.digest) if d] \
        if a.store else []
    hm_path = a.hard_macros or (str(Path(a.store) / f"hard_macros_{die}.json") if a.store and die and (Path(a.store) / f"hard_macros_{die}.json").exists() else None)
    hard = None
    if hm_path:
        hd = _json(hm_path)
        if not (isinstance(hd, dict) and hd.get("schema") == "ot_hard_macro_record/1" and isinstance(hd.get("macros"), dict)):
            print(f"real_views: --hard-macros {hm_path}: not an ot_hard_macro_record/1 document with a macros object", file=sys.stderr)
            return 2
        hard = hd["macros"]
    cargs, cst = resolve_cores(plan, a.plan, a.view_root, out, recs, a.fetch, digests + shared, hard)
    targs, tst = resolve_types(plan, recs, out, a.fetch, digests)
    rpd = out / "related_pairs"
    rargs = [f"--related-pairs={rpd}"] if rpd.is_dir() and any(rpd.glob("*.json")) else []
    (out / "args.txt").write_text("".join(x + "\n" for x in cargs + targs + rargs))
    rep = dict(plan=str(a.plan), plan_sha256=_sha(a.plan), die=die, view_roots=a.view_root, records=a.records,
               digests=a.digest, cores=cst, types=tst,
               summary=dict(cores_real=sum(v["status"] == "REAL" for v in cst.values()), cores_hard_macro=sum(v["status"] == "HARD_MACRO" for v in cst.values()), cores=len(cst),
                            types_real=sum(v["status"] == "REAL" for v in tst.values()), types=len(tst)))
    (out / "real_views.json").write_text(json.dumps(rep, indent=1) + "\n")
    rep["summary"]["types_per_port"] = sum(1 for v in tst.values() if v.get("per_port"))
    s = rep["summary"]
    print(f"REAL_VIEWS cores {s['cores_real']}/{s['cores']} types {s['types_real']}/{s['types']} "
          f"(per-port {s['types_per_port']}; type views without per-port arrivals are an in-type range BOUND) "
          f"(rest on contract; reasons in {out / 'real_views.json'})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
