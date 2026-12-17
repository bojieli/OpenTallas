#!/usr/bin/env python3
"""cons_low_rows: LAYER-DEFAULT review 2 (12-17).  List every kit_wave.json row that sets OT_CONS_KIT=1 and say what the default-stack rule does to it:

  REFUSE-CERTAIN   cap below M9 (OT_CONS_MAX_LAYER unset = M6, or M2..M8) and no OT_ALLOW_LOW_STACK + reason: gen refuses it (stack13.resolve);
                   the owner decides per type: an accepted low cap gets OT_ALLOW_LOW_STACK=1 + OT_ALLOW_LOW_STACK_REASON=<owner's reason> in that row,
                   anything else is raised to M9 (or dropped).  This tool never writes a row and never invents a reason.
  M9               OT_CONS_MAX_LAYER=M9: the default stack lifts the kit top to M9, the cons cap is M9 (no override needed)
  OVERRIDE         carries OT_ALLOW_LOW_STACK=1 and a non-blank reason
  BAD-OVERRIDE     OT_ALLOW_LOW_STACK=1 without a reason (refused like REFUSE-CERTAIN) / a reason without the flag

Rows come from dies.<die>.die_gen_env (applies to every item of the die) and dies.<die>.item_env[<item>] (the live env of wave_gen_env), plus every other
dict under dies.<die> whose name starts with item_env (archived 'item_env_prev_*' lists), marked live=no.  A die-level OT_CONS_KIT row is reported once
per die with item '*'.   usage: cons_low_rows.py kit_wave.json [--tsv]   exit 0 always (a report)."""
import json
import re
import sys
from collections import Counter


def classify(env):
    on = str(env.get("OT_CONS_KIT", "")).strip()
    if on != "1":
        return None
    cap = str(env.get("OT_CONS_MAX_LAYER") or "").strip() or "M6"
    m = re.fullmatch(r"M(\d+)", cap)
    n = int(m[1]) if m else 0
    flag = str(env.get("OT_ALLOW_LOW_STACK", "")).strip() == "1"
    reason = str(env.get("OT_ALLOW_LOW_STACK_REASON", "")).strip()
    stack_off = str(env.get("OT_GEN_STACK13", "")).strip() == "0"
    low = n < 9 or stack_off
    if not low:
        return cap, "M9"
    if flag and reason:
        return cap, "OVERRIDE"
    if flag or reason:
        return cap, "BAD-OVERRIDE"
    return cap, "REFUSE-CERTAIN"


def rows(cfg):
    for die, d in (cfg.get("dies") or {}).items():
        if not isinstance(d, dict):
            continue
        env = d.get("die_gen_env")
        if isinstance(env, dict) and env.get("OT_CONS_KIT") is not None:
            yield die, "*", "die_gen_env", True, env
        for key, v in d.items():
            if key.startswith("item_env") and isinstance(v, dict):
                for item, e in v.items():
                    if isinstance(e, dict) and e.get("OT_CONS_KIT") is not None:
                        yield die, item, key, key == "item_env", e


def report(cfg):
    out = []
    for die, item, container, live, env in rows(cfg):
        c = classify(env)
        if c:
            out.append(dict(die=die, item=item, container=container, live=live, cap=c[0], klass=c[1]))
    return out


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    tsv = "--tsv" in argv
    path = next(a for a in argv if not a.startswith("--"))
    rs = report(json.load(open(path)))
    if tsv:
        print("die\titem\tcontainer\tlive\tcap\tclass")
        for r in rs:
            print("\t".join([r["die"], r["item"], r["container"], "yes" if r["live"] else "no", r["cap"], r["klass"]]))
    cnt = Counter((r["live"], r["klass"]) for r in rs)
    for (live, k), n in sorted(cnt.items(), key=lambda x: (not x[0][0], x[0][1])):
        print(f"{'live   ' if live else 'archive'} {k:15} {n}")
    print(f"total OT_CONS_KIT=1 rows: {len(rs)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
