import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pick_host as P


def H(host, free=100, disk=100, missing=(), **k):
    return dict(host=host, free_gb=free, admit_gb=free, waiting_gb=0, disk_gb=disk, missing=list(missing), **k)


def test_rank_rules():
    infos = [H("a", free=60), H("b", free=59.9), H("c", free=500, missing=["/x"]), H("d", free=200, disk=4), H("e", free=300), H("f", error="TimeoutExpired"), dict(host="g", free_gb=None, disk_gb=None, missing=[])]
    ok, bad = P.rank(infos, 60, 5)
    assert [i["host"] for i in ok] == ["e", "a"]          # exactly 60 fits; 59.9 does not; best (most spare) first
    w = dict(bad)
    assert w["b"].startswith("MEMORY") and w["c"].startswith("NEEDS-COPY") and w["d"].startswith("DISK") and w["f"].startswith("UNREACHABLE") and w["g"].startswith("NO-DATA")
    assert P.rank([H("d", disk=5)], 1, 5)[0] and not P.rank([H("d", disk=4.9)], 1, 5)[0]   # disk boundary is >=


def test_main_uses_probe_and_exit_code(monkeypatch, capsys):
    data = {"x": H("x", free=10), "y": H("y", free=200)}
    monkeypatch.setattr(P, "probe", lambda host, scratch, inputs, timeout=45: data[host])
    assert P.main(["--mem", "50", "--hosts", "x,y", "--first"]) == 0 and capsys.readouterr().out.strip() == "y"
    assert P.main(["--mem", "500", "--hosts", "x,y", "--first"]) == 1 and capsys.readouterr().out == ""


def test_probe_parses_reconcile_and_missing(monkeypatch):
    out = json.dumps(dict(free_gb=70, admit_gb=80, waiting_gb=10, disk_gb=150)) + "\n---\nMISSING /a b\n"
    class R: stdout = out
    seen = {}
    def run(cmd, **k): seen["cmd"] = cmd; return R()
    monkeypatch.setattr(P.subprocess, "run", run)
    i = P.probe("h1", "/s", ["/a b", "/c"])
    assert i["free_gb"] == 70 and i["disk_gb"] == 150 and i["missing"] == ["/a b"]
    assert "ot-heavy-reconcile --free '/s'" in seen["cmd"][-1] and "test -e '/a b'" in seen["cmd"][-1]


def test_disk_minus_one_is_no_data_even_with_disk_zero():
    ok, bad = P.rank([H("m", disk=-1)], 1, 0)
    assert not ok and bad[0][1].startswith("NO-DATA")


def test_first_prints_only_best_and_tiebreak(monkeypatch, capsys):
    data = {"a": H("a", free=100, disk=50), "b": H("b", free=100, disk=90), "c": H("c", free=100, disk=90)}
    monkeypatch.setattr(P, "probe", lambda host, scratch, inputs, timeout=45: data[host])
    assert P.main(["--mem", "10", "--hosts", "a,b,c", "--first"]) == 0
    assert capsys.readouterr().out.strip().splitlines() == ["b"]       # equal memory: more disk, then host name


def test_mem_must_be_positive():
    import pytest
    with pytest.raises(SystemExit):
        P.main(["--mem", "0", "--hosts", "a"])


def test_ssh_is_batchmode_with_timeout(monkeypatch):
    seen = {}
    class R: stdout = json.dumps(dict(free_gb=1, admit_gb=1, waiting_gb=0, disk_gb=1)) + "\n---\n"
    def run(cmd, **k): seen.update(cmd=cmd, k=k); return R()
    monkeypatch.setattr(P.subprocess, "run", run)
    P.probe("h", "/s", [], timeout=33)
    assert "BatchMode=yes" in seen["cmd"] and seen["k"]["timeout"] == 33


SL = "request\thost\tGB_memory\tGB_writes_est\tassigned_epoch\tstatus\n"


