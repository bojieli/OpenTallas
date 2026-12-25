"""Exercise the two Bash parsing passes in the generated run_kit.sh lint gates."""
import subprocess

import pytest

import gen_phys


@pytest.mark.parametrize("rtl,sel,expected,reason", [
    (0, 0, 0, None),
    (1, 0, 8, "rtl_lint (FAIL or NOT RUN)"),
    (75, 0, 8, "rtl_lint KILLED"),
    (0, 1, 3, "selrange (FAIL or NOT RUN)"),
    (0, 75, 3, "selrange KILLED"),
])
def test_runner_lint_handoff(tmp_path, rtl, sel, expected, reason):
    # Run the generated gates, including the background launch and wait.
    # Leave unrelated synthesis steps out and use stand-ins for Yosys.
    lines = gen_phys.RUN_KIT.splitlines(keepends=True)
    gates = [line for line in lines if any(token in line for token in
             ("lintjoin() {", "RLP=; rm -f", '\\"\\$OT_LINT_JOIN\\" = grt', "elif [ \\$rc = 0 ]; then python3 -I /work/rtl_lint.py ",
              "python3 -I /work/selrange_gate.py ", "wait \\$SRP;"))]
    assert len(gates) == 6                                  # LINT-JOIN 12-24: the join definition and the unjoined default branch ride along
    (tmp_path / "rtl_lint.py").write_text(f"print('RTL ran')\nraise SystemExit({rtl})\n")
    (tmp_path / "selrange_gate.py").write_text(f"raise SystemExit({sel})\n")
    # The outer double quotes are significant. Three trailing backslashes
    # escape a space on the following line, introducing a spurious command.
    body = "".join(gates).replace("/work", ".")
    command = 'bash -c "rc=0; ' + body + r'exit \$rc"'
    result = subprocess.run(["bash", "-c", command], cwd=tmp_path,
                            capture_output=True, text=True)
    assert result.returncode == expected
    assert "RTL ran" in result.stdout
    marker = tmp_path / "FAIL_PREFLOOR"
    if reason:
        assert reason in marker.read_text()
    else:
        assert not marker.exists()
    status = tmp_path / "selrange.rc"
    if rtl:
        assert not status.exists()
    else:
        assert status.read_text().strip() == str(sel)
    assert result.stderr == ""
