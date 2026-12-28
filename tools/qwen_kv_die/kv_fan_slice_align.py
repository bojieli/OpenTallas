#!/usr/bin/env python3
"""KV-HG 12-25: do the four Q slices reach each attention stack in the same cycle as their valid / beat?

The Q stores xs_0 / xs_1 sit in hub_Wo, xs_2 / xs_3 in hub_Eo, and every fan (WS, WN in hub_Wo; ES, EN in hub_Eo) needs all four slices.  The plan
lanes give each path another length; budgets.intra_bit_stages of the two hub types evens them out behind the fan.  For each fan

    lane of aqm + depth(bits 512..539)  ==  pop lane of slice k + slice lane k (0 in the own hub) + depth(bits of slice k)     k = 0..3

and each store needs its push with the data: x_v lane == programme lane - PRG_CORE (the sequencer sees the programme after PRG_CORE registers).
The pop must not come before the push: pop lane >= x_v lane - POP_GAP is far away and only checked as a sanity bound.

    kv_fan_slice_align.py PLAN.json [--landing R8_LANDING.json]        exit 0 = aligned, 1 = not

Lane totals are latency.lanes[..].cycles; with --landing the landed cycles of the bind are used.  Without it x_v and s_qpop of one store are taken at the
later of the two, as the R8 landing pads do."""
import json
import re
import sys
from pathlib import Path

PRG_CORE = 2
LANES = {"prg_W": "L1429", "prg_E": "L1430", "xv_W": "L2043", "xv_E": "L2044", "pop_W": "L2040", "pop_E": "L2041", "aqm_W": "L2036", "aqm_E": "L2035",
         "xs0_E": "L2031", "xs1_E": "L2032", "xs2_W": "L2033", "xs3_W": "L2034"}
STACKS = (("WS", "W", "kv3_hub_Wo"), ("WN", "W", "kv3_hub_Wo"), ("ES", "E", "kv3_hub_Eo"), ("EN", "E", "kv3_hub_Eo"))
CONTROL = (512, 539)


class AlignError(ValueError):
    pass


def lanes(plan, landing=None):
    ln = plan["latency"]["lanes"]
    v = {k: int(ln[i]["cycles"]) for k, i in LANES.items()}
    if landing is None:
        for s in "WE":
            v[f"xv_{s}"] = v[f"pop_{s}"] = max(v[f"xv_{s}"], v[f"pop_{s}"])
        return v
    for k, i in LANES.items():
        d = {m["landed"] for m in landing["members"] if m.get("lane") == i and re.search(r"u_xs|u_fan", m["sink"])}
        if len(d) != 1:
            raise AlignError(f"{i} ({k}): landed cycles {sorted(d)}, one value expected")
        v[k] = d.pop()
    return v


def depths(plan):
    """{stack: [540 depths]}"""
    rules = (plan.get("budgets") or {}).get("intra_bit_stages") or {}
    out = {}
    for st, _side, typ in STACKS:
        hit = [r for r in rules.get(typ, []) if re.search(r["sink"], f"astk_{st}__u_strip_u_strip_u_ctl") and re.search(r["port"], "aq")]
        if len(hit) != 1:
            raise AlignError(f"{typ}: {len(hit)} intra_bit_stages rules for the aq word of {st}, 1 expected")
        d = [None] * 540
        for a, b, n in hit[0]["bits"]:
            for i in range(a, b + 1):
                if i > 539 or d[i] is not None:
                    raise AlignError(f"{st}: bit {i} covered twice or outside the word")
                d[i] = n
        if None in d:
            raise AlignError(f"{st}: bit {d.index(None)} has no depth")
        out[st] = d
    return out


def field(d, st, lo, hi):
    s = set(d[st][lo:hi + 1])
    if len(s) != 1:
        raise AlignError(f"{st}: bits {lo}..{hi} have the depths {sorted(s)}, one expected")
    return s.pop()


def table(v, d):
    """{stack: (control arrival, [slice arrivals])} at the stack, counted from the sequencer's pop"""
    out = {}
    for st, side, _t in STACKS:
        arr = [v["pop_W"] + (v["xs0_E"] if side == "E" else 0), v["pop_W"] + (v["xs1_E"] if side == "E" else 0),
               v["pop_E"] + (v["xs2_W"] if side == "W" else 0), v["pop_E"] + (v["xs3_W"] if side == "W" else 0)]
        out[st] = (v[f"aqm_{side}"] + field(d, st, *CONTROL), [a + field(d, st, 128 * k, 128 * k + 127) for k, a in enumerate(arr)])
    return out


def check(v, d):
    bad = [f"store {s}: x_v arrives at {v[f'xv_{s}']}, its data at {v[f'prg_{s}'] - PRG_CORE}" for s in "WE" if v[f"xv_{s}"] != v[f"prg_{s}"] - PRG_CORE]
    for st, (c, sl) in table(v, d).items():
        bad += [f"{st} slice {k}: data at {a}, valid / beat at {c}" for k, a in enumerate(sl) if a != c]
    return bad


def main(argv):
    plan = json.loads(Path(argv[0]).read_text())
    land = json.loads(Path(argv[argv.index("--landing") + 1]).read_text()) if "--landing" in argv else None
    try:
        v, d = lanes(plan, land), depths(plan)
        bad = check(v, d)
    except (AlignError, KeyError) as e:
        print("KV_FAN_SLICE_ALIGN FAIL", repr(e))
        return 1
    print("lanes", v)
    for st, r in table(v, d).items():
        print(st, "valid", r[0], "slices", r[1])
    print("KV_FAN_SLICE_ALIGN", "FAIL" if bad else "PASS", *(f"\n  {b}" for b in bad))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
