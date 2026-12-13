import importlib.util, os, sys, io, contextlib, tempfile
spec = importlib.util.spec_from_file_location("heir", os.path.join(os.path.dirname(os.path.abspath(__file__)), "hold_eco_internal_run.py"))
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
def test_heartbeat_and_rc():
    m.HEARTBEAT_S = 1
    d = tempfile.mkdtemp(); log = os.path.join(d, "route.log")
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = m.run(["bash", "-c", "echo start; sleep 3; echo Completing 10 percent; exit 3"], log=log)
    assert rc == 3
    assert "HEARTBEAT" in buf.getvalue() and "route.log" in buf.getvalue()
    assert "Completing" in open(log).read()
def test_plain_rc():
    assert m.run(["true"]) == 0
