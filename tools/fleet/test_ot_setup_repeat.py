import os, subprocess, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_setup_repeat as SR

OTRUN = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-run")


def test_normalize_strips_run_unique():
    a = SR.normalize("SETUP: NOT-RUN SETUP missing input /srv/x/seqhost__t1_1129024004/rtl")
    b = SR.normalize("SETUP: NOT-RUN SETUP missing input /srv/x/seqhost__t1_1129020642/rtl")
    assert a == b


def test_repeat_after_two_deaths_and_reset(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_SETUP_REPEAT_STATE", str(tmp_path / "s.json"))
    f = tmp_path / "in.txt"
    cmd = ["bash", "x.sh", str(f)]
    k = SR.key_of("L", "/srv/opentallas-scratch2/claude/L", cmd)
    sig = SR.signature(cmd, None, "missing %s" % f)
    assert SR.check_repeat(k, "rtA", sig) is None
    assert SR.record_death(k, "SETUP missing input /a/b_1129024004", "rtA", sig) == 1
    assert SR.check_repeat(k, "rtA", sig) is None            # one death: a retry is fine
    assert SR.record_death(k, "SETUP missing input /a/b_1129020642", "rtA", sig) == 2
    r = SR.check_repeat(k, "rtA", sig)
    assert r and r[1] == 2
    assert "NOT-RUN-REPEAT SETUP key=%s" % k in SR.repeat_text(k, r[0], r[1]) and "--force-repeat" in SR.repeat_text(k, r[0], r[1])
    assert SR.check_repeat(k, "rtB", sig) is None            # rt changed: a fix may have landed
    f.write_text("x")                                        # the missing input now exists
    sig2 = SR.signature(cmd, None, "missing %s" % f)
    assert sig2 != sig and SR.check_repeat(k, "rtA", sig2) is None
    assert SR.check_repeat(k, "rtA", sig, now=time.time() + SR.WINDOW_S + 5) is None   # 2 h window


def test_different_command_other_key():
    assert SR.key_of("L", "/d", ["bash", "a.sh"]) != SR.key_of("L", "/d", ["bash", "b.sh"])


def test_unexpanded_var():
    assert SR.unexpanded_var("$PWD", ["bash", "x.sh"]).startswith("SETUP unexpanded shell variable in --dir $PWD")
    assert SR.unexpanded_var("${HOME}/w", ["bash", "x.sh"])
    assert SR.unexpanded_var("/srv/a", ["bash", "x.sh", "--out=$PWD/o"])
    assert SR.unexpanded_var("/srv/a", ["python3", "x.py", "$HOME/in.json"])
    assert SR.unexpanded_var("/srv/a", ["bash", "-c", "cd $PWD; ls $HOME/x"]) is None     # a shell line expands its own variables
    assert SR.unexpanded_var("/srv/a", ["bash", "x.sh", "price$5"]) is None
    assert SR.unexpanded_var("/srv/a", ["bash", "x.sh", "/srv/a/b"]) is None


def test_ot_run_refuses_literal_pwd():
    p = subprocess.run([sys.executable, OTRUN, "--mem", "1", "--dir", "$PWD", "--", "bash", "x.sh"], capture_output=True, text=True,
                       env=dict(os.environ, OT_STATUS="0"), timeout=120)
    assert p.returncode == 78
    assert "NOT-RUN SETUP unexpanded shell variable in --dir $PWD" in p.stderr


def test_ot_run_refuses_third_identical_launch(tmp_path):
    st = tmp_path / "s.json"
    env = dict(os.environ, OT_STATUS="0", OT_LANE="TESTLANE", OT_SETUP_REPEAT_STATE=str(st))
    cmd = ["bash", "x.sh"]
    d = str(tmp_path / "nodir")
    k = SR.key_of("TESTLANE", d, cmd)
    os.environ["OT_SETUP_REPEAT_STATE"] = str(st)
    try:
        sig = SR.signature(cmd, d, "")
        for _ in range(2):
            SR.record_death(k, "SETUP: missing input /srv/opentallas-scratch2/claude/T/x_1129000001", SR.rt_of(OTRUN), sig)
    finally:
        del os.environ["OT_SETUP_REPEAT_STATE"]
    p = subprocess.run([sys.executable, OTRUN, "--mem", "1", "--dir", d, "--", *cmd], capture_output=True, text=True, env=env, timeout=120)
    assert p.returncode == 78
    assert "NOT-RUN-REPEAT SETUP key=%s cause=" % k in p.stderr and "count=2" in p.stderr and "--force-repeat" in p.stderr


def test_retry_hold_third_launch(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_SETUP_REPEAT_STATE", str(tmp_path / "s.json"))
    c = "SETUP: NOT-RUN SETUP missing input /srv/x/k_1129000001/rtl"
    assert SR.retry_hold("kw:d|i", c, 1, "rt", "s") is None            # first death: retry allowed
    assert SR.retry_hold("kw:d|i", c, 1, "rt", "s") is None            # same death seen again next tick: not counted twice
    assert SR.retry_hold("kw:d|i", c, 2, "rt", "s")[1] == 2            # second identical death: the third launch is held
    assert SR.retry_hold("kw:d|i", c, 2, "rt2", "s") is None           # rt changed
