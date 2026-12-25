#!/usr/bin/env python3
"""leg_ps_model.py: the plan timing estimator of PRE (TOOL-STAGEBAL, FABLE-TOOLING T4; owner via COORD 11-28).

Replaces the 405 um geometric hop rule with a ps estimate of a zero-logic register-to-register leg:

    slack(L) = period - clk_to_q - setup - skew - logic - k * L        (ps; L = Manhattan um between the two registers)

k (ps/um of a repeated wire) comes from a calibration table measured on placed kits, never from a guess:
  * built-in default = TOOL-STAGEBAL calibration on S81 leaf t12 c085 3_place.odb (29,680 zero-wire vs placed in-legs >= 150 um,
    stage_balance.py --calib): p50 0.624, p90 0.789 ps/um;
  * OT_PRE_PS_TABLE = JSON file {"k_ps_per_um": {"p50": .., "p90": ..}, "source": ".."} (PILOT-TOOLPLACE's ps/um table goes here);
  * OT_PRE_PS_QUANTILE (default p90: closure first, the pessimistic side of the measured spread).
The reach of one leg is the L where slack(L) = -margin (R-MINIMAL margin 42 ps).  Defaults: period 833, clk_to_q 72 (t12 report,
DFFHQNx2 RVT), setup 20, skew 50 (related-pair bound), logic 0 -> reach (733 / 0.789) = 929 um at p90.

Opt-in for the PRE checks: OT_PRE_LEG_MODEL=ps makes adv_fpconv.LEG_UM the ps reach; unset = the 405 um rule (byte-identical).
CLI: python3 -I leg_ps_model.py [--L UM ...]  prints the model, the reach and the slack / stations of each L."""
import argparse
import json
import math
import os
import sys

RULE_UM = 405.0
DEFAULT_TABLE = {"k_ps_per_um": {"p10": 0.563, "p25": 0.594, "p50": 0.624, "p75": 0.692, "p90": 0.789},
                 "source": "TOOL-STAGEBAL 11-29 calib, S81 ot_s81sl_leaf__t12 plan c085ccb76d2e 3_place.odb, 29680 in-legs >= 150 um"}
DEFAULTS = {"period": 833.0, "clk_to_q": 72.0, "setup": 20.0, "skew": 50.0, "logic": 0.0, "margin": 42.0}


def table(env=None):
    env = os.environ if env is None else env
    p = env.get("OT_PRE_PS_TABLE", "").strip()
    if not p:
        return dict(DEFAULT_TABLE)
    with open(p) as fh:
        t = json.load(fh)
    k = t.get("k_ps_per_um")
    if not isinstance(k, dict) or not k or not all(isinstance(v, (int, float)) and v > 0 for v in k.values()):
        raise ValueError(f"{p}: k_ps_per_um must be a non-empty {{quantile: ps/um > 0}} map")
    return t


def k_ps_per_um(env=None, tbl=None):
    env = os.environ if env is None else env
    tbl = table(env) if tbl is None else tbl
    q = env.get("OT_PRE_PS_QUANTILE", "p90").strip() or "p90"
    if q not in tbl["k_ps_per_um"]:
        raise ValueError(f"OT_PRE_PS_QUANTILE {q!r} not in the table ({sorted(tbl['k_ps_per_um'])})")
    return float(tbl["k_ps_per_um"][q])


def params(env=None):
    env = os.environ if env is None else env
    out = dict(DEFAULTS)
    for key in out:
        v = env.get("OT_PRE_PS_" + key.upper(), "").strip()
        if v:
            out[key] = float(v)
    return out


def slack_ps(L, k, period, clk_to_q, setup, skew, logic=0.0, **_):
    return period - clk_to_q - setup - skew - logic - k * L


def reach_um(k, period, clk_to_q, setup, skew, logic=0.0, margin=42.0, **_):
    """longest zero-logic leg with slack >= -margin (0 when the fixed part alone fails)"""
    return max(0.0, (period - clk_to_q - setup - skew - logic + margin) / k)


def stations_needed(L, reach):
    """stations a bare leg of L um needs so every hop is within reach: ceil(L / reach) - 1"""
    if reach <= 0:
        return math.inf
    return max(0, int(math.ceil(L / reach - 1e-9)) - 1)


def leg_limit_um(env=None):
    """the per-hop limit the PRE checks use: the ps reach with OT_PRE_LEG_MODEL=ps, else the 405 um rule"""
    env = os.environ if env is None else env
    if env.get("OT_PRE_LEG_MODEL", "").strip() != "ps":
        return RULE_UM
    return reach_um(k_ps_per_um(env), **params(env))


def describe(env=None):
    env = os.environ if env is None else env
    tbl = table(env)
    k = k_ps_per_um(env, tbl)
    p = params(env)
    return {"model": env.get("OT_PRE_LEG_MODEL", "") or "rule405", "k_ps_per_um": k,
            "quantile": env.get("OT_PRE_PS_QUANTILE", "p90") or "p90", "source": tbl.get("source", ""), **p,
            "reach_um": round(reach_um(k, **p), 1), "limit_um": round(leg_limit_um(env), 1)}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--L", type=float, nargs="*", default=[], help="leg lengths (um) to evaluate")
    a = ap.parse_args(argv)
    d = describe()
    print("LEGPS " + json.dumps(d, sort_keys=True))
    for L in a.L:
        s = slack_ps(L, d["k_ps_per_um"], **{k_: d[k_] for k_ in DEFAULTS})
        print("LEGPS L=%.1f um slack=%.1f ps stations=%s (rule405 stations=%d)" % (
            L, s, stations_needed(L, d["reach_um"]), stations_needed(L, RULE_UM)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