def test_slot_load_rules():
    now = 10000
    txt = SL + "\n".join([
        "a 1\tepyc9\t40\t2\t9900\tassigned",
        "b 2\tepyc9 (stays)\t10\t1\t9990\tassigned",
        "c 3\tepyc9\t99\t9\t9900\theld",                 # not assigned
        "d 4\tintel2\t50\t5\t%d\tassigned" % (now - 31 * 60),   # older than ttl 30
        "e 5\tintel2\t20\t3\t%d\tassigned" % (now - 29 * 60),   # younger
        "f 6\t\t5\t1\t9990\tassigned",                 # no host
        "g 7\tepyc14\tx\t1\t9990\tassigned", ""])        # bad number
    load = P.slot_load(txt, now, 30)
    assert load == {"epyc9": [50.0, 3.0], "intel2": [20.0, 3.0]}
    assert P.slot_load(txt, now, 30, "a 1") == {"epyc9": [10.0, 1.0], "intel2": [20.0, 3.0]}   # own slot skipped


def test_apply_slots_changes_the_choice():
    infos = [H("a", free=100, disk=50), H("b", free=90, disk=50), dict(host="c", error="x"), H("d", free=80, disk=-1)]
    assert P.rank(infos, 60, 5)[0][0]["host"] == "a"
    out = P.apply_slots(infos, {"a": [50.0, 10.0], "c": [5, 5], "d": [5, 5]})
    assert [i["host"] for i in P.rank(out, 60, 5)[0]] == ["b"]            # a: 50 free left < 60
    assert out[0]["disk_gb"] == 40 and infos[0]["free_gb"] == 100          # input not mutated
    assert out[3]["disk_gb"] == -1 and out[3]["free_gb"] == 75              # disk -1 stays no-data


def test_main_with_slots_file(monkeypatch, capsys, tmp_path):
    import time as _t
    f = tmp_path / "s.tsv"
    f.write_text(SL + "mine 1\ta\t100\t0\t%d\tassigned\nother\ta\t100\t0\t%d\tassigned\n" % (_t.time(), _t.time()))
    data = {"a": H("a", free=150), "b": H("b", free=120)}
    monkeypatch.setattr(P, "probe", lambda host, scratch, inputs, timeout=45: data[host])
    assert P.main(["--mem", "100", "--hosts", "a,b", "--first", "--slots", str(f)]) == 0 and capsys.readouterr().out.strip() == "b"
    assert P.main(["--mem", "100", "--hosts", "a,b", "--first", "--slots", str(f), "--self", "mine 1"]) == 0 and capsys.readouterr().out.strip() == "b"
    assert P.main(["--mem", "100", "--hosts", "a,b", "--first"]) == 0 and capsys.readouterr().out.strip() == "a"


def test_slot_load_tolerances_and_ignored():
    now = 1_800_000_000
    ign = []
    txt = SL + "\n".join([
        "up 1\ta\t60G\t2 GB\t%d\tAssigned" % (now - 60),      # G / GB suffix, capital status
        "skew 2\ta\t10\t1\t%d\tassigned" % (now + 120),       # +120 s skew tolerated (boundary)
        "fut 3\ta\t7\t1\t%d\tassigned" % (now + 121),         # more than 120 s ahead: ignored, reported
        "ms 4\tb\t5\t1\t%d\tassigned" % ((now - 60) * 1000),  # epoch in ms
        "bad 5\tb\tx\t1\t%d\tassigned" % now,                 # unreadable number: ignored, reported
        "nohost 6\t\t5\t1\t%d\tassigned" % now,               # no host: reported
        "run 7\ta\t99\t9\t%d\trunning" % now, ""])            # running is not subtracted
    load = P.slot_load(txt, now, 30, None, ign)
    assert load == {"a": [70.0, 3.0], "b": [5.0, 1.0]}
    assert sorted(r for r, _ in ign) == ["bad 5", "fut 3", "nohost 6"]


