"""PARAM-PENDING-RULES (KV-HG-V3 12-16, COORD ruling option 2): rules of the die param_regen hook that do NOT depend on the step
that failed, applied when the hook ends PENDING on a stale pair image.

Why: bind.Binder.regen_params treated a hook that raises 'pair image ... is stale for this bind' as all-or-nothing, so every
parameter the hook derives stayed at its as-built value.  For the KV ECTL frames that left RESPONSE_LAT 80 / QK_ISSUE_AGE 91 in
every hg bound RTL while the plan lanes land at 26 / 37 (regen_constants.kv_ectl: 32 of 32 frames), and the hardened quarters'
CORE_QK / CORE_RL guard then refused elaboration of every hg kit (issue #129).  The ECTL law (RESPONSE_LAT = 8 + D(krq) + D(krs),
QK_ISSUE_AGE = max(34, RESPONSE_LAT + 11)) reads only the landed krq/krs depths, never the pair image, so it applies on its own.

Each rule: rule(binder) -> {"params": {leaf path: {param: value}}, "record": {...}} or None (not applicable on this die)."""
import importlib.util
import re
from pathlib import Path

KV_REGEN_REL = "physical/die_plan/qwen_kvsys/bind/kv_regen.py"


def _load_kv_regen(base):
    f = Path(base) / KV_REGEN_REL
    if not f.is_file():
        return None
    s = importlib.util.spec_from_file_location("kv_regen_pending_rule", f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def ectl(binder):
    """KV ECTL RESPONSE_LAT / QK_ISSUE_AGE from the landed krq / krs depths (the kv_regen.py law); one value for all frames"""
    cells = binder.F.cells
    if not any(re.search(r"qkd_ectl3_kiss_st", c.module) for c in cells):
        return None
    KR = _load_kv_regen(binder.base)
    if KR is None:
        return None
    legs = KR._legs(binder)
    req_by_src = {}
    for (c, pn, i), (sp, spn, landed, asb) in legs.items():
        if landed is not None and spn.startswith("req_") and pn == "kreq":
            req_by_src.setdefault(sp, set()).add(landed)
    rts = {}
    for ci, c in enumerate(cells):
        if not re.search(r"qkd_ectl3_kiss_st", c.module):
            continue
        krq = KR._one(set(req_by_src.get(c.path, set())), f"ECTL {c.path} krq")
        krs = KR._one({landed for (cc, pn, i), (sp, spn, landed, asb) in legs.items()
                       if cc == ci and pn.startswith("rsp_") and landed is not None}, f"ECTL {c.path} krs")
        rts[c.path] = dict(krq=krq, krs=krs, RT=KR.LANDING_SEG + krq + krs)
    vals = {v["RT"] for v in rts.values()}
    if len(vals) != 1:
        raise ValueError(f"ECTL: K round trips differ per frame {sorted(vals)} (the hardened children take one "
                         "RESPONSE_LAT): equalise krq/krs in the plan or the r8 table")
    rt = vals.pop()
    qk = KR.qk_issue_age(rt)
    return dict(params={p: dict(RESPONSE_LAT=rt, QK_ISSUE_AGE=qk) for p in rts},
                record=dict(rule="RESPONSE_LAT = 8 + krq + krs; QK_ISSUE_AGE = max(34, RESPONSE_LAT + 11) (kv_regen.py law, "
                                 "independent of the pair image)", frames=len(rts), RESPONSE_LAT=rt, QK_ISSUE_AGE=qk,
                            krq=sorted({v["krq"] for v in rts.values()}), krs=sorted({v["krs"] for v in rts.values()})))


RULES = (("ectl", ectl),)


def apply_pending(binder):
    """-> (params, record): every rule that applies.  A rule that cannot decide leaves its parameters at the as-built values and
    is NAMED in record[name]['error'] (never a per-frame guess, never raised)."""
    params, record = {}, {}
    for name, rule in RULES:
        try:
            r = rule(binder)
        except Exception as e:
            record[name] = dict(error=str(e)[:300])
            continue
        if r:
            for p, ps in r["params"].items():
                params.setdefault(p, {}).update(ps)
            record[name] = r["record"]
    return params, record
