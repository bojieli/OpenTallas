#!/usr/bin/env python3
"""AUTOLOOP/CONS-KV 2026-12-03: the KV die lag as the input of the pair calendar (tools/diecomp/pair_regen.py).

A lag table is autoloop.lag.v1 (physical/die_plan/qwen_kvsys/autoloop_lag.json).  KV scopes:
  lane:<type>:<bus>   delta register stages on every die lane into <bus> of every instance of partition type <type>
                      (the plan row tools/die_plan/rows_autoloop_lane.py --die KV; the BIND of that plan carries it)
  pair:CST<i> (0..5) | pair:HEAD_PREPARE_EDGES | pair:CAL_OFS | pair:COMPUTE_RECORD_TXD
                      a compute-die knob of the pair profile (no QC lane -> knob map exists; written by hand or by its owner)
Any other scope with a cycle change is an error: a lag is never ignored.

  kv_lag.py readback --plan P --lag L --base-bus-groups A --bus-groups B --json lag.json   the MEASURED lag (schema v1.4)
  kv_lag.py bind-check --plan P --lag L --base-bus-groups A --bus-groups B     does bind B carry the lag, lane by lane
  kv_lag.py check --regen OUT --plan P --lag L --base-bus-groups A --bus-groups B --tree T
                      is OUT the calendar of bind B + lag L (stale calendar / one lane not shifted / stale include or
                      profile = exit 1)
  kv_lag.py observe --regen OUT --plan P --lag L --base-bus-groups A --bus-groups B --tree T --json J
                      per lagged lane: revert it alone; which consumer notices (bind check, the calendar's own prep)
Stdlib only."""
import argparse
import copy
import gzip
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
PAIR_SCOPE = re.compile(r"pair:(CST([0-5])|HEAD_PREPARE_EDGES|CAL_OFS|COMPUTE_RECORD_TXD)")
LANE_SCOPE = re.compile(r"lane:([^:]+):([^:]+)")


class LagError(ValueError):
    pass


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def load_json(path):
    p = str(path)
    with (gzip.open(p, "rt") if p.endswith(".gz") else open(p)) as f:
        return json.load(f)


def bus_groups_file(path):
    """BIND_DIR or file -> the bus_groups json(.gz) file"""
    p = Path(path)
    if p.is_dir():
        for n in ("bus_groups.json", "bus_groups.json.gz"):
            if (p / n).is_file():
                return p / n
        raise LagError(f"no bus_groups.json in {p}")
    return p


def entries(lag):
    """lag table path | dict | None -> entries that change a cycle"""
    if lag is None:
        return []
    t = load_json(lag) if not isinstance(lag, dict) else lag
    if t.get("schema") != "autoloop.lag.v1" or (t.get("entries") and t.get("die") != "KV"):
        raise LagError(f"not a KV autoloop.lag.v1 table: schema {t.get('schema')} die {t.get('die')}")
    out = []
    for e in t.get("entries") or []:
        if e["scope"].startswith("latch:") or ("|" in e["scope"] and not e["delta_cycles"]):
            if e["delta_cycles"]:
                raise LagError(f"{e['scope']}: a latch form change carries 0 cycles")
            continue
        if not e["delta_cycles"] and e.get("rate", 1) == 1 and e.get("access_cycles", 1) == 1:
            continue
        if e.get("rate", 1) != 1 or e.get("access_cycles", 1) != 1:
            raise LagError(f"{e['scope']}: NO-CONSUMER: only register stages (delta_cycles) are consumed")
        if not (LANE_SCOPE.fullmatch(e["scope"]) or PAIR_SCOPE.fullmatch(e["scope"])):
            raise LagError(f"{e['scope']}: NO-CONSUMER: unknown KV lag scope")
        out.append(e)
    return out


def pair_knobs(knobs, ents):
    """profile knobs with the pair:* entries added"""
    k = copy.deepcopy(knobs)
    for e in ents:
        m = PAIR_SCOPE.fullmatch(e["scope"])
        if not m:
            continue
        if m.group(2) is not None:
            k["CST"][int(m.group(2))] += e["delta_cycles"]
        else:
            k[m.group(1)] += e["delta_cycles"]
    return k


