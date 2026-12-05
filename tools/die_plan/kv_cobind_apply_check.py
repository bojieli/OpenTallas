#!/usr/bin/env python3
"""KV + compute joint rebind APPLY gate, static checks (a) and (b) (KV-INTEG 2026-12-05).  Check (c), the pair
co-simulation, is run separately (rtl/test/mu_qwen_pair/run_rec.sh); it cannot see a one-sided rebind (no D2D link in the
vehicle), which is why these two checks gate APPLY.

usage: kv_cobind_apply_check.py KVBIND [--kv-tree T] [--qc-tree T] [--record DIR] [--kv-profile JSON] [--out JSON]
  KVBIND      the KV bind directory (m2: .../m2/bind)
  --kv-tree   the KV gate tree of that bind (default KVBIND/../tree)
  --qc-tree   the tree whose compute include is checked (default: this checkout)
  --record    the pair record compiled on that bind (default: results/rtl/kv_pair_cobind_d2_1205 of this checkout)
  --kv-profile  the KV calendar ROM profile the KV side binds (default: the one installed in the KV tree,
              dcal_rom/profiles/cal_pair_regen; absent = KV side not rebound = FAIL)
Exit 0 only when both checks PASS.  Reads only; writes --out when given."""
import argparse, json, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INC = "rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh"
PROFILE = "physical/die_plan/qwen_kvsys/dcal_rom/profiles/cal_pair_regen/kv_dcal.profile.json"
RECORD = "results/rtl/kv_pair_cobind_d2_1205"


def find_lanelat(o):
    """the QC-KV:lanelat row (the dict that carries pair and state) anywhere in peer_abi's JSON"""
    if isinstance(o, dict):
        if o.get("pair") == "QC-KV:lanelat" and "state" in o:
            return o
        o = list(o.values())
    if isinstance(o, list):
        for v in o:
            r = find_lanelat(v)
            if r:
                return r
    return None


def run(argv):
    return subprocess.run([sys.executable, "-B", *map(str, argv)], capture_output=True, text=True, timeout=900)


def check_a(qc, record, profile):
    if profile is None or not Path(profile).is_file():
        return False, f"no KV calendar ROM profile ({profile}): KV side not rebound"
    if not (Path(record) / "d2d_cal_image.svh").is_file():
        return False, f"no pair record at {record}"
    p = run([ROOT / "tools/qwen_static_schedule/xdie_period_check.py", "--record", record, "--compute-image", qc / INC,
             "--kv-profile", profile])
    lines = (p.stdout + p.stderr).strip().splitlines()
    ok = p.returncode == 0 and any(l.startswith("XDIE_PERIOD PASS") for l in lines)
    return ok, " | ".join(lines[-4:])[:900]


def check_b(qc, kvtree, bind):
    if not (Path(bind) / "bus_groups.json").is_file():
        return False, f"no {bind}/bus_groups.json"
    p = run([ROOT / "tools/die_plan/peer_abi.py", "gate", "--die", "qwen_kvsys", "--tree", kvtree, "--bind-out", bind,
             "--peer", f"qwen_compute={qc}"])
    try:
        row = find_lanelat(json.loads(p.stdout[p.stdout.index("{"):]))
    except ValueError:
        row = None
    if row is None:
        return False, f"no QC-KV:lanelat row (peer_abi rc {p.returncode}): {(p.stderr or p.stdout)[-400:]}"
    return row["state"] == "MATCH", f"{row['state']}: {row.get('detail', '')}"[:900]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("bind"); ap.add_argument("--kv-tree"); ap.add_argument("--qc-tree"); ap.add_argument("--record")
    ap.add_argument("--kv-profile"); ap.add_argument("--out")
    a = ap.parse_args(argv)
    bind = Path(a.bind).resolve()
    kvtree = Path(a.kv_tree).resolve() if a.kv_tree else bind.parent / "tree"
    qc = Path(a.qc_tree).resolve() if a.qc_tree else ROOT
    record = Path(a.record).resolve() if a.record else qc / RECORD
    profile = Path(a.kv_profile).resolve() if a.kv_profile else kvtree / PROFILE
    res = dict(bind=str(bind), kv_tree=str(kvtree), qc_tree=str(qc), record=str(record), kv_profile=str(profile))
    for key, label, fn in (("a", "xdie_period_check (both sides)", lambda: check_a(qc, record, profile)),
                           ("b", "peer_abi QC-KV:lanelat", lambda: check_b(qc, kvtree, bind))):
        try:
            ok, why = fn()
        except (OSError, subprocess.SubprocessError) as e:
            ok, why = False, f"{type(e).__name__}: {e}"
        res[key] = dict(check=label, verdict="PASS" if ok else "FAIL", detail=why)
        print(f"({key}) {label}: {res[key]['verdict']}  {why}")
    res["verdict"] = "PASS" if res["a"]["verdict"] == res["b"]["verdict"] == "PASS" else "FAIL"
    print("APPLY-STATIC", res["verdict"], "(check (c) pair co-sim is separate)")
    if a.out:
        Path(a.out).write_text(json.dumps(res, indent=1) + "\n")
    return 0 if res["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
