#!/usr/bin/env python3
"""Tests of the die_trial.py --tap-overrides logic (functions pulled out by ast, no die_trial import).  Env OT_TAP_OVERRIDES_SRC names a mutated copy of
die_trial.py (test_die_trial_tap_overrides_mutants.py: each mutant must make this fail)."""
import ast, hashlib, math, re, sys, tempfile
from pathlib import Path
import os
SRC = os.environ.get("OT_TAP_OVERRIDES_SRC") or str(Path(__file__).with_name("die_trial.py"))
tree = ast.parse(Path(SRC).read_text())
want = {"load_tap_overrides", "apply_tap_overrides", "check_tap_overrides", "_clock_port_lines_with_overrides", "clock_port_lines"}
WP = []
REC = [None]
ns = {"WRITTEN_PORTS": WP, "TAP_OVERRIDES_REC": REC, "math": math, "re": re, "hashlib": hashlib, "Path": Path, "TAP_OVERRIDES_FILE": "", "TAP_OVERRIDE_MAX_UM": 0.5}
for n in tree.body:
    if isinstance(n, ast.FunctionDef) and n.name in want:
        exec(compile(ast.Module([n], []), SRC, "exec"), ns)
assert want <= set(ns), "functions missing"
flag_node = [n for n in ast.walk(tree) if isinstance(n, ast.If) and "getattr(a, 'tap_overrides'" in ast.unparse(n.test)]
rec_node = [n for n in ast.walk(tree) if isinstance(n, ast.If) and "TAP_OVERRIDES_REC[0] is not None" in ast.unparse(n.test)]
assert len(flag_node) == 1 and len(rec_node) == 1, "flag / kit.json wiring blocks not found"


class FakeP:
    """parts A (no flip) and B (flipped in x and y: die = origin - type); to_die(part, (x, y))"""
    def to_type(self, part, xy):
        x, y = xy
        return (100.0 - x, 200.0 - y) if part == "B" else ((x - 10.0, y - 20.0) if part == "A" else (x, y))

    parts = {"A": {"type": "T1"}, "B": {"type": "T1"}, "C": {"type": "T2"}}

    def to_die(self, part, xy):
        x, y = xy
        return (100.0 - x, 200.0 - y) if part == "B" else ((10.0 + x, 20.0 + y) if part == "A" else (x, y))


P = FakeP()
tap_ports = [("t_a", 0, 0, "A", "p", 0), ("t_b", 0, 0, "B", "p", 0), ("t_c", 0, 0, "C", "p", 0)]
base_out = ["place_pin -pin_name root -layer M8 -location {0.000 0.000} -pin_size {0.32 0.08}",
            "place_pin -pin_name t_a -layer M8 -location {10.500 20.500} -pin_size {0.32 0.08}",
            "place_pin -pin_name t_b -layer M8 -location {90.500 180.500} -pin_size {0.32 0.08}",
            "place_pin -pin_name t_c -layer M9 -location {5.000 6.000} -pin_size {0.04 0.32}"]
base_w = [("t_a", "M8", 10.5, 20.5, 10.34, 20.46, 10.66, 20.54), ("t_b", "M8", 90.5, 180.5, 90.34, 180.46, 90.66, 180.54), ("t_c", "M9", 5.0, 6.0, 4.98, 5.84, 5.02, 6.16)]
fails = []


def check(name, cond):
    if not cond:
        fails.append(name)


def refuses(f):
    try:
        f()
    except SystemExit:
        return True
    return False


# 1 unflipped part: type-frame (0.02, 0.04) -> die (0.02, 0.04)
o, w, ap = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_a": ("T1", 0.02, 0.04)})
check("A line", o[1] == "place_pin -pin_name t_a -layer M8 -location {10.520 20.540} -pin_size {0.32 0.08}")
check("A port", abs(w[0][2] - 10.52) < 1e-9 and abs(w[0][3] - 20.54) < 1e-9 and abs(w[0][4] - 10.36) < 1e-9 and abs(w[0][7] - 20.58) < 1e-9)
check("A others", o[2] == base_out[2] and w[1] == base_w[1] and o[0] == base_out[0])
# 2 flipped part B: type (0.02, -0.04) -> die (-0.02, +0.04)
o, w, ap = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_b": ("T1", 0.02, -0.04)})
check("B flipped line", o[2] == "place_pin -pin_name t_b -layer M8 -location {90.480 180.540} -pin_size {0.32 0.08}")
check("B flipped port", abs(w[1][2] - 90.48) < 1e-9 and abs(w[1][3] - 180.54) < 1e-9 and abs(w[1][4] - 90.32) < 1e-9)
# 3 all rows applied (none ignored)
ov = {"t_a": ("T1", 0.0, 0.02), "t_b": ("T1", 0.0, 0.02), "t_c": ("T2", 0.0, -0.02)}
o, w, ap = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, ov)
check("three applied", len(ap) == 3 and sum(1 for a, b in zip(o, base_out) if a != b) == 3)
chk = ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o, w, ap)
check("check passes", chk == {"ports": 3, "differ": 3})
# 4 refusals
check("unknown tap", refuses(lambda: ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_x": ("T1", 0.0, 0.02)})))
check("wrong type", refuses(lambda: ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_a": ("T2", 0.0, 0.02)})))
# 5 the kit-end check catches: an extra changed port, a port moved wrongly, a dropped override
o2, w2 = list(o), list(w)
w2[2] = (w2[2][0], w2[2][1], w2[2][2] + 0.001) + w2[2][3:]
check("check: wrong shift", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o, w2, ap)))
o3 = list(o); o3[3] = base_out[3]
check("check: line not applied", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o3, w, ap)))
w4 = list(w); w4[0] = base_w[0]
check("check: port not applied", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o, w4, ap)))
o5, w5, ap5 = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_a": ("T1", 0.0, 0.02)})
check("check: extra ports differ", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o5, w, ap5)))
# 6 file loader
tmp = Path(tempfile.mkdtemp())
f = tmp / "ok.tsv"; f.write_text("type\ttap\tdx_um\tdy_um\nT1\tt_a\t0\t0.02\n")
check("loader ok", ns["load_tap_overrides"](str(f)) == {"t_a": ("T1", 0.0, 0.02)})
for nm, body in (("empty", "type\ttap\tdx_um\tdy_um\n"), ("short", "T1\tt_a\t0\n"), ("big", "T1\tt_a\t0\t0.9\n"), ("nan", "T1\tt_a\tnan\t0\n"), ("dup", "T1\tt_a\t0\t0.01\nT1\tt_a\t0\t0.02\n")):
    g = tmp / (nm + ".tsv"); g.write_text(body)
    check("loader refuses " + nm, refuses(lambda g=g: ns["load_tap_overrides"](str(g))))
