"""KV-HG 2026-12-25: param_regen hook for the as-built netlist with boot-loaded lane values (..._kst2_hb.v.gz).

The new control tiles, calendar and ahub have no TRUNK_D / FLAG_D / ZB_ADD / AP_OFS / FR_OFS parameters: the values come from
boot words (kv_hub_boot_fields.py).  The laws of kv_pv_col_regen_d24.py still run, unchanged, on the bound lanes: they see the
as-built numbers of the old cells through a view of the design.  What they derive goes to

    record.boot_values = [{inst, param, asbuilt, bound}]      the number the boot word must carry on THIS bind

and only parameters that the bound cells really have are returned as RTL parameters.  With OT_KV_HUB_BOOT_VALUES=<file> (the
compiler's own variable) every derived value is compared with that file; a difference stops the hook.  JOIN_GO is not a law of
one lane: kv_join_go_check.py checks that the bound tiles take it from a boot field, and the file must carry >= 3 for both pairs.

FLAG_D is NOT the law's number (KV-HG 12-26).  The control tile wants all 32 column flags in one cycle, TRUNK_D + FLAG_D after the
start (rtl/hdc/nearhbm/ot_qwen_tp8_pv_wide_ctl_tbfl.sv; KV-PC-LDPR's bench: one less or more faults).  The law keeps k0 = the
amount by which column 0's as-built command + flag lane exceeds the as-built check slot (2 on pair 0, 1 on pair 1, the extra
start-tree registers CL0_0_r0_x2 / _x3), and kv_pv_col_pads.py pads every column to TRUNK_D + law FLAG_D + k0.  So the boot word
of a pair carries law FLAG_D + k0 of its side (125 / 124 where the law says 123).

AP_OFS / FR_OFS are NOT derived here: hs_* of the ahub now comes from kvhb_start, so the old delta law has no anchor.  They are
listed in record.boot_open and come from the value table."""
import copy
import importlib.util
import json
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
TILE, ATTN, AHUB = "ot_qwen_tp8_pv_wide_ctl_tbfl", "qkd_kvs_attn_fl_r18", "qkd_ahub_static_dw_st"
ASBUILT = {"TRUNK_D": 54, "FLAG_D": 58}                       # both tiles of ..._kst2.v.gz
FIELD = {"TRUNK_D": "TRUNK_D.pair{p}", "FLAG_D": "FLAG_D.pair{p}", "ZB_ADD": "Z_ADD"}


def _load(name, f):
    s = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


class _Over:
    def __init__(self, base, **kw):
        self.__dict__.update(_base=base, **kw)

    def __getattr__(self, k):
        return getattr(self._base, k)


def view(ctx):
    """the design as the old laws know it; the real cells are not touched"""
    cells, seen = [], {TILE: 0, ATTN: 0, AHUB: 0}
    for c in ctx.F.cells:
        if c.module in seen:
            seen[c.module] += 1
            c = copy.copy(c)
            c.params = dict(c.params)
            if c.module == TILE:
                c.params.update({k: str(v) for k, v in ASBUILT.items()})
            elif c.module == ATTN:
                c.module = "qkd_kvs_attn_fl"
            else:
                c.module = "kvhb_ahub_strapped"             # hides it from the delta law of kv_regen.py
        cells.append(c)
    if seen != {TILE: 2, ATTN: 1, AHUB: 1}:
        raise ValueError(f"boot-value netlist: expected 2 {TILE}, 1 {ATTN}, 1 {AHUB}; found {seen}")
    return _Over(ctx, F=_Over(ctx.F, cells=cells))


def split(ctx, params):
    """derived parameters -> (those the bound cells have, boot values)"""
    mod = {c.path: c for c in ctx.F.cells if c.module in (TILE, ATTN, AHUB)}
    keep, boot = {}, []
    for path, ps in params.items():
        for k, v in ps.items():
            c = mod.get(path)
            if c is None or k not in FIELD:
                keep.setdefault(path, {})[k] = v
                continue
            field = FIELD[k].format(p=1 if "pvw_1" in path else 0)
            boot.append(dict(inst=path, param=k, field=field, asbuilt=ASBUILT.get(k, 0), bound=int(v)))
    return keep, sorted(boot, key=lambda r: r["field"])


