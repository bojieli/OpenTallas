#!/usr/bin/env python3
"""Export the signed hard-core timing view of an ALREADY SIGNED run (CORE-VIEWS-1, COORD 10-28).

The die STA (die_sta_related.py --core-view MODULE=VIEWDIR) reads VIEWDIR/{<module>_tt.lib, <module>_ff.lib,
<module>.core.json, provenance.json (kit.pins_sha256 / kit.pins_canon_sha256 / kit.outline_um)}.  The autopilot
publishes that view when it archives a run it signed off (autopilot.PROBE_VIEW_READ + view_payload + the view part of
PROBE_ARCHIVE).  This is the same exporter with a command line for runs signed before (or outside) the autopilot: it
runs the autopilot's own PROBE_VIEW_READ on the kit / base / signoff dirs, builds the view with view_payload, and
writes the same files.  No second exporter: the view content and the pin identity (die_sta_related.canon_sha256) are
the autopilot's.

What it adds for a hand-signed run, all recorded in provenance.json 'export':
  * the verdict says what the run is (signoff.json verdict + the routed-LEC record when one is given), never the
    autopilot chain text;
  * signoff.json sha256 + generated time, and a FRESHNESS check: the signed 6_final.odb (base) must not be newer
    than signoff.json 'generated' (stale sign-off log lesson, 10-27) -- a newer odb makes the view 'incomplete';
  * kit.pins_sha256 = whole-file sha256 of the kit pins.json when the kit freeze/core record carries none, and that
    pins.json is copied into the view (die_sta_related.signed_pins_doc verifies the signed pin content by that sha,
    which enables the exact MX/MY/R180 mirror match).
It never re-runs sign-off and never edits the run.

  export_view.py --kit KIT --signoff KIT/signoff/signoff.json --out VIEWS_ROOT --die s81 [--base BASE] [--lec lec.json]
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import autopilot as AP  # noqa: E402


def zst_sha256(p):
    """sha256 of the DECOMPRESSED bytes of a .zst (zstd -dc); a broken .zst raises"""
    h = hashlib.sha256()
    pr = subprocess.Popen(["zstd", "-dc", "--", str(p)], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    for blk in iter(lambda: pr.stdout.read(1 << 20), b""):
        h.update(blk)
    if pr.wait():
        raise OSError("stored %s is broken (zstd -dc failed)" % p)
    return h.hexdigest()


def db_sha256(p):
    """content sha256 of a 6_final.odb (plain) or .zst (decompressed bytes), computed once per file: cached by (path, size, mtime_ns, inode) in
    $OT_EXPORT_VIEW_SHA_CACHE (default ~/.local/state/export_view_sha_cache.json); a changed file misses the cache, an unreadable cache is ignored"""
    p = str(p)
    st = os.stat(p)
    key = "%s|%d|%d|%d" % (os.path.realpath(p), st.st_size, st.st_mtime_ns, st.st_ino)
    cf = os.environ.get("OT_EXPORT_VIEW_SHA_CACHE") or os.path.expanduser("~/.local/state/export_view_sha_cache.json")
    try:
        cache = json.loads(Path(cf).read_text())
    except (OSError, ValueError):
        cache = {}
    if isinstance(cache, dict) and isinstance(cache.get(key), str):
        return cache[key]
    got = zst_sha256(p) if p.endswith(".zst") else sha256(p)
    if not isinstance(cache, dict):
        cache = {}
    cache[key] = got
    try:
        os.makedirs(os.path.dirname(cf), exist_ok=True)
        tmp = "%s.%d.tmp" % (cf, os.getpid())
        Path(tmp).write_text(json.dumps(cache))
        os.replace(tmp, cf)
    except OSError:
        pass                      # best effort: the next export hashes again
    return got


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def run_probe(code, args):
    """run an autopilot probe locally (the same code the autopilot runs over ssh)"""
    r = subprocess.run([sys.executable, "-I", "-c", code, json.dumps(args)], capture_output=True, text=True, timeout=600)
    for line in r.stdout.splitlines():
        if line.startswith("AP_JSON "):
            return json.loads(line[8:])
    raise RuntimeError(f"probe failed rc {r.returncode}: {r.stderr[-400:]}")


def find_base(kit, module):
    """the run's results dir holding <module>.lef: ORFS run/results/asap7/<design>/base, or an autopilot archive's
    <archive>/base next to <archive>/kit; None when there is none"""
    cands = (sorted(Path(kit).glob("run/results/asap7/*/base")) + sorted(Path(kit).glob("*/run/results/asap7/*/base"))
             + [Path(kit).parent / "base"])
    for c in cands:
        if c.is_dir() and (module is None or (c / f"{module}.lef").exists()):
            return str(c)
    return None


def parse_time(s):
    try:
        return datetime.datetime.fromisoformat(str(s)).timestamp()
    except (TypeError, ValueError):
        return None


def so_record(signoff):
    d = json.loads(Path(signoff).read_text())
    corners = d.get("corners") or {}

    def wns(c, key):
        v = corners.get(c) or corners.get(c.upper()) or {}
        return v.get(key) if isinstance(v, dict) else None
    return d, dict(verdict=d.get("verdict"), path=str(signoff), tt_wns=wns("tt", "std_wns_max"),
                   ff_wns=wns("ff", "std_wns_min"), core_latency=d.get("core_latency"))


def lec_all_shown(lec_doc):
    """Read canonical superset coverage, falling back only for legacy records."""
    superset = lec_doc.get("superset_vec")
    if isinstance(superset, dict) and "all_shown" in superset:
        return superset["all_shown"]
    return lec_doc.get("all_shown")


def pin_access(lef):
    """DIE-QC-97 11-10 (DRT-0073 class, QC NK/NL centre ck on M5 under blanket M5-M7): record, never gate, whether every
    signal pin of the exported abstract can be reached (abstract_detail.access_report: edge pin, or an OBS-free via
    landing plus a free spot on every layer up to its top OBS layer).  A view that fails it cannot be placed in any
    parent as is (DRT-0073): it needs the detailed + pin window form (counted_child_views.view_detail, or
    tools/die_plan/abstract_detail.py splice --pin-window-um --window-detail), which keeps this signed LEF untouched."""
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    try:
        import abstract_detail as AD
        lines = Path(lef).read_text().splitlines(keepends=True)
        rep = AD.access_report(lines)
        bad = sorted(p for p, e in rep["pins"].items() if not e["ok"])
        out = dict(ok=not bad, top_layer=rep["top_layer"], signal_pins=len(rep["pins"]), without_access=bad[:32],
                   n_without_access=len(bad))
        if bad:
            out["form"] = AD.export_plan(lines)
        return out
    except (OSError, ValueError, ImportError) as exc:
        return dict(ok=None, error=str(exc)[:200])
    finally:
        sys.path.remove(str(HERE.parent / "die_plan"))


def corner_guard(files, mod):
    """lib_corner_guard on the TT/FF pair about to be published (None when either lib is missing)"""
    tt, ff = files.get(f"{mod}_tt.lib"), files.get(f"{mod}_ff.lib")
    if not (mod and tt and ff and os.path.isfile(tt) and os.path.isfile(ff)):
        return None
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    try:
        import lib_corner_guard as LCG
        r = LCG.check(tt, ff)
    finally:
        sys.path.remove(str(HERE.parent / "die_plan"))
    return {k: v for k, v in r.items() if k != "allowance"}


def export(kit, signoff, out_root, die, base=None, lec=None, src_commit=None, flow_tag=None, note=None, clock_witness_dir=None):
    kit = os.path.realpath(kit)
    sdoc, so = so_record(signoff)
    sdir = os.path.dirname(os.path.realpath(signoff))
    probe_args = {"kit": kit, "base": base or kit, "signoff_dir": sdir}
    if clock_witness_dir is not None:
        probe_args["clock_witness_dir"] = os.path.realpath(clock_witness_dir)
    first = run_probe(AP.PROBE_VIEW_READ, probe_args)
    base = base or find_base(kit, first.get("module")) or kit
    probe_args["base"] = base
    r = run_probe(AP.PROBE_VIEW_READ, probe_args) if base != kit else first
    lec_doc = json.loads(Path(lec).read_text()) if lec else {}
    lec_v = lec_doc.get("verdict") or lec_doc.get("result")
    j = dict(id="export-view:" + sha256(signoff)[:12], die=die, type=r.get("module") or "?", src=kit,
             geom="n/a (view export of a signed run; geometry was reviewed at sign-off)",
             chain=dict(lec_verdict=lec_v, lec=lec, lec_all_shown=lec_all_shown(lec_doc)),
             src_commit=src_commit or sdoc.get("src_commit"), flow_tag=flow_tag or sdoc.get("flow_tag"))
    mod = r.get("module")
    lib_basis = dict(r.get("lib_basis") or {})     # VIEW-LIB-1122: the probe itself now falls back to the base ETM
    for corner, orfs in (("tt", "tc"), ("ff", "bc")):     # the routed run's own ETM (ORFS finish write_timing_model of
        rel, alt = f"{mod}_{corner}.lib", os.path.join(base, f"{mod}_{orfs}.lib")   # 6_final), as s81_eco/publish_view.sh
        if not os.path.isfile(alt) and os.path.isfile(os.path.join(base, f"{mod}_{orfs.upper()}.lib")):
            orfs = orfs.upper()     # SS26-TOK 11-04: kits name the FF ETM <mod>_BC.lib; lower-case only left the view incomplete
            alt = os.path.join(base, f"{mod}_{orfs}.lib")
        if mod and rel not in (r.get("files") or {}) and os.path.isfile(alt):
            r.setdefault("files", {})[rel] = alt
            r.setdefault("files_sha256", {})[rel] = sha256(alt)
            lib_basis[rel] = f"base {mod}_{orfs}.lib (ORFS finish ETM of 6_final; no kit/views or signoff-dir lib)"
    view, gates, problems = AP.view_payload(r, j, so)
    lib_corner = corner_guard(view["files"], mod)      # a TT-like "FF" ETM (two-scene write_timing_model, bc scene) must not be published
    if lib_corner and lib_corner["status"] == "REFUSED":
        problems.append(f"FF library is not an FF library ({lib_corner['reason']}); make views/<mod>_ff.lib with tools/die_plan/kit_views_per_corner.sh (by-hand command in its header)")
    for rel, src in sorted(view["files"].items()):         # TOOLFIX 12-24 (QC-REBUILD-3): a failed copy left 0-byte libs and the view still said complete
        if os.path.isfile(src) and os.path.getsize(src) == 0:
            problems.append(f"{rel} is empty (0 bytes): {src}")
    prov = view["provenance"]
    kitblk = prov["kit"]
    pf = os.path.join(kit, "pins.json")
    if os.path.isfile(pf):
        view["files"]["pins.json"] = pf
        if not kitblk.get("pins_sha256"):
            kitblk.update(pins_sha256=sha256(pf), pins_sha256_basis="kit pins.json (no freeze/core pins_sha256)")
    odb = os.path.join(base, "6_final.odb")
    odb_seen = odb if os.path.isfile(odb) else (odb + ".zst" if os.path.isfile(odb + ".zst") else None)   # DB-ZST: a zst-only unit still has a stale-sign-off check (the .zst mtime)
    gen = parse_time(sdoc.get("generated"))
    fresh = None
    rec_sha = str((sdoc.get("inputs") or {}).get("odb_sha256") or sdoc.get("odb_sha256") or "").lower()
    fresh_basis = None
    if odb_seen and len(rec_sha) >= 12:
        # the record names the database it signed: compare CONTENT (plain bytes, through zstd -dc for a .zst); mtime is only the fallback
        got = db_sha256(odb_seen)
        fresh, fresh_basis = (got.startswith(rec_sha) or rec_sha.startswith(got)), "sha256 of the database content vs the sign-off record"
        if not fresh:
            problems.append(os.path.basename(odb_seen) + " content sha256 %s differs from the sign-off record %s (stale sign-off record)" % (got[:12], rec_sha[:12]))
    elif odb_seen and gen is not None:
        fresh, fresh_basis = os.path.getmtime(odb_seen) <= gen + 60, "mtime <= signoff generated + 60 s (the record names no database sha)"
        if not fresh:
            problems.append(os.path.basename(odb_seen) + " is newer than signoff.json generated (stale sign-off record)")
    else:
        problems.append("NOT CHECKED: stale sign-off check (" + ("no 6_final.odb or 6_final.odb.zst in " + base if not odb_seen else "signoff.json has no database sha and no readable 'generated' time") + ")")
    if (so.get("verdict") or "").upper() not in ("SIGNED", "PASS", "SIGNED-OFF", "SIGNED_OFF"):
        problems.append(f"signoff.json verdict {so.get('verdict')!r} is not SIGNED")
    prov.update(verdict=f"SIGNED (signoff.py verdict {so.get('verdict')}"
                        + (f"; routed LEC {lec_v}" if lec else "; routed LEC record not given") + ")",
                views_status="signoff" if not problems else "incomplete: " + "; ".join(problems),
                autopilot_id=None)
    prov["export"] = dict(tool="tools/autopilot/export_view.py (autopilot PROBE_VIEW_READ + view_payload)",
                          exported=datetime.datetime.now().astimezone().isoformat(timespec="seconds"),
                          kit=kit, base=base, signoff=os.path.realpath(signoff), signoff_sha256=sha256(signoff),
                          signoff_generated=sdoc.get("generated"), odb=odb_seen,
                          odb_not_newer_than_signoff=fresh, odb_freshness_basis=fresh_basis, lec=lec, note=note, lib_basis=lib_basis or None,
                          files_sha256={k: sha256(v) for k, v in sorted(view["files"].items())})
    prov["export"]["lib_corner"] = gates["lib_corner"] = lib_corner
    gates.update(view_complete=not problems, view_problems=problems)
    lef_src = view["files"].get(f"{mod}.lef") if mod else None
    if lef_src and os.path.isfile(lef_src):
        prov["export"]["pin_access"] = gates["pin_access"] = pin_access(lef_src)
    if not mod:
        raise SystemExit("no module found (kit freeze/core record or a single base LEF)")
    vd = Path(out_root) / mod
    vd.mkdir(parents=True, exist_ok=True)
    for rel, src in sorted(view["files"].items()):
        (vd / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, vd / rel)
    if view.get("core"):
        (vd / f"{mod}.core.json").write_text(json.dumps(view["core"], indent=1))
    (vd / "provenance.json").write_text(json.dumps(prov, indent=1))
    (vd / "gates.json").write_text(json.dumps(gates, indent=1))
    closure, cprob = close_view(vd, kit, mod, signoff)
    prov["export"]["closed"] = closure
    if cprob:
        problems.extend(cprob)
        prov["views_status"] = "incomplete: " + "; ".join(problems)
        gates.update(view_complete=False, view_problems=problems)
    (vd / "provenance.json").write_text(json.dumps(prov, indent=1))
    (vd / "gates.json").write_text(json.dumps(gates, indent=1))
    return dict(module=mod, view=str(vd), complete=not problems, problems=problems,
                pins_sha256=kitblk.get("pins_sha256"), pins_canon_sha256=kitblk.get("pins_canon_sha256"),
                child_clock_witness=prov.get("child_clock_witness"))


def close_view(vd, kit, mod, signoff):
    """KITPACK-CLOSE-1115 (COORD r221, F1): close the exported view (signoff copy + landing_evidence); see hard_landing.close_view"""
    sys.path.insert(0, str(HERE.parent / "die_plan"))
    import hard_landing as HL
    return HL.close_view(vd, kit, mod, signoff)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--kit", required=True)
    ap.add_argument("--signoff", required=True, help="the SIGNED signoff.json of the run")
    ap.add_argument("--out", required=True, help="views root; the view goes to OUT/<module>/")
    ap.add_argument("--die", required=True)
    ap.add_argument("--base", help="run results dir with <module>.lef (default: found under the kit)")
    ap.add_argument("--lec", help="routed LEC json of the signed netlist")
    ap.add_argument("--src-commit")
    ap.add_argument("--flow-tag")
    ap.add_argument("--note")
    ap.add_argument("--clock-witness-dir", type=Path,
                    help="retain an exact separately measured native clock witness; copy only, no STA")
    a = ap.parse_args(argv)
    res = export(a.kit, a.signoff, a.out, a.die, a.base, a.lec, a.src_commit, a.flow_tag, a.note, a.clock_witness_dir)
    print(json.dumps(res))
    if a.clock_witness_dir and (res.get("child_clock_witness") or {}).get("status") != "RETAINED":
        return 2
    return 0 if res["complete"] else 2


if __name__ == "__main__":
    sys.exit(main())
