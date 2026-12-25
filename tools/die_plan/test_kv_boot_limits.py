import os, subprocess, sys, tempfile
H = os.path.dirname(os.path.abspath(__file__))


def test_missing_inputs_is_a_loud_tool_error():
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([sys.executable, "-I", H + "/kv_boot_limits.py", d, "--compiler", d], capture_output=True, text=True)
        assert r.returncode == 2 and "BOOTLIMITS ERROR missing" in r.stdout
