#!/usr/bin/env python3
"""KV-HG-STAGES 2026-12-08 (COORD: hg logic stages on the 8x2 hg form): register stages at the ASTK endpoint boundary of
the hg block.  Opt-in plan row; a plan without it binds as before.

usage: rows_kv_hgstages.py PLAN_IN PLAN_OUT REPORT --asbuilt ASBUILT [--types REGEX] [--values qi,so,ri,x0,x1,x2,x3]

Per matched partition type (default ^kv3_hg_v1p2$):
  partition_types[T].relay_depth (side sink, one ot_dp_dly D=1 per stage, cycles declared in bind_core_input_pipe.json):
    ASTK endpoint qi (command word) +qi, so[411:13] and sf (score write / count / max) +so, ri (e-row return) +ri,
    EX unit k's xa +xk; ECTL kgo / epoch / layer +qi (the engine runs in the same shifted frame as the endpoint's start).
    The e-row read request so[12:0] and the e word are not staged (ERL contract).
  partition_types[T].leaf_params: the endpoint's EX_ADD0..3 = x0..x3 (its join waits for the staged EX lanes).
  asbuilt param_regen.declare: EX_ADD0..3 default 0 for the two endpoint masters (parameters the cached netlist cannot show).
Values: measured on hgtile8 v2 positions (e16007ced3c4) at 405 um.  Bench: tools/qwen_kv_die/astk_hgstg_bench.sh.
Compiler obligation for functional use (not applied here): EXP age +so, Z start +qi+so+max(x), LMAX start +qi+so, e-row
commit +ri, the same values on every endpoint of the slice chain."""
import hashlib, json, os, re, sys

EP_MASTERS = ("qkd_astk_ep_s_e", "qkd_astk_ep_s_head_e")
EP = "astk_u_strip_u_strip_g_ep_p_u_ep"
EX = "astk_u_strip_u_strip_g_ep_p_g_ex_{}_u_ex"
ECTL = "ectl"
DEFAULT = (6, 5, 3, 8, 6, 4, 1)
NOTE = "KV-HG-STAGES"


def rows(values):
    qi, so, ri, *x = values
    out = [dict(inst=EP, port="qi", D=qi), dict(inst=EP, port="so", D=so, bits=[13, 411]), dict(inst=EP, port="sf", D=so),
           dict(inst=EP, port="ri", D=ri)]
    out += [dict(inst=EX.format(k), port="xa", D=d) for k, d in enumerate(x)]
    out += [dict(inst=ECTL, port=p, D=qi) for p in ("kgo", "epoch", "layer")]
    return [dict(r, side="sink", note=NOTE) for r in out if r["D"] > 0]


def apply(plan, types_re, values, ep_module):
    """-> (types done).  ep_module: {type: endpoint master of that type}.  Fail closed on any prior row on the same pins."""
    pt = plan.get("partition_types") or {}
    done = sorted(t for t in pt if re.search(types_re, t))
    if not done:
        raise SystemExit(f"KV-HG-STAGES: no partition type matches {types_re}")
    if len(values) != 7 or any(v < 0 for v in values):
        raise SystemExit("KV-HG-STAGES: --values needs seven non-negative integers")
    for t in done:
        new = rows(values)
        keys = {(r["inst"], r["port"]) for r in new}
        old = pt[t].get("relay_depth") or []
        clash = sorted((r.get("inst"), r.get("port")) for r in old if (r.get("inst"), r.get("port", "i" if r.get("side") == "sink" else "o")) in keys)
        if clash:
            raise SystemExit(f"KV-HG-STAGES {t}: relay_depth already has {clash}")
        if any(r.get("module") in EP_MASTERS and set(r.get("params") or {}) & {f"EX_ADD{k}" for k in range(4)}
               for r in pt[t].get("leaf_params") or []):
            raise SystemExit(f"KV-HG-STAGES {t}: EX_ADD already set")
        pt[t]["relay_depth"] = old + new
        pt[t]["leaf_params"] = (pt[t].get("leaf_params") or []) + [dict(
            module=ep_module[t], params={f"EX_ADD{k}": values[3 + k] for k in range(4)}, note=NOTE)]
    return done


def declare(asbuilt):
    """add EX_ADD0..3 (default 0 = as built) to param_regen.declare; -> True if the file changed"""
    pr = asbuilt.get("param_regen")
    if not pr:
        raise SystemExit("KV-HG-STAGES: as-built file has no param_regen section")
    d = pr.setdefault("declare", {})
    changed = False
    for m in EP_MASTERS:
        row = d.setdefault(m, {})
        for k in range(4):
            if f"EX_ADD{k}" not in row:
                row[f"EX_ADD{k}"] = 0
                changed = True
    return changed


def type_masters(plan, types_re):
    """endpoint master per matched type: the module named by the type's contents, else the body variant"""
    out = {}
    for t, row in (plan.get("partition_types") or {}).items():
        if re.search(types_re, t):
            text = json.dumps(row.get("contents")) + json.dumps(row.get("cells"))
            out[t] = EP_MASTERS[1] if EP_MASTERS[1] in text else EP_MASTERS[0]
    return out


def main(argv):
    if len(argv) < 3 or "--asbuilt" not in argv:
        raise SystemExit(__doc__)
    src, dst, rep = argv[:3]
    opt = lambda k, d: argv[argv.index(k) + 1] if k in argv else d
    types_re = opt("--types", r"^kv3_hg_v1p2$")
    values = tuple(int(v) for v in opt("--values", ",".join(map(str, DEFAULT))).split(","))
    abp = opt("--asbuilt", None)
    plan = json.load(open(src))
    done = apply(plan, types_re, values, type_masters(plan, types_re))
    ab = json.load(open(abp))
    ab_changed = declare(ab)
    if ab_changed:
        tmp = abp + ".hgstg.tmp"
        with open(tmp, "w") as f:
            json.dump(ab, f, indent=1)
        os.replace(tmp, abp)      # replace, not in-place write: a copy-on-write tree may share the inode
    with open(dst, "w") as f:
        json.dump(plan, f, indent=1)
    flops = dict(qi=572 * values[0], so=400 * values[1], ri=522 * values[2], xa=66 * sum(values[3:]), ectl=23 * values[0])
    with open(rep, "w") as f:
        json.dump(dict(row=NOTE, types=done, values=dict(zip(("qi", "so", "ri", "x0", "x1", "x2", "x3"), values)),
                       flops_per_type=flops, asbuilt_declare_changed=ab_changed,
                       row_sha256=hashlib.sha256(open(__file__, "rb").read()).hexdigest()), f, indent=1)
    print(f"{NOTE}: {done} values {values} flops/type {sum(flops.values())}")


if __name__ == "__main__":
    main(sys.argv[1:])
