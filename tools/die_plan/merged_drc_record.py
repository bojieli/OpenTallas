#!/usr/bin/env python3
"""Full merged-layout DRC of one routed block that contains macros (OWNER 11-30: required before such a block counts as signed
off), plus the static view check that explains the C-HIDDEN-MACRO-SHORT class without a DRC run.

  merged_drc_record.py --odb 6_final.odb --def 6_final.def[.zst] [--cores DIR]... --out OUT [--static-only]
                       [--view-sources REGISTRY.json] [--signoff signoff.json]

DIR holds one sub-directory per candidate core build, each with its signed 6_final.odb.
Steps: (1) dump every block-macro master AS THE ROUTER SAW IT from the block's own ODB (geometry + LEF); (2) for every
hard-core master find the database the consumed view was cut from (view_sources.py: the Liberty sha256 the block's sign-off
record names + that geometry -> view directory -> source ODB sha256) and take EXACTLY the candidate with that sha256: pin or
PG metal never selects a core (SIGNOFF-INTEG 12-03: builds with identical pins differ inside); signal pins that do not match
the digest-named core are an ERROR; (3) static check: every PG port rect of the view must lie on same-class PG metal of that
core DB (a port that does not is stale/false: the parent PDN lands on it and cuts into the core); (4) merged_gds_drc.py run
with the real core geometry, read from that same ODB.  -> OUT/record.json, verdict one of
  PASS         every hard core filled with its real layout, no new marker
  FAIL         new markers at a hard core (real violation of the assembled layout)
  UNVERIFIABLE a hard-core view names no source database, or no candidate is that database (the message names the sha256
               needed; fix: supply exactly that core DB / record the view's source digest beside it)
  NA           the only macros are generated memory / hard-IP abstracts, for which no layout exists
  ERROR        the check did not finish
"""
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import view_sources as VS  # noqa: E402
IMAGE = "openroad/orfs:asap7lock"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
# generated memory models and third-party hard IP: their LEF is the only model, there is no layout to merge
GENERATED = r"^(ot_sram_|ot_rom_4096|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g)"
TOL = 0.002


def generated(master):
    return re.match(GENERATED, master) is not None


def extract(odb, out, mem_gb=48):
    out = Path(out).resolve()
    if (out / "views.json").is_file() and (out / "self.json").is_file():
        return out
    out.mkdir(parents=True, exist_ok=True)
    odb = Path(odb).resolve()
    cmd = ["docker", "run", "--rm", "--memory", "%dg" % mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
           "-v", "%s:/o" % out, "-v", "%s:/db:ro" % odb.parent, "-v", "%s:/tool:ro" % HERE,
           "-e", "MDRC_ODB=/db/%s" % odb.name, "-e", "MDRC_OUT=/o", IMAGE, OPENROAD, "-python", "-no_splash", "-exit",
           "/tool/mdrc_extract.py"]
    with open(out / "extract.log", "w") as fh:
        subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if "MDRC_EXTRACT_DONE" not in (out / "extract.log").read_text():
        (out / "views.json").unlink(missing_ok=True)
        raise RuntimeError("extract failed: %s" % (out / "extract.log"))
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


def candidates(master, core_dirs):
    out = []
    for root in core_dirs:
        for d in sorted(Path(root).iterdir()):
            if d.is_dir() and d.name.split("__")[0] == master and (d / "6_final.odb").is_file():
                out.append(d)
    return out


_DIGESTS = {}


def odb_sha(path):
    st = os.stat(path)
    key = (str(path), st.st_size, st.st_mtime_ns)
    if key not in _DIGESTS:
        h = hashlib.sha256()
        with open(path, "rb") as fh:
            for chunk in iter(lambda: fh.read(1 << 22), b""):
                h.update(chunk)
        _DIGESTS[key] = h.hexdigest()
    return _DIGESTS[key]


def exact_candidate(master, core_dirs, digest):
    """-> (the candidate directory whose 6_final.odb has exactly this sha256 or None, [what was seen])"""
    seen = []
    # content decides; a directory name is only a hint for the order (12-03: qfd_..._h17_n9_s10__ed8a82db holds ODB e1054765)
    for d in sorted(candidates(master, core_dirs), key=lambda d: not digest.startswith(d.name.split("__")[-1])):
        got = odb_sha(d / "6_final.odb")
        if got == digest:
            return d, seen
        seen.append("%s: another build (%s)" % (d.name, got[:16]))
    return None, seen


