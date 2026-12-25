#!/usr/bin/env python3
"""test_v2g_mutants.py: breaks the --tap-overrides logic of die_trial.py in the source, one thing at a time, and requires test_die_trial_tap_overrides.py to go red for each"""
import subprocess, sys, tempfile
from pathlib import Path
H = Path(__file__).parent; SRC = (H / "die_trial.py").read_text(); TEST = str(H / "test_die_trial_tap_overrides.py")
MUT = {
 "frame conversion skipped (die shift = type shift)": ("ddx, ddy = m[0] - o[0], m[1] - o[1]", "ddx, ddy = dx, dy"),
 "wrong sign on the flipped instance": ("ddx, ddy = m[0] - o[0], m[1] - o[1]", "ddx, ddy = -(m[0] - o[0]), -(m[1] - o[1])"),
 "one row ignored": ("for tp, (tn, dx, dy) in sorted(ov.items()):", "for tp, (tn, dx, dy) in sorted(ov.items())[:-1]:"),
 "type check dropped": ('P.parts[part]["type"] != tn', "False"),
 "end check: differ set not compared": ("if sorted(differ) != sorted(want):", "if False:"),
 "end check: type-frame shift not compared": ("if abs(n1[0] - n0[0] - dx) > 1e-3 or abs(n1[1] - n0[1] - dy) > 1e-3:", "if False:"),
 "end check: line count not compared": ("if nlines != len(want):", "if False:"),
 "end check: line text not compared": ('if f"{w[2]:.3f}" != m.group(2) or f"{w[3]:.3f}" != m.group(3):', "if False:"),
 "wiring a: returns unmoved lines": ("    return out2\n\n\ndef clock_port_lines", "    return out\n\n\ndef clock_port_lines"),
 "wiring b: WRITTEN_PORTS not replaced": ("    WRITTEN_PORTS[:] = written2\n", "    pass\n"),
 "wiring c: override skipped": ("    if not ov:\n        return out\n", "    return out\n"),
 "wiring d: end check not run": ("chk = check_tap_overrides(P, tap_ports, out, base_written, out2, written2, applied)", "chk = {}"),
 "wiring e: clock_port_lines bypasses": ("    return _clock_port_lines_with_overrides(P, root_xy, tap_ports)", "    return _clock_port_lines_base(P, root_xy, tap_ports)"),
 "wiring f: flag does nothing": ('globals()["TAP_OVERRIDES_FILE"] = str(Path(a.tap_overrides).resolve())', "pass"),
 "wiring g: kit.json record dropped": ('meta["tap_overrides"] = dict(TAP_OVERRIDES_REC[0])', "pass"),
 "size limit dropped": ("or max(abs(dx), abs(dy)) > TAP_OVERRIDE_MAX_UM", ""),
 "duplicate tap allowed": ("if c[1] in out:", "if False:"),
}
def run():
    bad = 0
    ok = subprocess.run([sys.executable, "-I", TEST], capture_output=True, text=True)
    print("baseline:", ok.stdout.strip(), "rc", ok.returncode); bad += ok.returncode != 0
    for name, (a, b) in MUT.items():
        assert SRC.count(a) == 1, f"mutation anchor not unique: {name}"
        p = Path(tempfile.mkdtemp()) / "mut.py"; p.write_text(SRC.replace(a, b))
        r = subprocess.run([sys.executable, "-I", TEST], capture_output=True, text=True, env={"OT_TAP_OVERRIDES_SRC": str(p)})
        red = r.returncode != 0
        print(("RED   " if red else "GREEN (NOT CAUGHT) "), name, "|", (r.stdout.strip() or r.stderr.strip().splitlines()[-1])[:100]); bad += not red
    return bad


def test_every_mutant_is_red():
    assert run() == 0


if __name__ == "__main__":
    sys.exit(1 if run() else 0)
