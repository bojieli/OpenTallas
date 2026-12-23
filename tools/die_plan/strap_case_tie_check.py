#!/usr/bin/env python3
"""strap_case_tie_check: every strap constant the die timing may assume has a physical tie row of the same value.

A constant that exists in the plan (partitions[].id_straps, count straps) is only a constant on the die if the strap pin is
tied to VDD (1) or VSS (0) in the die netlist.  A die STA that sets set_case_analysis on a strap pin is justified by that
tie row and by nothing else, so a case-analysis constant without a tie row, or with the opposite net, is RED.  (A false path
would stay true when a tie went missing; a case analysis must not.)

  strap_case_tie_check.py --values strap_values.json --ties ties.json [--only REGEX] [--out report.json]

--values  strap_tie.py --values file {type: {instance: {pin: "W'bBITS"}}}   (the constants the timing may assume)
--ties    strap_tie.py plan output (opentallas.strap_tie.v1) {ties: [{inst, pin, net}]}
--only    restrict to strap pins matching REGEX (e.g. '^strap_rst_ph$'); default every strap pin of the values file
Per instance, per bit: OK (tie net matches the bit), MISSING (no tie row), WRONG (row on the other net).  A tie row on a
pin the values file does not list is reported as EXTRA (information, not red).  Exit 0 = no MISSING / WRONG, 1 = red, 2 = input.
An empty values file or an --only that selects nothing is exit 2 (a check that looked at nothing proves nothing)."""
import argparse
import json
import re
import sys

SIZED = re.compile(r"^(\d+)'[bB]([01]+)$")


class InputError(ValueError):
    pass


def bit_names(pin, width, idx):
    """tie-row pin names that may carry bit `idx` (msb first in the constant) of a strap of `width` bits"""
    lsb = width - 1 - idx
    return [f"{pin}[{lsb}]"] + ([pin] if width == 1 else [])


def check(values, ties, only=None):
    rx = re.compile(only) if only else None
    tie = {}
    for t in ties.get("ties", []):
        tie[(t["inst"], t["pin"])] = t["net"]
    rows, seen = [], set()
    for typ, insts in sorted(values.items()):
        for inst, pins in sorted(insts.items()):
            for pin, val in sorted(pins.items()):
                if rx and not rx.search(pin):
                    continue
                m = SIZED.match(str(val))
                if not m or int(m.group(1)) != len(m.group(2)):
                    raise InputError(f"{inst}.{pin}: value {val!r} is not a sized binary constant")
                w, b = int(m.group(1)), m.group(2)
                for i, c in enumerate(b):
                    got = None
                    for nm in bit_names(pin, w, i):
                        if (inst, nm) in tie:
                            got = (nm, tie[(inst, nm)])
                            seen.add((inst, nm))
                            break
                    want = "VDD" if c == "1" else "VSS"
                    st = "MISSING" if got is None else ("OK" if got[1] == want else "WRONG")
                    rows.append(dict(type=typ, inst=inst, pin=pin, bit=w - 1 - i, want=want,
                                     tie=None if got is None else got[1], status=st))
    if not rows:
        raise InputError("no strap constant selected: nothing was checked")
    extra = sorted(f"{i}.{p}" for (i, p) in tie if (i, p) not in seen and (not rx or rx.search(re.sub(r"\[\d+\]$", "", p))))
    return rows, extra


def summarize(rows, extra):
    cnt = {s: sum(r["status"] == s for r in rows) for s in ("OK", "MISSING", "WRONG")}
    by = {}
    for r in rows:
        if r["status"] != "OK":
            k = (r["type"], r["inst"])
            by.setdefault(k, set()).add(r["pin"])
    return dict(bits=len(rows), **cnt, red=bool(cnt["MISSING"] or cnt["WRONG"]), extra_tie_rows=len(extra),
                not_ok=[dict(type=t, inst=i, pins=sorted(p)) for (t, i), p in sorted(by.items())])


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--values", required=True)
    ap.add_argument("--ties", required=True)
    ap.add_argument("--only")
    ap.add_argument("--out")
    a = ap.parse_args(argv)
    try:
        values = json.load(open(a.values))
        ties = json.load(open(a.ties))
        if ties.get("schema") != "opentallas.strap_tie.v1":
            raise InputError(f"{a.ties}: schema {ties.get('schema')!r}, need opentallas.strap_tie.v1")
        rows, extra = check(values, ties, a.only)
    except (InputError, OSError, ValueError) as e:
        print(f"strap_case_tie_check: {e}", file=sys.stderr)
        return 2
    s = summarize(rows, extra)
    if a.out:
        json.dump(dict(schema="ot_strap_case_tie_check/1", summary=s, rows=[r for r in rows if r["status"] != "OK"],
                       extra=extra), open(a.out, "w"), indent=1)
    print(f"strap_case_tie_check: {s['bits']} bits, OK {s['OK']}, MISSING {s['MISSING']}, WRONG {s['WRONG']} -> "
          f"{'RED' if s['red'] else 'GREEN'}")
    for r in s["not_ok"]:
        print(f"  not OK: {r['type']} {r['inst']}: {', '.join(r['pins'])}")
    return 1 if s["red"] else 0


if __name__ == "__main__":
    sys.exit(main())