def lane_delta(plan, ents):
    """{lane id: cycles} of the lane:* entries"""
    sys.path.insert(0, str(REPO / "tools/die_plan"))
    import rows_autoloop_lane as R
    out = {}
    for e in ents:
        m = LANE_SCOPE.fullmatch(e["scope"])
        if not m:
            continue
        ids = R.dst_lanes(plan, m.group(1), m.group(2))
        if not ids:
            raise LagError(f"{e['scope']}: no lane lands there")
        for i in ids:
            out[i] = out.get(i, 0) + e["delta_cycles"]
    return out


def members(bg):
    out = {}
    for g in bg["landing"]:
        for m in g["members"]:
            k = (g["sink"], m["sink_port"], m["source"], json.dumps(m.get("sink_bits")), json.dumps(m.get("source_bits")))
            if k in out:
                raise LagError(f"duplicate bus_groups member {k}")
            out[k] = (m["lane"], m["asbuilt_stages"], m["bound_stages"], m["landed_stages"])
    return out


def changed_lanes(base_bg, bg):
    """{lane: members whose bound or landed depth differs from the base}"""
    a, b = members(base_bg), members(bg)
    out = {}
    for k in set(a) & set(b):
        if a[k][2:] != b[k][2:]:
            out[b[k][0]] = out.get(b[k][0], 0) + 1
    return out


def bind_check(base_bg, bg, delta):
    """-> (failures, facts).  The LANE carries the lag: every member of a lagged lane has bound_stages = base + delta.  Its
    landed depth is bound + the receiver pad the bind derives: a member that already waited longer keeps its landed age
    ('absorbed'), and the re-derived R8 landing table may pad members of OTHER lanes to keep a word aligned
    ('compensated').  Both are legal because the calendar is compiled from this bind's landed depths; they are reported."""
    a, b = members(base_bg), members(bg)
    bad, seen, other, absorbed = [], {}, [], []
    if set(a) != set(b):
        bad.append(f"bind member set differs from the base ({len(set(a) - set(b))} gone, {len(set(b) - set(a))} new)")
    for k in sorted(set(a) & set(b)):
        lane = b[k][0]
        db, dl = b[k][2] - a[k][2], b[k][3] - a[k][3]
        if lane in delta:
            seen[lane] = seen.get(lane, 0) + 1
            if db != delta[lane]:
                bad.append(f"lane {lane} not shifted by {delta[lane]}: {k[0]}.{k[1]} <- {k[2]} bound {a[k][2]} -> {b[k][2]}")
            elif dl != delta[lane]:
                absorbed.append(dict(lane=lane, sink=k[0], port=k[1], source=k[2], landed_delta=dl))
        elif db or dl:
            other.append(dict(lane=lane, sink=k[0], port=k[1], source=k[2], delta=dl, bound_delta=db))
    for lane in delta:
        if lane not in seen:
            bad.append(f"lane {lane}: no bus_groups member (this lag is read by nobody)")
    return bad, dict(lagged_members=seen, absorbed=absorbed, compensated=other)


def readback(base_bg, bg, requested, shas=None):
    """diecomp lag.json (INPUT-SCHEMA v1.4): what the re-bound die HAS, never request + delta.  Absolute bound / landed ages
    of every member of every lane, the base ages beside them, and which lanes moved ('requested' | 'compensated' | '')."""
    a, b = members(base_bg), members(bg)
    lanes = {}
    for k in sorted(b):
        lane = b[k][0]
        row = lanes.setdefault(lane, dict(requested=requested.get(lane, 0), moved="", members=[]))
        base = a.get(k)
        m = dict(sink=k[0], port=k[1], source=k[2], bound=b[k][2], landed=b[k][3],
                 base_bound=None if base is None else base[2], base_landed=None if base is None else base[3])
        row["members"].append(m)
        if base is None or base[2:] != b[k][2:]:
            row["moved"] = "requested" if lane in requested else "compensated"
    return dict(schema="diecomp.lag.v1", die="KV", source=shas or {}, lanes=lanes)


