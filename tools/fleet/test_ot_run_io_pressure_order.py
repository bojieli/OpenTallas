"""IO-ORDER 12-23 (COORD): a host whose /proc/pressure/io full avg60 is above IO_PSI_LAST (10 %) is ordered LAST among the hosts that admit
the job.  Ordering only: never a refusal, no manual file, a pinned request is untouched, an unknown value behaves as before."""
import importlib.machinery, importlib.util
from pathlib import Path

P = str(Path(__file__).with_name("ot-run"))
_l = importlib.machinery.SourceFileLoader("ot_run_io_order", P)
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_io_order", _l))
_l.exec_module(R)


def row(free, io=None, ncpu=96, load=10.0):
    r = {"free_gb": free, "admit_gb": free, "avail_gb": free, "ncpu": ncpu, "load1": load, "load": load}
    if io is not None:
        r["io_full60"] = io
    return r


def setup(monkeypatch, limit=10.0):
    monkeypatch.setattr(R, "physically_capable", lambda r, m: True)
    monkeypatch.setattr(R, "IO_PSI_LAST", limit)
    R.PREFER_DIE[0] = False


def res(hot_io=40.0, hot_free=900, cool_free=300):
    # the hot host is the better one on every existing rule (more free memory, same load)
    return {"epyc13": row(hot_free, hot_io), "epyc2": row(cool_free, 0.0)}


def test_hot_host_loses_to_cool_host_that_admits(monkeypatch):
    setup(monkeypatch)
    assert R.choose(res(), 48, 16)[0] == "epyc2"


def test_hot_host_wins_when_it_is_the_only_one_that_admits(monkeypatch):
    setup(monkeypatch)
    # epyc2 has 20 GB: does not admit 48 GB -> the hot host takes it now (no refusal, no queue)
    assert R.choose(res(cool_free=20), 48, 16) == ("epyc13", False)


def test_unknown_io_behaves_as_before(monkeypatch):
    setup(monkeypatch)
    base = R.choose(res(hot_io=None), 48, 16)
    assert base[0] == "epyc13"                       # old rule: most free memory
    assert R.choose({"epyc13": row(900), "epyc2": row(300)}, 48, 16) == base


def test_threshold_zero_or_negative_disables(monkeypatch):
    setup(monkeypatch, limit=0)
    assert R.choose(res(), 48, 16)[0] == "epyc13"
    setup(monkeypatch, limit=-1)
    assert R.choose(res(), 48, 16)[0] == "epyc13"
    r = res()
    r["epyc2"]["io_full60"] = 0.0                    # a cool host exists, the hot one still wins: the switch is off


def test_automatic_return_when_pressure_falls(monkeypatch):
    setup(monkeypatch)
    assert R.choose(res(hot_io=40.0), 48, 16)[0] == "epyc2"
    assert R.choose(res(hot_io=3.0), 48, 16)[0] == "epyc13"      # same inputs, lower pressure: the old winner is back
    assert R.choose(res(hot_io=10.0), 48, 16)[0] == "epyc13"     # exactly at the threshold is not hot


def test_every_host_hot_keeps_old_choice(monkeypatch):
    setup(monkeypatch)
    r = {"epyc13": row(900, 40.0), "epyc2": row(300, 25.0)}
    assert R.choose(r, 48, 16)[0] == "epyc13"


def test_queue_path_is_not_refused_and_keeps_most_free_memory(monkeypatch):
    setup(monkeypatch)
    r = {"epyc13": row(100, 40.0), "epyc2": row(90, 1.0)}
    assert R.choose(r, 300, 16) == ("epyc13", True)              # nobody admits: the most free memory still decides
    r = {"epyc13": row(100, 40.0), "epyc2": row(100, 1.0)}
    assert R.choose(r, 300, 16) == ("epyc2", True)               # equal memory: the cool host


def test_die_prefer_orders_hot_listed_host_last(monkeypatch):
    setup(monkeypatch)
    r = {"epyc13": row(500, 40.0), "epyc10": row(400, 1.0)}
    R.PREFER_DIE[0] = True
    try:
        assert R.choose(dict(r), 64)[0] == "epyc10"
        assert R.choose({"epyc13": row(500, 40.0)}, 64)[0] == "epyc13"      # only host: still used
        r["epyc13"]["io_full60"] = 2.0
        assert R.choose(dict(r), 64)[0] == "epyc13"
    finally:
        R.PREFER_DIE[0] = False


def test_plan_and_direct_paths_order_only(monkeypatch):
    setup(monkeypatch)
    r = {"epyc13": row(900, 40.0), "epyc2": row(300, 1.0)}
    monkeypatch.setattr(R, "plan_job", lambda: True)
    assert R.choose(dict(r), 48, 16)[0] == "epyc2"
    assert R.choose({"epyc13": row(900, 40.0), "epyc2": row(10, 1.0)}, 48, 16)[0] == "epyc13"
    monkeypatch.setattr(R, "plan_job", lambda: False)
    monkeypatch.setattr(R, "direct_job", lambda: True)
    assert R.choose(dict(r), 48, 16)[0] == "epyc2"
    assert R.choose({"epyc13": row(900, 40.0), "epyc2": row(10, 1.0)}, 48, 16)[0] == "epyc13"


def test_pinned_request_goes_to_the_hot_host(monkeypatch):
    setup(monkeypatch)
    # --hosts epyc13 leaves one candidate: the candidate set is never emptied
    assert R.choose({"epyc13": row(900, 99.0)}, 48, 16) == ("epyc13", False)


def test_probe_parse_and_note():
    assert R.io_psi_of("OT_PSI 3.0\nOT_IOPSI 40.12\n{}") == 40.12
    assert R.io_psi_of("OT_PSI 3.0\nOT_IOPSI \n{}") is None      # host without /proc/pressure/io
    assert R.io_psi_of("OT_PSI 3.0\n{}") is None                 # old probe
    assert R.psi_of("OT_IOPSI 40.0\nOT_PSI 3.0") == 3.0          # cpu parse unaffected
    n = R.io_note({"epyc13": row(1, 40.0), "epyc2": row(1, 0.5), "old": row(1)})
    assert "epyc13 40.0 % (> 10: ordered last)" in n and "epyc2 0.5 %" in n and "old" not in n
    assert "OT_IOPSI" in R.IOPSI_SH and "/proc/pressure/io" in R.IOPSI_SH
