"""DIE-KV-14d 10-28: KV param_regen hook = the bind-of-record hook (kvbind1025/regen_kv_2350.py, unchanged) + the PV
pair ctl TRUNK_D / FLAG_D from the BOUND (padded) column depths.

KV-HG 12-26: the tile wants all 32 column flags TRUNK_D + FLAG_D after the start, and the pads bring the columns of a pair to
TRUNK_D + law FLAG_D + k0 (k0 = as-built excess of that pair's column 0 over the check slot, extra start-tree registers).  So each
tile's FLAG_D is law FLAG_D + its own k0 (125 / 124 where the law says 123).

The law is the MAIN regen_constants.kv_pv_trunk one, evaluated by kv_pv_col_pads.plan() on the bind's own legs
(landed = bound + R8 pad):  TRUNK_D = TRUNK_D_asb + C,  FLAG_D = max_s(cmd + flag) - k0 - TRUNK_D.
Fail closed: the hook raises (bind PARAM_REGEN error) unless the bind is already equalised, i.e. every PV column command
lands at as-built + C and every column's cmd + flag total is equal per side (the kv_pv_col_pads.py table is in
land_r8_extra).  Without the pads the two parameters cannot describe the die (one check slot for 32 columns)."""
import importlib.util
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _load(name, f):
    s = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def pv_trunk(ctx):
    P = _load("kv_pv_col_pads", HERE / "kv_pv_col_pads.py")
    V = P.LegView(ctx)
    law, members = P.plan(V)
    owed = {k: (r["cmd_pad"], r["flag_pad"]) for k, r in law["columns"].items() if r["cmd_pad"] or r["flag_pad"]}
    if owed:
        raise ValueError(f"PV columns not equalised ({len(owed)} of {len(law['columns'])} owe pads, e.g. "
                         f"{dict(list(owed.items())[:4])}): add kv_pv_col_pads.py output to land_r8_extra")
    flag = {pvw: law["FLAG_D"] + law["k0"][side] for side, pvw in P.SIDES}
    params = {p: {"TRUNK_D": law["TRUNK_D"], "FLAG_D": flag[p.split("__")[0]]} for p in sorted(V.ctl)}
    return params, dict({k: law[k] for k in ("TRUNK_D_asb", "FLAG_D_asb", "C", "TRUNK_D", "FLAG_D", "k0")}, FLAG_D_tile=flag)


def regen(ctx):
    base = _load("kv_regen_2350", HERE.parent / "bind/kvbind1025/regen_kv_2350.py")
    r = base.regen(ctx)
    p, rec = pv_trunk(ctx)
    base._merge(r["params"], p, "pv_trunk")
    r["record"]["pv_trunk"] = dict(rec, rule="regen_constants.kv_pv_trunk law on the padded bind (kv_pv_col_pads.py)")
    # HG-SPLIT 11-03: ep EX lane parameters from the bound EX legs (empty unless a cut registers an EX leg)
    X = _load("kv_ex_join_regen", HERE / "kv_ex_join_regen.py")
    xp, xrec = X.ex_join(ctx)
    if xp:
        base._merge(r["params"], xp, "ex_join")
    r["record"]["ex_join"] = xrec
    # DIE-KV-97 / KV-TRANSPORT-FIX 11-09: per-EP EXP offsets (EO_E / EO_RL) and the Z calendar base (ZB_ADD) from the bound
    # ASTK chain (empty without an ASTK EP)
    O = _load("kv_ep_offset_regen", HERE / "kv_ep_offset_regen.py")
    op, orec = O.ep_offset(ctx)
    if op:
        base._merge(r["params"], op, "ep_offset")
    r["record"]["ep_offset"] = orec
    r["record"]["hook"] = "physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen.py"
    return r