def revert_lane(base_bg, bg, lane):
    """bg with the members of one lane put back to their base depths"""
    a = members(base_bg)
    out = copy.deepcopy(bg)
    n = 0
    for g in out["landing"]:
        for m in g["members"]:
            if m["lane"] != lane:
                continue
            k = (g["sink"], m["sink_port"], m["source"], json.dumps(m.get("sink_bits")), json.dumps(m.get("source_bits")))
            if k in a and (m["bound_stages"], m["landed_stages"]) != a[k][2:]:
                m["bound_stages"], m["landed_stages"] = a[k][2], a[k][3]
                n += 1
    if not n:
        raise LagError(f"lane {lane}: nothing to revert")
    return out


PREP_FILES = ("die_ages_bound_padded.json", "relay_stages_bound.json", "boot_ages_bound_padded.json", "vport_dq_pads.json")


# run_mu833.sh runs prep with: the caller's variables, then asbuilt kv_flags.env (set -a, overrides the caller), then the
# selected-pair overrides; the compile-only exports (EMB_WIN, CONTROLLER_CORE, service pad, link image ...) come later
CALLER_KEYS = ("OT_KV_CORE_SPLITS", "OT_KV_HEAD_PREP_EDGES", "OT_KV_MU_FRAME_F", "OT_KV_MU_LINK_WINDOWS", "OT_KV_ASTK_ZB_ADD",
               "OT_KV_TOKEN_PERIOD")
OVERRIDE_KEYS = ("OT_KV_COMPUTE_RECORD_TXD", "OT_KV_CAL_OFS", "OT_KV_ROPE_OVL", "OT_KV_RETIRE_SUCCESSOR", "OT_KV_RETIRE_LOGICAL")


def compile_env(regen):
    env = {}
    for line in (Path(regen) / "img/compile.env").read_text().splitlines():
        m = re.match(r'(?:declare -x |export )?(OT_KV_\w+)=(.*)$', line)
        if m:
            env[m.group(1)] = m.group(2).strip().strip("'\"")
    return env


def regen_prep_env(regen):
    """(environment the regen's prep ran with, its asbuilt dir)"""
    asb = Path(regen) / "img/asbuilt_rtl6"
    done = compile_env(regen)
    env = {k: done[k] for k in CALLER_KEYS if k in done and k != "OT_KV_TOKEN_PERIOD"}
    r = subprocess.run(["bash", "-c", 'set -a; . "$1"; env -0', "sh", str(asb / "kv_flags.env")], capture_output=True,
                       env={"PATH": os.environ.get("PATH", "/usr/bin:/bin")}, check=True)
    for kv in r.stdout.split(b"\0"):
        k, _, v = kv.decode().partition("=")
        if k.startswith("OT_KV_"):
            env[k] = v
    env.update({k: done[k] for k in OVERRIDE_KEYS if k in done})
    return env, asb


def with_bind_side(bg_obj, bg_path, tmp):
    """write a mutated bus_groups beside copies of the bind side files prep reads"""
    Path(tmp).mkdir(parents=True, exist_ok=True)
    # prep checks V words on the bound die (kv_boot_v36 price_v_words): it needs these beside bus_groups
    for n in (f + z for f in ("bind_core_input_pipe.json", "bind_names.json", "bind_sinks.json", "asbuilt_sources.json") for z in ("", ".gz")):
        s = Path(bg_path).parent / n
        if s.is_file():
            shutil.copyfile(s, Path(tmp) / n)
    p = Path(tmp) / "bus_groups.json"
    p.write_text(json.dumps(bg_obj))
    return p


