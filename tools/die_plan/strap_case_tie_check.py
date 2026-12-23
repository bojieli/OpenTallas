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
Per instance, per bit: OK (tie net matches the bit), MISSING (no tie row), WRONG (row on the other net), CONFLICT (rows
for one pin on BOTH rails: a short, whatever the row order; the width-1 `pin[0]` and `pin` rows count as one pin),
BEYOND_WIDTH (a tie row above the declared width of a checked strap).  A tie row on a pin the values file does not list is
EXTRA (counted, information only).  Exit 0 = none of the red statuses, 1 = red, 2 = input problem: bad shape or a file that is not
an object, a row without inst / pin / net, an empty values file, a type or instance without pins, an --only that selects nothing
(a check that looked at nothing proves nothing).
SCOPE: this reads the strap_tie PLAN rows (ties.json), not the applied die database; a tie that goes through a cell, or a row that
was planned but not applied, is not seen.  strap_tie.py STRAP_CHECK=die_tied.odb is the check on the database."""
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


BASE = re.compile(r"^(.*?)(?:\[(\d+)\])?$")


def shape(values, ties):
    if not isinstance(values, dict) or not values:
        raise InputError("values file: need a non-empty {type: {instance: {pin: constant}}}")
    for typ, insts in values.items():
        if not isinstance(insts, dict) or not insts:
            raise InputError(f"values: type {typ!r} has no instances (a silent skip would read as green)")
        for inst, pins in insts.items():
            if not isinstance(pins, dict) or not pins:
                raise InputError(f"values: {typ} {inst!r} has no strap pins (a silent skip would read as green)")
    if not isinstance(ties, dict) or not isinstance(ties.get("ties"), list):
        raise InputError("ties file: need an object with a 'ties' list")
    for t in ties["ties"]:
        if not isinstance(t, dict) or not all(isinstance(t.get(k), str) for k in ("inst", "pin", "net")):
            raise InputError(f"ties file: row without string inst / pin / net: {t!r}")


def check(values, ties, only=None):
    shape(values, ties)
    rx = re.compile(only) if only else None
    nets = {}                                  # (inst, pin) -> every net a row puts on it (a set: no last-row-wins)
    for t in ties["ties"]:
        nets.setdefault((t["inst"], t["pin"]), set()).add(t["net"])
    rows, seen = [], set()
    declared = {}                              # (inst, pin) -> width, for the beyond-width test
    for typ, insts in sorted(values.items()):
        for inst, pins in sorted(insts.items()):
            for pin, val in sorted(pins.items()):
                if rx and not rx.search(pin):
                    continue
                m = SIZED.match(str(val))
                if not m or int(m.group(1)) != len(m.group(2)):
                    raise InputError(f"{inst}.{pin}: value {val!r} is not a sized binary constant")
                w, b = int(m.group(1)), m.group(2)
                declared[(inst, pin)] = w
                for i, c in enumerate(b):
                    got, found = set(), []
                    for nm in bit_names(pin, w, i):
                        if (inst, nm) in nets:
                            got |= nets[(inst, nm)]
                            found.append(nm)
                            seen.add((inst, nm))
                    want = "VDD" if c == "1" else "VSS"
                    if not got:
                        st = "MISSING"
                    elif len(got) > 1:
                        st = "CONFLICT"        # a pin on both rails is a short, whichever row came last
                    else:
                        st = "OK" if got == {want} else "WRONG"
                    rows.append(dict(type=typ, inst=inst, pin=pin, bit=w - 1 - i, want=want,
                                     tie=None if not got else "+".join(sorted(got)), status=st))
    if not rows:
        raise InputError("no strap constant selected: nothing was checked")
    for (inst, nm), ns in sorted(nets.items()):       # beyond the declared width of a checked strap
        mm = BASE.match(nm)
        base, bit = mm.group(1), mm.group(2)
        if bit is not None and (inst, base) in declared and int(bit) >= declared[(inst, base)]:
            rows.append(dict(type=None, inst=inst, pin=nm, bit=int(bit), want=None, tie="+".join(sorted(ns)),
                             status="BEYOND_WIDTH"))
            seen.add((inst, nm))
    extra = sorted(f"{i}.{p}" for (i, p) in nets if (i, p) not in seen and (not rx or rx.search(re.sub(r"\[\d+\]$", "", p))))
    return rows, extra


STATUSES = ("OK", "MISSING", "WRONG", "CONFLICT", "BEYOND_WIDTH")


def summarize(rows, extra):
    cnt = {s: sum(r["status"] == s for r in rows) for s in STATUSES}
    by = {}
    for r in rows:
        if r["status"] != "OK":
            by.setdefault((r["type"], r["inst"]), set()).add(f"{r['pin']}:{r['status']}")
    red = any(cnt[s] for s in STATUSES[1:])
    return dict(bits=len(rows), **cnt, red=red, extra_tie_rows=len(extra),
                not_ok=[dict(type=t, inst=i, pins=sorted(p)) for (t, i), p in sorted(by.items(), key=lambda kv: str(kv[0]))])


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
    except (InputError, OSError, ValueError, KeyError, AttributeError, TypeError) as e:
        print(f"strap_case_tie_check: {e}", file=sys.stderr)
        return 2
    s = summarize(rows, extra)
    if a.out:
        json.dump(dict(schema="ot_strap_case_tie_check/1", summary=s, rows=[r for r in rows if r["status"] != "OK"],
                       extra=extra), open(a.out, "w"), indent=1)
    print(f"strap_case_tie_check: {s['bits']} bits, OK {s['OK']}, MISSING {s['MISSING']}, WRONG {s['WRONG']}, "
          f"CONFLICT {s['CONFLICT']}, BEYOND_WIDTH {s['BEYOND_WIDTH']}, EXTRA rows {s['extra_tie_rows']} -> "
          f"{'RED' if s['red'] else 'GREEN'}")
    for r in s["not_ok"]:
        print(f"  not OK: {r['type']} {r['inst']}: {', '.join(r['pins'])}")
    return 1 if s["red"] else 0


if __name__ == "__main__":
    sys.exit(main())
