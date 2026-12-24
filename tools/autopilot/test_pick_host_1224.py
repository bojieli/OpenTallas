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