def prep_of(tree, bg_path, regen, tmp):
    cmd_env, asb = regen_prep_env(regen)
    boot = Path(tree) / "physical/die_plan/qwen_kvsys/boot_v36"
    out = Path(tmp)
    out.mkdir(parents=True, exist_ok=True)
    cmd = [sys.executable, str(boot / "kv_boot_v36.py"), "prep", "--rs", str(asb / "relay_stages.json"), "--model",
           str(asb / "static_model.json"), "--groups", str(bg_path), "--core-splits", cmd_env["OT_KV_CORE_SPLITS"],
           "--out", str(out)]
    r = subprocess.run(cmd, cwd=str(tree), capture_output=True, text=True,
                       env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **cmd_env))
    if r.returncode:
        return dict(refused=(r.stderr.strip().splitlines() or ["?"])[-1][:300])
    return dict({n: sha(out / n) for n in PREP_FILES}, kst=kst_of(tree, bg_path))


def kst_of(tree, bg_path):
    """the bind values the pair image is built from (run_mu833.sh KST / HRT / EMBRT), or the refusal"""
    kst = Path(tree) / "physical/die_plan/qwen_kvsys/boot_v36/kst.py"
    out = []
    for flag in ([], ["--host-rt"], ["--emb-rt"]):
        r = subprocess.run([sys.executable, str(kst), *flag, str(bg_path)], capture_output=True, text=True,
                           env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"))
        out.append(r.stdout.strip() if not r.returncode else "refused: " + r.stderr.strip()[-200:])
    return "|".join(out)


def check_regen(regen, bg_path, base_bg_path, delta, tree, xdie=True):
    """failures of 'REGEN is the calendar of bind bg_path, which carries delta over base_bg_path'"""
    regen = Path(regen)
    bad = []
    bg = load_json(bg_path)
    bad += ["BIND " + x for x in bind_check(load_json(base_bg_path), bg, delta)[0][:12]]
    rec = json.loads((regen / "regen.json").read_text())
    measured = regen / "lag.json"
    if not measured.is_file():
        bad.append("LAG-RECORD missing: the regen wrote no measured lag.json")
    elif json.loads(measured.read_text())["lanes"] != readback(load_json(base_bg_path), bg, delta)["lanes"]:
        bad.append("LAG-RECORD stale: lag.json is not what this bind has")
    with tempfile.TemporaryDirectory() as td:
        got = prep_of(tree, bg_path, regen, td)
    if "refused" in got:
        bad.append("CALENDAR prep refuses this bind: " + got["refused"])
    else:
        for n in PREP_FILES:
            have = sha(regen / "img/prep" / n)
            if have != got[n]:
                bad.append(f"CALENDAR stale: {n} of the regenerated calendar is not what this bind gives")
    if "refused" not in got:
        built = "|".join(rec["recipe"][k] for k in ("KST", "HRT", "EMBRT"))
        if got["kst"] != built:
            bad.append(f"IMAGE stale: pair image built with KST|HRT|EMBRT {built}, this bind gives {got['kst']}")
    if rec["inputs"]["bus_groups_sha256"] != sha(bg_path) and not bad:
        bad.append("CALENDAR was compiled from another bus_groups file (same ages)")
    if xdie:
        r = subprocess.run([sys.executable, str(REPO / "tools/qwen_static_schedule/xdie_period_check.py"), "--record",
                            str(regen / "record"), "--compute-image", str(regen / "include" / rec["include_name"]),
                            "--kv-profile", str(regen / "profiles" / rec["profile_name"] / "kv_dcal.profile.json")],
                           capture_output=True, text=True)
        if r.returncode:
            bad += ["XDIE " + x for x in r.stdout.splitlines() if x.startswith("FAIL")][:8] or ["XDIE " + r.stderr[-300:]]
    return bad


def observe(regen, bg_path, base_bg_path, delta, tree):
    """per lane the bind moved (lagged or compensated), revert it alone: {lane: {kind, bind_check, calendar_prep}}"""
    bg, base = load_json(bg_path), load_json(base_bg_path)
    out = {}
    with tempfile.TemporaryDirectory() as td:
        full = prep_of(tree, bg_path, regen, td + "/full")
        for lane in sorted(set(delta) | set(changed_lanes(base, bg))):
            mut = revert_lane(base, bg, lane)
            p = with_bind_side(mut, bg_path, td + "/" + lane)
            got = prep_of(tree, p, regen, td + "/" + lane + "/prep")
            changed = sorted(n for n in PREP_FILES + ("kst",) if got.get(n) != full.get(n))
            out[lane] = dict(kind="lagged" if lane in delta else "compensated",
                             bind_check="FAIL" if bind_check(base, mut, delta)[0] else "PASS",
                             calendar_prep="OBSERVED" if "refused" in got or changed else "UNOBSERVED",
                             calendar_changed=changed, calendar_refused=got.get("refused"))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("cmd", choices=("bind-check", "check", "observe", "readback"))
    ap.add_argument("--plan")
    ap.add_argument("--lag")
    ap.add_argument("--base-bus-groups", required=True)
    ap.add_argument("--bus-groups", required=True)
    ap.add_argument("--regen")
    ap.add_argument("--tree")
    ap.add_argument("--revert-lane", help="mutation: the bind with this one lane left unshifted")
    ap.add_argument("--json")
    ap.add_argument("--each-moved-lane", action="store_true",
                    help="check: also revert every lane the bind moved (lagged AND R8-compensated), one at a time; each must FAIL")
    a = ap.parse_args(argv)
    bgp, base = bus_groups_file(a.bus_groups), bus_groups_file(a.base_bus_groups)
    ents = entries(a.lag)
    delta = lane_delta(load_json(a.plan), ents) if ents else {}
    with tempfile.TemporaryDirectory() as td:
        if a.revert_lane:
            bgp = with_bind_side(revert_lane(load_json(base), load_json(bgp), a.revert_lane), bgp, td)
        if a.cmd == "readback":
            got = readback(load_json(base), load_json(bgp), delta, dict(base_bus_groups_sha256=sha(base), bus_groups_sha256=sha(bgp),
                                                                       request_lag_sha256=sha(a.lag) if a.lag else None))
            text = json.dumps(got, indent=0) + "\n"
            if a.json:
                Path(a.json).write_text(text)
            moved = {k: v["moved"] for k, v in got["lanes"].items() if v["moved"]}
            print("KV_LAG readback lanes", len(got["lanes"]), "moved", json.dumps(moved))
            return 0
        if a.cmd == "bind-check":
            bad, facts = bind_check(load_json(base), load_json(bgp), delta)
        elif a.cmd == "check":
            bad, facts = check_regen(a.regen, bgp, base, delta, a.tree), {}
            if a.each_moved_lane:
                base_obj, on_obj = load_json(base), load_json(bgp)
                for lane in sorted(changed_lanes(base_obj, on_obj)):
                    p = with_bind_side(revert_lane(base_obj, on_obj, lane), bgp, td + "/" + lane)
                    got = check_regen(a.regen, p, base, delta, a.tree, xdie=False)
                    # the bus_groups hash alone is an identity check, not an observation of this lane
                    seen = [x for x in got if not x.startswith(("CALENDAR was compiled from another", "LAG-RECORD"))]
                    facts[lane] = "FAIL" if seen else "UNOBSERVED"
                    print("MOVED_LANE", lane, "mutation", facts[lane])
                    if not seen:
                        bad.append(f"lane {lane}: leaving it unshifted is not observed")
        else:
            bad, facts = [], observe(a.regen, bgp, base, delta, a.tree)
    out = dict(schema="diecomp.kv_lag_check.v1", cmd=a.cmd, lanes=delta, verdict="FAIL" if bad else "PASS",
               failures=bad, facts=facts)
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")
    for x in bad[:12]:
        print("FAIL", x)
    if a.cmd == "observe":
        for k, v in facts.items():
            print(k, json.dumps(v))
    print(f"KV_LAG {a.cmd} {out['verdict']} lanes {len(delta)} failures {len(bad)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