check("loader missing", refuses(lambda: ns["load_tap_overrides"](str(tmp / "none.tsv"))))
check("loader off", ns["load_tap_overrides"]("") == {})

# 7 end check is not circular: a wrong-sign move with an agreeing record is caught through to_type
bad_ap = [(a[0], a[1], a[2], a[3], a[4], -a[5], -a[6]) for a in ap]
ob, wb, _ = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_b": ("T1", 0.02, -0.04)})
wrong_w = list(base_w); wrong_w[1] = ("t_b", "M8", 90.5 + 0.02, 180.5 - 0.04, 90.34 + 0.02, 180.46 - 0.04, 90.66 + 0.02, 180.54 - 0.04)  # type-frame shift applied raw on the flipped part
wrong_o = list(base_out); wrong_o[2] = "place_pin -pin_name t_b -layer M8 -location {90.520 180.460} -pin_size {0.32 0.08}"
wrong_ap = [("t_b", "T1", "M8", 0.02, -0.04, 0.02, -0.04)]
check("check: wrong frame with agreeing record", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, wrong_o, wrong_w, wrong_ap)))
# 8 the place_pin line text is read: port right, line off by 0.3 in x
o9, w9, ap9 = ns["apply_tap_overrides"](P, tap_ports, base_out, base_w, {"t_a": ("T1", 0.0, 0.02)})
o9b = list(o9); o9b[1] = o9b[1].replace("{10.500", "{10.800")
check("check: line off by 0.3", refuses(lambda: ns["check_tap_overrides"](P, tap_ports, base_out, base_w, o9b, w9, ap9)))
# 9 wiring: clock_port_lines through the file, the stubbed base and WRITTEN_PORTS
f2 = tmp / "wire.tsv"; f2.write_text("type\ttap\tdx_um\tdy_um\nT1\tt_b\t0.02\t-0.04\nT1\tt_a\t0\t0.02\n")
def base_stub(P_, root, tps):
    WP[:] = base_w
    return list(base_out)
ns["_clock_port_lines_base"] = base_stub
ns["TAP_OVERRIDES_FILE"] = ""
r0 = ns["clock_port_lines"](P, (0, 0), tap_ports)
check("wiring off: base lines", r0 == base_out and WP == base_w and REC[0] is None)
ns["TAP_OVERRIDES_FILE"] = str(f2)
r1 = ns["clock_port_lines"](P, (0, 0), tap_ports)
check("wiring on: lines moved", r1[1].endswith("-pin_size {0.32 0.08}") and "{10.500 20.520}" in r1[1] and "{90.480 180.540}" in r1[2] and r1[3] == base_out[3])
check("wiring on: WRITTEN_PORTS moved", WP[0][3] != base_w[0][3] and WP[1][2] != base_w[1][2] and WP[2] == base_w[2])
check("wiring on: record", REC[0] is not None and REC[0]["n"] == 2 and REC[0]["sha256"] == hashlib.sha256(f2.read_bytes()).hexdigest() and REC[0]["check"] == {"ports": 3, "differ": 2})
# 10 the flag reaches TAP_OVERRIDES_FILE; the record reaches kit.json meta
ns["TAP_OVERRIDES_FILE"] = ""
class NS: pass
a_ = NS(); a_.tap_overrides = str(f2)
fns = dict(ns, a=a_, ap=None); exec(compile(ast.Module([flag_node[0]], []), SRC, "exec"), fns)
check("flag sets TAP_OVERRIDES_FILE", fns["TAP_OVERRIDES_FILE"] == str(f2.resolve()))
meta = {}
exec(compile(ast.Module([rec_node[0]], []), SRC, "exec"), dict(ns, meta=meta))
check("kit.json tap_overrides", meta.get("tap_overrides", {}).get("sha256") == REC[0]["sha256"])
print("FAILED:", fails) if fails else print("PASS all checks")


def test_tap_overrides():
    assert not fails, f"FAILED: {fails}"


if __name__ == "__main__":
    sys.exit(1 if fails else 0)

