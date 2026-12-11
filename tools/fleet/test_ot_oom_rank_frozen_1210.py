"""MEMPOLICY_1210: ot-oom-rank gives frozen containers a protective oom_score_adj and restores it when they run again"""
import importlib.machinery, importlib.util, os, time


def load():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-oom-rank")
    ld = importlib.machinery.SourceFileLoader("ot_oom_rank", p)
    m = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_oom_rank", ld)); ld.exec_module(m); return m


def test_frozen_gets_minus_900_then_restored(monkeypatch, tmp_path):
    m = load()
    state = {"c1": ("Paused", ["11", "12"]), "c2": ("Up 3 hours", ["21"])}
    adj = {"11": 500, "12": 500, "21": -900}          # c2 was frozen earlier, runs again now
    calls = []

    class R:
        def __init__(s, out="", rc=0): s.stdout, s.returncode = out, rc

    def sh(*a, timeout=60):
        if a[:2] == ("docker", "ps"): return R("c1\tdpkit-c1\tPaused\nc2\tdpkit-c2\tUp 3 hours\n")
        if a[:2] == ("docker", "top"): return R("PID\n" + "\n".join(state[a[2]][1]))
        if a[:2] == ("docker", "inspect"): return R(time.strftime("%Y-%m-%dT%H:%M:%S", time.gmtime(time.time() - 60)))
        if a[0] == "sudo":
            cmd = a[-1]; val = int(cmd.split("echo ")[1].split(" ")[0]); pids = cmd.split("for p in ")[1].split(";")[0].split()
            for p in pids: adj[p] = val
            calls.append((pids, val)); return R()
        return R()                                        # docker exec
    monkeypatch.setattr(m, "sh", sh)
    monkeypatch.setattr(m, "adj_of", lambda pid: adj.get(pid))
    monkeypatch.setattr(m, "json", type("J", (), {"load": staticmethod(lambda f: [])}))
    m.main([])
    assert adj["11"] == -900 and adj["12"] == -900          # frozen: ineligible for earlyoom
    assert adj["21"] == 500                                   # thawed young job: normal value back
    assert (["11", "12"], -900) in calls and (["21"], 500) in calls