def test_slot_ttl_boundary_exact():
    now = 1_800_000_000
    on = SL + "x\ta\t10\t0\t%d\tassigned\n" % (now - 30 * 60)           # exactly ttl old: expired
    in_ = SL + "x\ta\t10\t0\t%d\tassigned\n" % (now - 30 * 60 + 1)      # 1 s younger: counts
    assert P.slot_load(on, now, 30) == {} and P.slot_load(in_, now, 30) == {"a": [10.0, 0.0]}


def test_renamed_header_is_an_error():
    import pytest
    with pytest.raises(P.SlotsError):
        P.slot_load("req\thost\tmem\n", 1, 30)


def test_read_slots_host_path_uses_ssh_and_errors(monkeypatch):
    import pytest
    seen = {}
    class R:
        def __init__(s, rc, out): s.returncode, s.stdout, s.stderr = rc, out, "boom"
    def run(cmd, **k): seen.update(cmd=cmd, k=k); return R(0, "TEXT")
    monkeypatch.setattr(P.subprocess, "run", run)
    assert P.read_slots("hub:/x y/SLOTS.tsv", timeout=7) == "TEXT"
    assert seen["cmd"][:3] == ["ssh", "-o", "BatchMode=yes"] and seen["cmd"][-2] == "hub" and seen["cmd"][-1] == "cat '/x y/SLOTS.tsv'" and seen["k"]["timeout"] == 7
    monkeypatch.setattr(P.subprocess, "run", lambda cmd, **k: R(255, ""))
    with pytest.raises(P.SlotsError):
        P.read_slots("hub:/x")
    with pytest.raises(P.SlotsError):
        P.read_slots("/nonexistent/SLOTS.tsv")


def test_main_exit_2_when_slots_unreadable_and_reports_ignored(monkeypatch, capsys, tmp_path):
    import time as _t
    data = {"a": H("a", free=150)}
    monkeypatch.setattr(P, "probe", lambda host, scratch, inputs, timeout=45: data[host])
    assert P.main(["--mem", "10", "--hosts", "a", "--first", "--slots", str(tmp_path / "nope")]) == 2
    c = capsys.readouterr(); assert c.out == "" and "SLOTS UNREADABLE" in c.err
    f = tmp_path / "s.tsv"; f.write_text(SL + "bad\ta\tx\t1\t%d\tassigned\n" % _t.time())
    assert P.main(["--mem", "10", "--hosts", "a", "--first", "--slots", str(f)]) == 0
    c = capsys.readouterr(); assert c.out.strip() == "a" and "1 assigned slot row(s) ignored" in c.err


def test_ttl_and_self_flags_reach_slot_load(monkeypatch, capsys, tmp_path):
    import time as _t
    f = tmp_path / "s.tsv"
    f.write_text(SL + "mine\ta\t100\t0\t%d\tassigned\n" % (_t.time() - 10 * 60))
    data = {"a": H("a", free=150), "b": H("b", free=120)}
    monkeypatch.setattr(P, "probe", lambda host, scratch, inputs, timeout=45: data[host])
    base = ["--mem", "100", "--hosts", "a,b", "--first", "--slots", str(f)]
    assert P.main(base) == 0 and capsys.readouterr().out.strip() == "b"                          # slot counts (10 min < 30)
    assert P.main(base + ["--slot-ttl-min", "5"]) == 0 and capsys.readouterr().out.strip() == "a"  # ttl flag shortens it
    assert P.main(base + ["--self", "mine"]) == 0 and capsys.readouterr().out.strip() == "a"       # --self skips it


def test_slots_not_applied_to_error_hosts():
    out = P.apply_slots([dict(host="c", error="x", free_gb=50, disk_gb=50), H("d", free=50, disk=-1)], {"c": [5, 5], "d": [5, 5]})
    assert "slots_gb" not in out[0] and out[0]["free_gb"] == 50 and "slots_gb" in out[1]
