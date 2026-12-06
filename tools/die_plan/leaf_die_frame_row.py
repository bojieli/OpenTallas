#!/usr/bin/env python3
"""leaf_die_frame_row.py row {in} {out} {report} <die_frame_stretch args>   (LEAF-REG2 12-06)
Plan-row form of die_frame_stretch.py (COL-DIEFRAME): the die-level radical channel arm for leaf types (every facing core pair >= --gap-um,
partitions / ports / lanes moved in ONE die-frame step map, so G0 sees no 'port geometry != type geometry in the die frame').  Writes the
tool's report plus intended_drops = added clock taps of the input plan that the re-derived grid renamed / dropped (row_gate COMPOSEDROP)."""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
for p in (str(HERE), str(HERE.parents[1])):
    if p not in sys.path:
        sys.path.insert(0, p)


def tap_keys(P):
    return {"partition_types.%s.clock.added_taps[name=%s]" % (tn, e.get("name")) for tn, t in P.get("partition_types", {}).items()
            for e in ((t.get("clock") or {}).get("added_taps") or [])}


def main(argv):
    if not argv or argv[0] != "row" or len(argv) < 4:
        sys.exit("usage: leaf_die_frame_row.py row IN OUT REPORT [die_frame_stretch args]")
    plan, out, report, rest = argv[1], argv[2], argv[3], argv[4:]
    import die_frame_stretch as DF
    before = tap_keys(json.load(open(plan)))
    DF.main([plan, out] + rest + ["--report", report])
    after = tap_keys(json.load(open(out)))
    r = json.load(open(report))
    drops = set(before - after)
    # name-keyed tap tables of every type whose taps the stretch renumbered: row_gate COMPOSEDROP (RD100: 644 clock.tap_window.per_port_ps.<type>.clk_t<n>
    # drops); the drop list takes fnmatch patterns over the dotted path
    for tn, v in (r.get("types") or {}).items():
        if isinstance(v, dict) and v.get("taps"):
            for tab in ("tap_window", "tap_offset"):
                drops.add("clock.%s.per_port_ps.%s.*" % (tab, tn))
    r["intended_drops"] = sorted(drops)
    Path(report).write_text(json.dumps(r, indent=1) + "\n")
    print("intended_drops", len(r["intended_drops"]))


if __name__ == "__main__":
    main(sys.argv[1:])