def legacy_candidate(master, view, core_dirs, cache):
    """the pick for a view whose source database is unidentified (legacy mode only): among the offered builds of `master`,
    one whose signal pins all match, with the fewest false PG ports.  -> ((dir, sha256, pg check) or None, [what was tried])"""
    best, tried = None, []
    for d in candidates(master, core_dirs):
        try:
            sha = odb_sha(d / "6_final.odb")
            c = json.loads((extract(d / "6_final.odb", cache / ("%s__%s" % (master, sha[:16]))) / "self.json").read_text())
        except RuntimeError as e:
            tried.append("%s: %s" % (d.name, e))
            continue
        ok, total = pin_match(view, c)
        tried.append("%s: %d/%d signal pins" % (d.name, ok, total))
        if ok == total:
            chk = false_pg_ports(view, c)
            chk["extra_pin_metal"] = extra_pin_metal(view, c)
            if best is None or (chk["false"], chk["extra_pin_metal"]) < (best[2]["false"], best[2]["extra_pin_metal"]):
                best = (d, sha, chk)
    return best, tried


def registry_for(masters, path=None):
    """the view registry: only the explicit file (the runner builds it); without one nothing is identified"""
    return VS.load(path) if path else []


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--odb", required=True)
    ap.add_argument("--def", dest="def_", help="routed DEF (.def or .def.zst); not needed with --static-only")
    ap.add_argument("--cores", action="append", default=[])
    ap.add_argument("--core-cache", help="where core extractions are kept (default OUT/cores)")
    ap.add_argument("--view-sources", help="view registry (view_sources.py scan, signed-export digests resolved)")
    ap.add_argument("--signoff", help="the block's sign-off record (default: signoff.json beside --odb)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--static-only", action="store_true")
    ap.add_argument("--mem-gb", type=int, default=64)
    a = ap.parse_args(argv)
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    cache = Path(a.core_cache or out / "cores").resolve()
    rec = dict(schema="opentallas.merged_drc_record.v1", odb=str(a.odb))
    if os.path.isfile(a.odb):
        rec["odb_sha256"] = odb_sha(a.odb)

    def done(verdict, **kw):
        rec.update(verdict=verdict, **kw)
        (out / "record.json").write_text(json.dumps(rec, indent=1))
        print("MDRC_RECORD", verdict, json.dumps({k: rec.get(k) for k in ("design", "why")}))
        return 0 if verdict in ("PASS", "NA") else 1

    try:
        parent = json.loads((extract(a.odb, out / "p") / "views.json").read_text())
        views = parent["views"]
        rec.update(design=parent["design"], macros={m: v["insts"] for m, v in views.items()})
        hard = sorted(m for m in views if not generated(m))
        if not hard:
            return done("NA", why="only generated memory / hard-IP abstract macros (no layout exists)" if views else "no macro instances")
        chosen, missing, static, digests = {}, {}, {}, {}
        so = Path(a.signoff) if a.signoff else Path(a.odb).resolve().parent / "signoff.json"
        libs = VS.parent_libs(json.loads(so.read_text())) if so.is_file() else {}
        registry = registry_for(hard, a.view_sources)
        for m in hard:
            res = VS.resolve(m, registry, libs.get(m), VS.geom_of_view(views[m]))
            static[m] = dict(view=view_key(views[m]), view_geom=VS.geom_of_view(views[m]), view_lib_sha256=libs.get(m) or {},
                             view_src_odb_sha256=res["odb"], view_src_match=res["match"], view_src_basis=res["basis"],
                             view_dirs=res["views"], core=None, core_odb_sha256=None, exact=False)
            if not res["odb"]:
                static[m]["reason"] = res["why"]
                if not VS.legacy():
                    missing[m] = [res["why"]]
                    continue
                best, tried = legacy_candidate(m, views[m], a.cores, cache)
                if best is None:
                    missing[m] = [res["why"]] + (tried or ["no signed core DB found"])
                    continue
                chosen[m], digests[m] = best[0], best[1]
                static[m].update(core=best[0].name, core_odb_sha256=best[1], pg_ports=best[2])
                continue
            d, seen = exact_candidate(m, a.cores, res["odb"])
            if d is None:
                missing[m] = ["needs core %s odb sha256 %s" % (m, res["odb"])] + seen
                continue
            c = json.loads((extract(d / "6_final.odb", cache / ("%s__%s" % (m, res["odb"][:16]))) / "self.json").read_text())
            ok, total = pin_match(views[m], c)
            if ok != total:
                raise RuntimeError("core %s odb sha256 %s is the view's recorded source but only %d/%d signal pins match: "
                                   "wrong view provenance" % (m, res["odb"], ok, total))
            chk = false_pg_ports(views[m], c)
            chk["extra_pin_metal"] = extra_pin_metal(views[m], c)
            chosen[m], digests[m] = d, res["odb"]
            static[m].update(core=d.name, core_odb_sha256=res["odb"], exact=True, pg_ports=chk)
        inexact = ["%s: %s" % (m, static[m].get("reason") or "no exact core") for m in sorted(static) if not static[m]["exact"]]
        rec.update(static=static, missing_cores=missing, exact=not inexact, reason="; ".join(inexact) or None,
                   unidentified_mode=VS.unidentified_mode())
        if a.static_only:
            return done("STATIC", why=None)
        need = "; ".join("%s: %s" % (m, missing[m][0]) for m in sorted(missing))
        if not chosen:
            return done("UNVERIFIABLE", why="no matching core layout for %s: %s" % (", ".join(sorted(missing)), need))
        if a.def_ and Path(a.def_).is_file():
            pdef = plain_def(a.def_, out / "parent.def")
        else:                                       # old exports carry only the database
            pdef = write_def(a.odb, out)
        lefs = {m: out / "p" / "lef" / (m + ".lef") for m in views}
        cores = []
        # S81-MDRC-R3 12-03: the same-pin witness needs each core's signed ODB; a DEF core carries none, so every SHORT of such a
        # core stayed gating.  Name the ODB beside the chosen DEF (merged_gds_drc.core_odbs reads OT_MDRC_CORE_ODB_MAP).
        odb_map = core_odb_map(chosen, out)
        for m, d in sorted(chosen.items()):
            ext = cache / ("%s__%s" % (m, digests[m][:16]))
            for lef in sorted((ext / "lef").glob("*.lef")):          # macros inside the core (SRAMs): LEF needed to read its DEF
                lefs.setdefault(lef.stem, lef)
            cores.append("%s=%s" % (m, d / "6_final.odb"))          # never a DEF beside it: only the ODB is the digest checked
        empty = sorted(set(lefs) - set(chosen))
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
        rec.update(mgd={k: v.get(k) for k in ("verdict", "problems", "new_hardcore", "gating_categories", "new_parent", "new_unchecked",
                                              "parent_def_sha256", "core_sha256", "core_db_sha256", "tool_sha256", "deck_sha256", "hard_cores")})
        judged = v.get("core_db_sha256") or {}
        wrong = {m: judged.get(m) for m in chosen if judged.get(m) != digests[m]}
        if wrong:
            for m in wrong:
                static[m].update(exact=False)
            return done("ERROR", why="merged run did not judge the view's source database for %s" % wrong)
        if v["verdict"] in ("PASS", "FAIL"):
            Path(pdef).unlink(missing_ok=True)
            shutil.rmtree(out / "coredef", ignore_errors=True)
            for g in ("merged.gds", "parent_only.gds"):
                (out / "mgd" / g).unlink(missing_ok=True)
        if v["verdict"] == "FAIL":
            return done("FAIL", why="%s new markers at hard cores %s" % (v.get("new_hardcore"), v.get("gating_categories")))
        if v["verdict"] != "PASS":
            return done("ERROR", why=str(v.get("problems"))[:600])
        if missing:
            return done("UNVERIFIABLE", why="cores checked pass; no matching core layout for %s: %s" % (", ".join(sorted(missing)), need))
        return done("PASS", why=None)
    except Exception as e:  # noqa: BLE001
        return done("ERROR", why="%s: %s" % (type(e).__name__, str(e)[:600]))


if __name__ == "__main__":
    sys.exit(main())
