"""KV-D24 (KV-D23-COMPOSE 11-18): KV param_regen hook = kv_pv_col_regen.regen (unchanged) + KV-PVFIN-CAL FR_LEAD.

FR_LEAD law (lanes/handoff/KV-PVFIN-CAL-d24.json): kvs_attn hands the ahub R - FR_LEAD, so FR_LEAD must equal the station
count on EVERY fr bit to BOTH pvfin slices.  The stations are the asbuilt.land_intra_stations nets ahub.fr_{rz,epoch,valid}
-> pvfin.{rz,rz_epoch,rz_valid} (the bound pair leaf feeds both slices) (bind_intra_stations.py realizes them, ot_dp_dly_keep D = stages per bit), so
FR_LEAD is DERIVED from those nets: all three present with one stage count -> FR_LEAD = that count; none -> no parameter set
(FR_LEAD stays 0, byte-identical); any other subset or unequal counts -> error (the calendar would fault).

KV-HG 12-26: one chain in front of pvfin can't reach both halves (1,130 um apart).  The pvfin wrapper qkd_pv_fin_s2x8_pin_i1_rst2_rz<N> holds one chain of N
registers per half; bound by substitute_inst it gives FR_LEAD = N, and stations on the same nets as well are an error."""
import importlib.util
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ATTN = "qkd_kvs_attn_fl"
FR = {("ahub.fr_rz", "rz"), ("ahub.fr_epoch", "rz_epoch"), ("ahub.fr_valid", "rz_valid")}
WANT = {(s, f"pvfin.{d}") for s, d in FR}          # D24c: u_pvfin is ONE bound leaf; its rz/rz_epoch/rz_valid feed both slices


def _load(name, f):
    s = importlib.util.spec_from_file_location(name, f)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def fr_lead(ab):
    nets = ((ab or {}).get("land_intra_stations") or {}).get("nets") or []
    got = {(n["src"], n["dst"]): n["stages"] for n in nets if str(n.get("src", "")).startswith("ahub.fr_")
           or str(n.get("dst", "")).split(".")[0] in ("pvfin", "pvfin_lo", "pvfin_hi")}
    own = [re.search(r"_rz(\d+)$", s["module"]) for s in (ab or {}).get("substitute_inst") or [] if s.get("inst") == "pvfin"]
    own = [int(m.group(1)) for m in own if m]
    if own:
        if got or len(own) != 1 or own[0] < 1:
            raise ValueError(f"FR_LEAD: pvfin wrapper with {own} registers per half and stations {sorted(got)} on the same nets")
        return own[0], dict(nets=0, stages=own[0], rule="FR_LEAD = registers per half inside the bound pvfin wrapper")
    if not got:
        return None, dict(nets=0, note="no ahub.fr -> pvfin stations: FR_LEAD not set (0)")
    if set(got) != WANT:
        raise ValueError(f"FR_LEAD: fr station nets {sorted(got)} != the three ahub.fr -> pvfin nets {sorted(WANT)}")
    if len(set(got.values())) != 1:
        raise ValueError(f"FR_LEAD: fr station nets carry different stage counts {got} (one FR_LEAD serves every fr bit)")
    d = next(iter(got.values()))
    return d, dict(nets=len(got), stages=d, rule="FR_LEAD = stations on every ahub.fr -> pvfin bit (KV-PVFIN-CAL)")


def regen(ctx):
    base = _load("kv_pv_col_regen", HERE / "kv_pv_col_regen.py")
    r = base.regen(ctx)
    lead, rec = fr_lead(ctx.ab)
    if lead is not None:
        attn = [c.path for c in ctx.F.cells if c.module == ATTN]
        if len(attn) != 1:
            raise ValueError(f"{ATTN}: {len(attn)} instances")
        cur = r["params"].setdefault(attn[0], {})
        if "FR_LEAD" in cur and str(cur["FR_LEAD"]) != str(lead):
            raise ValueError(f"FR_LEAD set twice ({cur['FR_LEAD']} vs {lead})")
        cur["FR_LEAD"] = lead
        rec["inst"] = attn[0]
    r["record"]["fr_lead"] = rec
    r["record"]["hook"] = "physical/die_plan/qwen_kvsys/r8/kv_pv_col_regen_d24.py"
    return r