def compare(boot, values):
    bad = [f"{r['field']}: lanes of this bind need {r['bound']}, the value file has {values.get(r['field'])}"
           for r in boot if values.get(r["field"]) != r["bound"]]
    bad += [f"JOIN_GO.pair{p}: {values.get(f'JOIN_GO.pair{p}')} (at least 3)" for p in (0, 1)
            if not isinstance(values.get(f"JOIN_GO.pair{p}"), int) or values[f"JOIN_GO.pair{p}"] < 3]
    return bad


def flag_slot(boot, record):
    """boot FLAG_D of each pair = law FLAG_D + k0 of its side: the cycle in which the flags of the padded columns do arrive"""
    k0 = (record.get("pv_trunk") or {}).get("k0") or {}
    out = []
    for r in boot:
        if r["param"] == "FLAG_D":
            side = "N" if "pvw_1" in r["inst"] else "S"
            if type(k0.get(side)) is not int:
                raise ValueError(f"FLAG_D: record.pv_trunk.k0 has no side {side}: {k0}")
            r = dict(r, law=r["bound"], k0=k0[side], bound=r["bound"] + k0[side])
        out.append(r)
    return out


def score_depth(params, values):
    """HXK (score tag depth) of every head controller from the value table; the cores refuse a value they were not built at"""
    n = values.get("ECTL_HXK", values.get("values", {}).get("ECTL_HXK"))        # beside the boot fields, not one of them
    if not isinstance(n, int) or not 13 <= n <= 63:
        raise ValueError(f"ECTL_HXK: {n} in the value file, 13..63 expected")
    ectl = [p for p in params.values() if "RESPONSE_LAT" in p]
    for p in ectl:
        p["HXK"] = n
    return dict(value=n, controllers=len(ectl))


def v_start(d):
    """the V pass has to start at one time for every context (0 = by context, short ones fail) and at the time of the calendar"""
    F = _load("kv_hub_boot_fields", HERE.parents[3] / "tools/qwen_kv_die/kv_hub_boot_fields.py")
    v = d.get("values", d)
    if not isinstance(d.get("d_qk"), int) or not all(isinstance(v.get(n), int) for n in ("PV_START_FIX", "Z_ADD", "EXP_ADD", "PV_LAG")):
        return ["PV_START_FIX, Z_ADD, EXP_ADD, PV_LAG or d_qk missing in the value file"]
    n = F.pv_start_fix(v, d["d_qk"])
    return [] if v["PV_START_FIX"] == n else [f"PV_START_FIX {v['PV_START_FIX']}, the calendar gives {n}"]


def regen(ctx):
    r = _load("kv_pv_col_regen_d24", HERE / "kv_pv_col_regen_d24.py").regen(view(ctx))
    keep, boot = split(ctx, r["params"])
    boot = flag_slot(boot, r["record"])
    rec = dict(r["record"], boot_values=boot, boot_open=["AP_OFS", "FR_OFS"], hook="physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen_hb.py")
    f = os.environ.get("OT_KV_HUB_BOOT_VALUES")
    if f and f != "none":
        d = json.loads(Path(f).read_text())
        bad = compare(boot, d.get("values", d)) + v_start(d)
        if bad:
            raise ValueError("boot values do not fit the bound lanes: " + "; ".join(bad))
        rec["boot_values_file"] = f
        rec["ectl_hxk"] = score_depth(keep, d)
    elif f == "none" and os.environ.get("OT_BIND_PARAM_STRICT") != "1":      # said on purpose, for trials without hub_C
        rec["boot_values_status"] = "NOT COMPARED: OT_KV_HUB_BOOT_VALUES=none"
    else:
        raise ValueError(f"OT_KV_HUB_BOOT_VALUES is {f or 'not set'}: name the value file of this plan"
                         " (none is only allowed in a trial without OT_BIND_PARAM_STRICT=1)")
    return dict(r, params=keep, record=rec)
