"""TOOL-SCHED: event-driven dispatch daemon (ot_sched.py).  Pure parts, the daemon loop with a fake evaluator, the shadow sandbox in a fork, and the
full evaluate() path against a fake wave module (plan_dies / launch_safe / gates), so the shadow is proven to decide with the wave's own functions."""
import json
import subprocess
import os
import sys
import textwrap
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_sched as S


# ------------------------------------------------------------------ events
def _cfg(**dies):
    return json.dumps({"max_inflight": 40, "dies": dies})


def test_config_events_classify_per_die_and_kind():
    a = _cfg(qwen_compute={"plan": "p1", "hold_items": {}, "parked": False, "hosts": ["epyc7"]},
             s81={"plan": "s1", "parked": "COORD since 11-26", "hold_items": {}})
    b = _cfg(qwen_compute={"plan": "p1", "hold_items": {"slw_*": "x"}, "parked": False, "hosts": ["epyc7"]},
             s81={"plan": "s1", "parked": False, "hold_items": {}})
    ev = S.config_events(a, b)
    assert ("hold", "qwen_compute", "hold keys changed") in ev
    assert ("park", "s81", "park keys changed") in ev
    assert all(d != "*" for _, d, _ in ev)                          # top level unchanged: no all-dies event
    c = json.loads(b)
    c["max_inflight"] = 50
    assert ("config", "*", "top-level keys changed") in S.config_events(b, json.dumps(c))
    d = json.loads(b)
    d["dies"]["qwen_compute"]["plan"] = "p2"
    assert [k for k, die, _ in S.config_events(b, json.dumps(d))] == ["plan"]
    e = json.loads(b)
    e["dies"]["qwen_compute"]["hosts"] = ["epyc8"]
    assert S.config_events(b, json.dumps(e)) == [("config", "qwen_compute", "config keys changed")]
    assert S.config_events(b, b) == []


def test_receipt_dies_from_added_lines():
    assert S.receipt_dies("2026-11-29\tqwen_kvsys\tkv3_hub_Wi\tGOOD\n") == {"qwen_kvsys"}
    assert S.receipt_dies("x\ts81_head\tw13\n") == {"s81_head"}       # s81_head is not read as s81
    assert S.receipt_dies("slw_hc0 GOOD\n") == {"*"}
    assert S.receipt_dies("") == {"*"}


def test_state_events_per_die():
    old = {"k1": ("s81", "t1", "RUNNING", "place", "u1"), "k2": ("qwen_compute", "a", "FAIL", "", "u2")}
    new = {"k1": ("s81", "t1", "PASS", "geom", "u1"), "k2": ("qwen_compute", "a", "FAIL", "", "u2"), "k3": ("hbm", "z", "LAUNCHING", "", "u3")}
    ev = S.state_events(old, new)
    assert [e["die"] for e in ev] == ["hbm", "s81"]
    assert "t1:RUNNING->PASS" in ev[1]["detail"]["rows"]


def test_parse_status_and_host_events():
    raw = ("ot-run status: epyc7 admits 628 GB (avail 824) load 43/96 run 24 threads 390/96 root 36% | "
           "localhost admits 765 GB (avail 893) load 26/112 run 9 threads 138/112 | epyc9 admits 595 GB load 50/96 waiters 3:25 GB oldest 0.0 h run 30 threads 283/96")
    st = S.parse_status(raw)
    assert st["epyc7"] == {"admit": 628, "load": 43.0, "cores": 96, "run": 24, "threads": 390}
    assert st["epyc9"]["run"] == 30 and st["localhost"]["cores"] == 112
    new = json.loads(json.dumps(st))
    new["epyc7"]["admit"] += S.HOST_FREE_GB
    new["epyc9"]["run"] -= 1
    ev = S.host_events(st, new)
    assert sorted(e["detail"]["host"] for e in ev) == ["epyc7", "epyc9"]
    new2 = json.loads(json.dumps(st))
    new2["epyc7"]["admit"] += S.HOST_FREE_GB - 1                     # below the threshold: no event
    assert S.host_events(st, new2) == []
    a = {"h": {"admit": 1, "run": 1, "used_cores": 50.0}}
    assert S.host_events(a, {"h": {"admit": 1, "run": 1, "used_cores": 50.0 - S.HOST_FREE_CORES}})


def test_fit_hosts_priority_order_and_accounting():
    status = {"a": {"admit": 100, "cores": 32, "load": 0}, "b": {"admit": 60, "cores": 96, "load": 90, "used_cores": 10}}
    rows = [{"item": "r1", "mem_gb": 64, "threads": 8}, {"item": "r2", "mem_gb": 64, "threads": 8}, {"item": "r3", "mem_gb": 30, "threads": 8, "hosts": ["b"]}]
    got = S.fit_hosts(rows, status)
    assert [(r["item"], h) for r, h in got] == [("r1", "a"), ("r2", None), ("r3", None)]   # b: cores 96 - max(load 90, used 10) = 6 < 8
    status["b"]["load"] = 0
    got = S.fit_hosts(rows, status)
    assert [(r["item"], h) for r, h in got] == [("r1", "a"), ("r2", None), ("r3", "b")]


def test_notify_spool_roundtrip_and_never_raises(tmp_path):
    p = S.notify("hold", die="s81", item="t12", src="kit_wave_edit", sched_dir=tmp_path, why="lifted")
    assert p and p.exists()
    S.notify("weird-kind", sched_dir=tmp_path)
    evs = S.drain_spool(tmp_path)
    assert [e["kind"] for e in evs] == ["hold", "notify"]
    assert evs[0]["detail"]["why"] == "lifted" and evs[1]["detail"]["kind"] == "weird-kind"
    assert S.drain_spool(tmp_path) == []                              # consumed
    ro = tmp_path / "ro"
    ro.mkdir()
    (ro / "spool").write_text("not a dir")
    assert S.notify("hold", sched_dir=ro) is None                    # broken spool: None, no exception


def test_main_notify_exit_zero_even_when_spool_broken(tmp_path, monkeypatch):
    (tmp_path / "spool").write_text("x")
    monkeypatch.setattr(S, "SCHED_DIR", tmp_path)
    assert S.main(["notify", "stage", "--die", "s81", "k=v"]) == 0


@pytest.mark.parametrize("argv,mut", [
    (["systemd-run", "--user", "x"], True),
    (["bash", "-c", "bash ~/coord/bin/coord-commit.sh m f"], True),
    (["git", "-C", "/c", "show", "HEAD:x"], False),
    (["git", "-C", "/c", "commit", "-m", "x"], True),
    (["git", "-C", "/c", "rev-parse", "HEAD"], False),
    (["/home/u/.local/lib/kw44/ot-run", "--status"], False),
    (["/home/u/.local/lib/kw44/ot-run", "--host", "epyc7", "--", "run_kit.sh"], True),
    (["ssh", "-n", "epyc7", "python3 -I -c 'print(1 > 0)'"], False),
    (["ssh", "-n", "epyc7", "nohup run.sh &"], True),
    (["ssh", "epyc7", "rm -rf /x"], True),
])
def test_argv_mutates(argv, mut):
    assert S.argv_mutates(argv) is mut


def _in_fork(fn):
    r, w = os.pipe()
    pid = os.fork()
    if pid == 0:
        os.close(r)
        try:
            out = fn()
        except BaseException as e:               # noqa: BLE001
            out = {"exc": f"{type(e).__name__}: {e}"}
        os.write(w, json.dumps(out).encode())
        os._exit(0)
    os.close(w)
    data = b""
    while True:
        c = os.read(r, 65536)
        if not c:
            break
        data += c
    os.waitpid(pid, 0)
    return json.loads(data.decode())


def test_sandbox_refuses_writes_outside_and_mutating_exec(tmp_path):
    ok_dir, bad = tmp_path / "sched", tmp_path / "coord"
    ok_dir.mkdir()
    bad.mkdir()

    def child():
        rec = []
        S.install_sandbox([ok_dir], rec)
        res = {}
        (ok_dir / "fine.txt").write_text("x")
        res["inside"] = (ok_dir / "fine.txt").read_text()
        res["read_outside"] = (bad / "r.txt").exists()
        for name, f in (("write", lambda: (bad / "w.txt").write_text("x")),
                        ("append", lambda: open(bad / "a.txt", "a")),
                        ("osopen", lambda: os.open(str(bad / "o.txt"), os.O_WRONLY | os.O_CREAT)),
                        ("replace", lambda: os.replace(ok_dir / "fine.txt", bad / "moved.txt")),
                        ("exec", lambda: __import__("subprocess").run(["systemd-run", "--user", "true"]))):
            try:
                f()
                res[name] = "allowed"
            except S.ShadowViolation:
                res[name] = "refused"
        p = __import__("subprocess").run(["git", "--version"], capture_output=True, text=True)
        res["git_read"] = p.returncode
        res["rec"] = len(rec)
        return res
    got = _in_fork(child)
    assert got["inside"] == "x" and got["read_outside"] is False
    assert {k: got[k] for k in ("write", "append", "osopen", "replace", "exec")} == dict.fromkeys(("write", "append", "osopen", "replace", "exec"), "refused")
    assert got["git_read"] == 0 and got["rec"] == 5
    assert not any(bad.iterdir())                                     # nothing reached the protected dir


# ------------------------------------------------------------------ the full evaluate() path on a fake wave
FAKE_AP = '''
import os
from pathlib import Path
AP_DIR = Path(os.environ.get("AP_DIR", "/nonexistent"))
COORD = Path("/nonexistent")
HUB_NAME = "intel2"
DRY = False
KW_DETACH_PROBES = True
NEAR_COUNT_FILE = "lanes/NEAR-COUNT.tsv"
def log(m):
    if not DRY and os.environ.get("FAKE_AP_REAL_LOG"):
        open(os.environ["FAKE_AP_REAL_LOG"], "a").write(m + "\\n")
        return
    raise SystemExit("real AP.log must be replaced by the shadow")
def coord_append(rel, line):
    raise SystemExit("real coord_append must be replaced")
def read_coord(rel):
    return ""
def parse_near_count(t):
    return set()
'''

FAKE_K = '''
import json, os, time
from pathlib import Path
AP_DIR = Path("/nonexistent")
LAUNCH_GATES = ("scheduler_current", "hold_gate", "lbl_launch_refused")
CALLS = []
def load_config(text): return json.loads(text)
def read_config_text(AP): return (Path(AP.AP_DIR) / "cfg.json").read_text()
def merge_auto_views(cfg, ap_dir, log=None): cfg["_views"] = 1
def parse_owners(text): return [dict(zip(("die", "item"), ln.split("\\t"))) for ln in text.splitlines() if ln]
def parse_otrun_status(text): return {"epyc7": {"admit": 500, "load": 1.0, "cores": 96, "run": 0}} if text else {}
def load_state(ap_dir): return json.loads((Path(ap_dir) / "kit_wave_state.json").read_text())
def pass_inputs(AP, cfg, st, ap_dir): cfg["_pass_inputs"] = True
def prune_stale_retries(cfg, st, notices=None, log=None): pass
def load_counter_signed(cfg): pass
def rotate_dies(rows, die_of, pass_n): return rows
def infra_relaunch_due(cfg, rec, st=None): return rec.get("status") == "RETRY-INFRA"
def counted_now(cfg, st, die, item, block=None): return False
def stop_reason(cfg, die, ap_dir=None): return ""
def superseded_unstarted(cfg, st, rec): return ""
def load_hold(cfg, die, *names): return "LOAD-HOLD" if names[0] == "held_by_load" else ""
def core_module(item): return item
def retry_probe_defer(cfg, st, die, r): return ""
def opt(cfg, die, key): return {"place_mem_gb": 48, "hosts": ["epyc7", "intel2"]}[key]
def launch_safe_cache_clear(): pass
def _launch_safe_save(AP, now): (Path(AP.AP_DIR) / "kit_wave_launch_safe_cache.json").write_text("{}")
def _launch_safe_path(AP): return Path(AP.AP_DIR) / "kit_wave_launch_safe_cache.json"
def scheduler_current(AP): return True
def hold_gate(cfg, die, item): return "HELD by hold_items" if item.startswith("held") else ""
def lbl_launch_refused(AP, cfg, item): return item == "lbl_bad"
def plan_dies(AP, cfg, st, owners, status, hub, probe=True, log=print):
    assert cfg.get("_pass_inputs") and cfg.get("_views") and cfg.get("_otrun_status") and AP.DRY is True
    res, todo = [], []
    for die in sorted(cfg["dies"]):
        items = [o["item"] for o in owners if o["die"] == die]
        res.append((die, True, "on", [{"item": i} for i in items], {"SKIP-X": ["skipped1"]}))
        todo += [(die, {"item": i, "kind": "type", "replicas": 1}) for i in items]
    return res, todo
def item_key(die, ev, item, block=None): return f"{die}|{ev}|{item}"
def launch_safe(AP, cfg, st, die, r, hub, delay_s=0.0):
    item = r["item"]
    if not scheduler_current(AP): return None
    if any(v.get("item", "").split("_")[0] == item.split("_")[0] and v.get("status") == "LAUNCHING" for v in st["items"].values()): return None
    if item == "swallows":
        try:
            (Path(AP.AP_DIR) / "gate_cache.json").write_text("{}")      # a gate whose own except turns the refused write into a verdict
        except Exception:
            pass
    if hold_gate(cfg, die, item): return None
    if lbl_launch_refused(AP, cfg, item): return None
    _launch_safe_save(AP, 0)
    if item == "writes":
        (Path(AP.AP_DIR) / "kit_wave_state.json").write_text("{}")       # a gate that forgets DRY: the sandbox refuses it
    if item == "spawns":
        import subprocess; subprocess.run(["systemd-run", "--user", "true"])
    if AP.DRY:
        AP.log(f"KIT-WAVE would launch {die}/{item} unit kw-x: gen epyc7:/w plan p")
        return None
    if die not in DRIVER_DIES:
        raise SystemExit("not dry")
    (Path(AP.AP_DIR) / f"launched_{item}").write_text("1")              # a real launch writes (the sandbox is lifted for it)
    st.setdefault("struct_stops", {})[item] = {"forced_n": 1}
    st["items"][f"{die}|{item}"] = {"die": die, "item": item, "status": "RUNNING", "unit": f"u-{item}", "attempt": 1}
    AP.log(f"KIT-WAVE LAUNCH {die}/{item} unit u-{item}")
    return {"unit": f"u-{item}", "attempt": 1}
DRIVER_DIES = set()
def book_ops(before, after, skip=()):
    return [["set", b, k, v] for b in after if isinstance(after[b], dict) for k, v in after[b].items() if (before.get(b) or {}).get(k) != v]
def journal_ops(ap_dir, ops, src=""):
    with open(Path(ap_dir) / "journal_ops.jsonl", "a") as f:
        f.write(json.dumps(ops) + "\\n")
    return "id1"
def drive_launch(AP, cfg, st, die, r, hub, delay_s=0.0, infra=False, item_edits=None):
    before = {k: json.loads(json.dumps(v)) for k, v in st.items() if k != "items"}
    rec = launch_safe(AP, cfg, st, die, r, hub)
    ops = book_ops(before, {k: v for k, v in st.items() if k != "items"})
    if ops:
        journal_ops(AP.AP_DIR, ops)
    if infra:
        AP.log(f"FAKE-DRIVE infra {die}/{r['item']} edits {sorted(item_edits or {})}")
    return rec, ops
'''


@pytest.fixture
def fake_wave(tmp_path):
    rt = tmp_path / "rt" / "tools" / "autopilot"
    rt.mkdir(parents=True)
    (rt / "autopilot.py").write_text(FAKE_AP)
    (rt / "kit_wave.py").write_text(FAKE_K)
    (rt / "source_follow.py").write_text("def apply_ready(cfg, st):\n    cfg['_sf'] = 1\n")
    ap = tmp_path / "ap"
    ap.mkdir()
    (ap / "cfg.json").write_text(json.dumps({"dies": {"s81": {"event": "e1"}, "qwen_compute": {"event": "e2"}}}))
    st = {"items": {"k1": {"die": "s81", "item": "infra_row", "status": "RETRY-INFRA"}}}
    (ap / "kit_wave_state.json").write_text(json.dumps(st))
    (ap / "OWNERS.tsv").write_text("\n".join(f"{d}\t{i}" for d, i in (("s81", "good1"), ("s81", "held_x"), ("s81", "lbl_bad"), ("s81", "held_by_load"),
                                                                       ("qwen_compute", "good2"), ("qwen_compute", "writes"), ("qwen_compute", "spawns"))))
    sched = tmp_path / "sched"
    sched.mkdir()
    return {"rt": rt, "ap": ap, "sched": sched}


def test_evaluate_forked_uses_wave_functions_read_only(fake_wave):
    before = {p.name: p.read_bytes() for p in fake_wave["ap"].iterdir()}
    res = S.evaluate_forked(None, "status text", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]), coord=str(fake_wave["ap"]))
    assert not res.get("error"), res
    would = sorted(f"{w['die']}/{w['item']}" for w in res["would"])
    assert would == ["qwen_compute/good2", "s81/good1", "s81/infra_row"]
    ref = res["refused"]
    assert ref["s81/held_x"].startswith("launch_safe:") and "if hold_gate(cfg, die, item): return None" in ref["s81/held_x"]
    assert "if lbl_launch_refused(AP, cfg, item): return None" in ref["s81/lbl_bad"]
    assert ref["s81/held_by_load"] == "load_hold"
    assert ref["qwen_compute/writes"].startswith("TAINTED shadow-violation") and ref["qwen_compute/spawns"].startswith("TAINTED shadow-violation")
    assert set(res["tainted"]) == {"qwen_compute/writes", "qwen_compute/spawns"}
    assert any("kit_wave_launch_safe_cache.json" in v for v in res["violations"]) is False   # the cache save is stubbed, never attempted
    assert any("kit_wave_state.json" in v for v in res["violations"]) and any("systemd-run" in v for v in res["violations"])
    assert {w["item"]: w.get("mem_gb") for w in res["would"]}["good1"] == 48
    assert res["dies"]["s81"]["skip"] == {"SKIP-X": ["skipped1"]}
    after = {p.name: p.read_bytes() for p in fake_wave["ap"].iterdir()}
    assert after == before                                            # the wave state dir is byte-identical


def test_evaluate_restricted_to_dirty_dies(fake_wave):
    res = S.evaluate_forked(["qwen_compute"], "s", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert sorted(res["dies"]) == ["qwen_compute"]
    assert all(w["die"] == "qwen_compute" for w in res["would"]) and res["would"]


def test_evaluate_forked_reports_child_crash_and_timeout(fake_wave, tmp_path):
    bad = tmp_path / "bad" / "tools" / "autopilot"
    bad.mkdir(parents=True)
    (bad / "autopilot.py").write_text(FAKE_AP)
    (bad / "kit_wave.py").write_text("raise RuntimeError('broken rt')\n")
    sys.modules.pop("kit_wave", None)
    res = S.evaluate_forked(None, "", str(bad), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert "broken rt" in res["error"]
    slow = tmp_path / "slow" / "tools" / "autopilot"
    slow.mkdir(parents=True)
    (slow / "autopilot.py").write_text(FAKE_AP)
    (slow / "kit_wave.py").write_text("import time\ntime.sleep(30)\n")
    t0 = time.time()
    res = S.evaluate_forked(None, "", str(slow), str(fake_wave["sched"]), timeout=1.5, ap_dir=str(fake_wave["ap"]))
    assert "timed out" in res["error"] and time.time() - t0 < 10


# ------------------------------------------------------------------ the daemon loop
class FakeHosts:
    raw, status = "status", {"epyc7": {"admit": 500, "cores": 96, "load": 0}}

    def __init__(self):
        self.evs = []

    def tick(self, now=None):
        e, self.evs = self.evs, []
        return e

    def table(self):
        return {"hosts": self.status}


class ListSource:
    def __init__(self):
        self.evs = []

    def poll(self):
        e, self.evs = self.evs, []
        return e


def _daemon(tmp_path, results):
    calls = []

    def ev(dies, status_raw, rt_tools, sched_dir, **kw):
        calls.append(dies)
        return results(dies) if callable(results) else results
    src = ListSource()
    d = S.Daemon(sched_dir=tmp_path / "sched", ap_dir=tmp_path, coord=tmp_path, rt=tmp_path / "rt", evaluator=ev, hosts=FakeHosts(), sources=[src], log=lambda m: None)
    d.config_dies = lambda: [x for x in ["hbm", "qwen_compute", "s81"] if d.only is None or x in d.only]
    return d, src, calls


def test_daemon_debounces_and_evaluates_only_dirty_dies(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"would": [{"die": "s81", "item": "t1"}], "refused": {}, "wall_s": 1.0})
    d.last_reconcile = 1000.0
    src.evs = [{"kind": "hold", "die": "s81", "t": 1000.0}]
    assert d.step(now=1000.0) is False                              # inside the debounce window
    assert d.step(now=1000.0 + S.DEBOUNCE_S + 1.1) is True
    assert calls == [["s81"]]
    dec = S.read_jsonl(d.dir / "decisions.jsonl")
    assert [(x["decision"], x["row"]) for x in dec] == [("WOULD-LAUNCH", "s81/t1")]
    assert dec[0]["trigger"]["first_t"] == 1000.0 and dec[0]["trigger"]["kinds"] == ["hold"]
    assert dec[0]["host"] == "epyc7"                                 # fitted on the measured host table
    assert d.step(now=1010.0) is False                               # no event: no evaluation
    assert calls == [["s81"]]


def test_daemon_coalesces_a_long_burst(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.last_reconcile = 0.0 + 1e9
    t = 2000.0
    for i in range(int(S.COALESCE_MAX_S / 1.5) + 2):                # an event every 1.5 s: never quiet for DEBOUNCE_S
        src.evs = [{"kind": "stage", "die": "qwen_compute", "t": t}]
        if d.step(now=t):
            break
        t += 1.5
    assert calls == [["qwen_compute"]] and t - 2000.0 <= S.COALESCE_MAX_S + 1.5


def test_daemon_star_event_evaluates_all_and_rowbook_transitions(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    seq = [{"would": [{"die": "s81", "item": "t1"}, {"die": "qwen_compute", "item": "a"}], "refused": {"s81/t2": "hold_gate"}},
           {"would": [{"die": "s81", "item": "t1"}], "refused": {"s81/t2": "lbl"}}]
    d, src, calls = _daemon(tmp_path, lambda dies: seq.pop(0))
    d.last_reconcile = 1e12
    src.evs = [{"kind": "receipt", "die": "*", "t": 1.0}]
    d.step(now=1.0)
    d.step(now=10.0)
    src.evs = [{"kind": "rows", "die": "*", "t": 20.0}]
    d.step(now=20.0)
    d.step(now=30.0)
    assert calls == [["hbm", "qwen_compute", "s81"]] * 2
    dec = [(x["decision"], x["row"]) for x in S.read_jsonl(d.dir / "decisions.jsonl")]
    assert dec == [("WOULD-LAUNCH", "s81/t1"), ("WOULD-LAUNCH", "qwen_compute/a"), ("REFUSED", "s81/t2"),
                   ("REFUSED", "s81/t2"), ("DROPPED", "qwen_compute/a")]  # t1 stays eligible: no second record; t2's gate changed
    assert d.book.rows["s81/t1"]["since"] == pytest.approx(10.0, abs=5)


def test_daemon_restart_keeps_eligibility_clock(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, _ = _daemon(tmp_path, {"would": [{"die": "s81", "item": "t1"}], "refused": {}})
    d.last_reconcile = 1e12
    src.evs = [{"kind": "plan", "die": "s81", "t": 5.0}]
    d.step(now=5.0)
    d.step(now=9.0)
    since = d.book.rows["s81/t1"]["since"]
    d2, src2, _ = _daemon(tmp_path, {"would": [{"die": "s81", "item": "t1"}], "refused": {}})
    assert d2.book.rows["s81/t1"]["since"] == since and d2.n_events == d.n_events
    d2.last_reconcile = 1e12
    src2.evs = [{"kind": "stage", "die": "s81", "t": 50.0}]
    d2.step(now=50.0)
    d2.step(now=60.0)
    assert d2.book.rows["s81/t1"]["since"] == since                   # still eligible: the clock did not restart
    assert [x["decision"] for x in S.read_jsonl(d.dir / "decisions.jsonl")] == ["WOULD-LAUNCH"]


def test_daemon_reconcile_marks_missed_events_and_spool_wakes(tmp_path, monkeypatch):
    d, src, calls = _daemon(tmp_path, {"would": [{"die": "hbm", "item": "x"}], "refused": {}})
    monkeypatch.setattr(S, "RECONCILE_S", 100.0)
    d.last_reconcile = 0.0
    d.step(now=150.0)
    dec = S.read_jsonl(d.dir / "decisions.jsonl")
    assert dec[0]["missed_event"] is True and calls == [["hbm", "qwen_compute", "s81"]]
    S.notify("bind", die="hbm", sched_dir=d.dir)
    d.step(now=160.0)
    d.step(now=170.0)
    assert calls == [["hbm", "qwen_compute", "s81"], ["hbm"]]
    hb = json.loads((d.dir / "heartbeat.json").read_text())
    assert hb["mode"] == "shadow" and hb["queue"] == 1


def test_daemon_eval_error_is_logged_not_fatal(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"error": "boom"})
    d.last_reconcile = 1e12
    src.evs = [{"kind": "hold", "die": "s81", "t": 1.0}]
    d.step(now=1.0)
    d.step(now=10.0)
    ev = S.read_jsonl(d.dir / "evals.jsonl")
    assert ev[-1]["error"] == "boom" and not (d.dir / "decisions.jsonl").exists()


def test_only_dies_filter(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.only = {"qwen_compute"}
    d.last_reconcile = 1e12
    src.evs = [{"kind": "hold", "die": "s81", "t": 1.0}]
    d.step(now=1.0)
    d.step(now=10.0)
    assert calls == []                                               # an s81 event does not wake a QC-only daemon
    src.evs = [{"kind": "receipt", "die": "*", "t": 11.0}]
    d.step(now=11.0)
    d.step(now=20.0)
    assert calls == [["qwen_compute"]]


# ------------------------------------------------------------------ sources on real files / git
def test_state_source_events(tmp_path):
    st = {"items": {"k1": {"die": "s81", "item": "t1", "status": "RUNNING", "dir": str(tmp_path / "a1")}}}
    (tmp_path / "a1").mkdir()
    (tmp_path / "kit_wave_state.json").write_text(json.dumps(st))
    src = S.StateSource(tmp_path)
    assert src.poll() == []
    (tmp_path / "a1" / "result.json").write_text("{}")               # the stage finished before the tick collected it
    ev = src.poll()
    assert [(e["kind"], e["die"], e.get("item")) for e in ev] == [("stage", "s81", "t1")]
    st["items"]["k1"]["status"] = "PASS"
    time.sleep(0.01)
    (tmp_path / "kit_wave_state.json").write_text(json.dumps(st) + " ")
    ev = src.poll()
    assert [(e["kind"], e["die"]) for e in ev] == [("stage", "s81")] and "RUNNING->PASS" in ev[0]["detail"]["rows"]


def test_git_source_config_and_receipt_events(tmp_path):
    import subprocess
    g = tmp_path / "coord"
    (g / "autopilot").mkdir(parents=True)
    (g / "lanes").mkdir()

    def run(*a):
        subprocess.run(["git", "-C", str(g)] + list(a), check=True, capture_output=True)
    run("init", "-q")
    run("config", "user.email", "t@t")
    run("config", "user.name", "t")
    (g / S.CFG_REL).write_text(_cfg(s81={"plan": "a", "parked": "COORD"}))
    (g / "lanes/PLAN-VISUAL-REVIEW.tsv").write_text("h\n")
    run("add", "-A")
    run("commit", "-qm", "1")
    hs = S.GitSource("HEAD", g, paths_cfg=True, paths_receipt=True)
    assert hs.poll() == []
    (g / S.CFG_REL).write_text(_cfg(s81={"plan": "a", "parked": False}))
    (g / "lanes/PLAN-VISUAL-REVIEW.tsv").write_text("h\n2026\tqwen_kvsys\tkv3\tGOOD\n")
    run("commit", "-qam", "2")
    ev = hs.poll()
    assert sorted((e["kind"], e["die"]) for e in ev) == [("park", "s81"), ("receipt", "qwen_kvsys")]
    assert hs.poll() == []


# ------------------------------------------------------------------ compare
def test_compare_agree_tick_only_shadow_only():
    dec = [{"t": 100.0, "decision": "WOULD-LAUNCH", "row": "s81/t1"},
           {"t": 100.0, "decision": "WOULD-LAUNCH", "row": "s81/t2"},
           {"t": 200.0, "decision": "DROPPED", "row": "s81/t2"},
           {"t": 300.0, "decision": "WOULD-LAUNCH", "row": "s81/t2"},
           {"t": 100.0, "decision": "WOULD-LAUNCH", "row": "qwen_compute/x"}]
    launches = [(700.0, "s81/t1"), (900.0, "s81/t2"), (950.0, "hbm/z")]
    r = S.compare(dec, launches, since=0.0, until=5000.0, grace_s=1800)
    assert [(a["row"], a["delay_s"]) for a in r["agree"]] == [("s81/t1", 600.0), ("s81/t2", 600.0)]   # t2 counted from its LAST eligibility start
    assert [x["row"] for x in r["tick_only"]] == ["hbm/z"]
    assert [x["row"] for x in r["shadow_only"]] == ["qwen_compute/x"]
    assert r["tick_delay_median_s"] == 600.0 and r["agree_frac"] == 0.5 and r["flaps"] == ["s81/t2"]     # shadow-only counts against agreement


def test_tick_launches_parser(tmp_path):
    log = tmp_path / "log.txt"
    log.write_text("2026-11-29 00:24:53 PST AUTOPILOT: KIT-WAVE LAUNCH s81/svc_lo__t3 (type, 1 replicas) event-key c0 unit kw-1\n"
                   "2026-11-29 00:25:16 PST AUTOPILOT: KIT-WAVE LAUNCH-REFUSED qwen_compute/x: LBL-FAIL\n"
                   "2026-11-29 00:30:17 PST AUTOPILOT: TICK-TIMES total=606s load=19.6s\n")
    la, ticks = S.tick_launches(log, since=0)
    assert [r for _, r in la] == ["s81/svc_lo__t3"] and [x for _, x in ticks] == [606]


@pytest.mark.parametrize("argv,mut", [
    (["git", "-C", "/r", "cat-file", "-e", "c085ccb76d^{commit}"], False),
    (["git", "-C", "/r", "-c", "x=y", "log", "--format=%H commit", "-1"], False),
    (["git", "-C", "/r", "fetch", "origin"], True),
    (["git", "--git-dir", "/r/.git", "update-ref", "refs/x", "y"], True),
    (["bash", "-c", "cd /r && git -C /r push origin main"], True),
    (["bash", "-c", "git -C /r show HEAD:commit.txt"], False),
])
def test_argv_mutates_git_subcommand_only(argv, mut):
    assert S.argv_mutates(argv) is mut


@pytest.mark.parametrize("argv,mut", [
    (["ssh", "-o", "BatchMode=yes", "epyc8", "test -e /srv/x/kw43-wave/.ot-run-spill-copy && echo /srv/x; true"], False),
    (["ssh", "epyc8", "ls /srv/ot-heavy-logs/docker-out"], False),
    (["ssh", "epyc8", "cd /k && ot-run --host epyc8 -- make"], True),
    (["/usr/bin/ot-run", "--status"], False),
    (["bash", "-lc", "/home/u/.local/bin/ot-heavy run x"], True),
])
def test_argv_mutates_command_words_not_paths(argv, mut):
    assert S.argv_mutates(argv) is mut


def test_evaluate_parallel_one_child_per_die_and_global_cap(fake_wave, monkeypatch):
    res = S.evaluate_parallel(["s81", "qwen_compute"], "status", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert not res.get("error") and sorted(res["dies"]) == ["qwen_compute", "s81"]
    assert sorted(f"{w['die']}/{w['item']}" for w in res["would"]) == ["qwen_compute/good2", "s81/good1", "s81/infra_row"]


def test_merge_results_trims_to_global_budget_in_die_order():
    parts = [{"would": [{"die": "qwen_compute", "item": "a"}, {"die": "qwen_compute", "item": "b"}], "caps": {"max_inflight": 40, "inflight": 38}, "dies": {"qwen_compute": {}}},
             {"error": "boom"},
             {"would": [{"die": "s81", "item": "c"}], "caps": {"max_inflight": 40, "inflight": 38}, "dies": {"s81": {}}}]
    m = S.merge_results(parts, ["qwen_compute", "s4", "s81"])
    assert [w["item"] for w in m["would"]] == ["a", "b"] and m["refused"]["s81/c"].startswith("global-cap")
    assert m["errors"] == {"s4": "boom"} and "error" not in m


def test_daemon_errored_die_keeps_rows(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    seq = [{"would": [{"die": "s81", "item": "t1"}], "refused": {}}, {"would": [], "refused": {}, "errors": {"s81": "ssh down"}}]
    d, src, calls = _daemon(tmp_path, lambda dies: seq.pop(0))
    d.last_reconcile = 1e12
    for t in (1.0, 20.0):
        src.evs = [{"kind": "stage", "die": "s81", "t": t}]
        d.step(now=t)
        d.step(now=t + 9)
    assert "s81/t1" in d.book.rows and [x["decision"] for x in S.read_jsonl(d.dir / "decisions.jsonl")] == ["WOULD-LAUNCH"]


def test_host_events_dirty_only_resource_bound_dies(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    res = {"would": [], "refused": {}, "dies": {"hbm": {"ok": False, "resource_bound": False}, "qwen_compute": {"ok": True, "resource_bound": True},
                                                   "s81": {"ok": True, "resource_bound": False}}}
    d, src, calls = _daemon(tmp_path, res)
    d.last_reconcile = 1e12
    src.evs = [{"kind": "host", "die": "*", "t": 1.0}]                # unknown yet: all dies
    d.step(now=1.0)
    d.step(now=10.0)
    assert calls == [["hbm", "qwen_compute", "s81"]] and d.resource_bound == {"qwen_compute"}
    src.evs = [{"kind": "host", "die": "*", "t": 20.0}]
    d.step(now=20.0)
    d.step(now=30.0)
    assert calls[-1] == ["qwen_compute"]                               # a host event re-evaluates only the resource-bound die
    res["dies"]["qwen_compute"]["resource_bound"] = False
    src.evs = [{"kind": "host", "die": "*", "t": 40.0}]
    d.step(now=40.0)
    d.step(now=50.0)
    assert d.resource_bound == set()
    src.evs = [{"kind": "host", "die": "*", "t": 60.0}]
    d.step(now=60.0)
    d.step(now=70.0)
    assert len(calls) == 3                                            # nothing is resource-bound: a host event wakes nothing


def test_evaluate_marks_resource_bound(fake_wave):
    res = S.evaluate_forked(None, "status", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert res["dies"]["s81"]["resource_bound"] is True               # held_by_load is a load_hold refusal
    assert res["dies"]["qwen_compute"]["resource_bound"] is False


def test_seed_caches_merge_digests_copy_health(tmp_path):
    st = tmp_path / "state"
    st.mkdir()
    (st / "kw-tools-digests.json").write_text(json.dumps({"abc|stage|-": "d1"}))
    (st / "host_health.json").write_text(json.dumps({"down": {"epyc8": 1}}))
    sched = tmp_path / "sched"
    got = S.seed_caches(sched, state_root=st)
    assert json.loads(Path(got["digests"]).read_text()) == {"abc|stage|-": "d1"}
    Path(got["digests"]).write_text(json.dumps({"abc|stage|-": "d1", "new|stage|-": "d2"}))   # the shadow learned one
    (st / "kw-tools-digests.json").write_text(json.dumps({"abc|stage|-": "d1", "tick|x|-": "d3"}))
    (st / "host_health.json").write_text(json.dumps({"down": {}}))
    got = S.seed_caches(sched, state_root=st)
    assert json.loads(Path(got["digests"]).read_text()) == {"abc|stage|-": "d1", "new|stage|-": "d2", "tick|x|-": "d3"}
    assert json.loads(Path(got["host_health"]).read_text()) == {"down": {}}
    assert json.loads((st / "kw-tools-digests.json").read_text()) == {"abc|stage|-": "d1", "tick|x|-": "d3"}   # the tick's file is never written


def test_die_workers_keep_wave_order_within_a_die(fake_wave):
    many = [("s81", f"good{i:02d}") for i in range(6)] + [("s81", "held_y"), ("qwen_compute", "good2"), ("qwen_compute", "lbl_bad")]
    (fake_wave["ap"] / "OWNERS.tsv").write_text("\n".join(f"{d}\t{i}" for d, i in many))
    res = S.evaluate_forked(["s81", "qwen_compute"], "status", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert res.get("row_workers") == 2
    assert [w["item"] for w in res["would"]] == ["infra_row", "good2"] + [f"good{i:02d}" for i in range(6)]
    assert set(res["refused"]) == {"s81/held_y", "qwen_compute/lbl_bad"} and set(res["die_done_t"]) == {"s81", "qwen_compute"}


def test_plan_sees_all_dies_gates_only_selected(fake_wave):
    res = S.evaluate_forked(["qwen_compute"], "s", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert sorted(res["dies"]) == ["qwen_compute"] and {t["die"] for t in res["todo"]} == {"qwen_compute"}
    assert [i["item"] for i in res["infra"]] == ["infra_row"]          # the s81 INFRA row is scanned (it is in the plan's state) ...
    assert "s81/infra_row" not in res["refused"] and all(w["die"] == "qwen_compute" for w in res["would"])   # ... but not gated


def test_kill_children_on_term(fake_wave, tmp_path):
    slow = tmp_path / "slow2" / "tools" / "autopilot"
    slow.mkdir(parents=True)
    (slow / "autopilot.py").write_text(FAKE_AP)
    (slow / "kit_wave.py").write_text("import time\ntime.sleep(60)\n")
    kid = S._fork_eval(None, "", str(slow), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert kid[0] in S.CHILDREN
    t0 = time.time()
    S.kill_children()
    got = S._collect([kid], 30)
    assert time.time() - t0 < 10 and got[0].get("error") and kid[0] not in S.CHILDREN


def test_rowbook_stamps_each_die_with_its_own_completion():
    b = S.RowBook()
    res = {"would": [{"die": "qwen_compute", "item": "a"}, {"die": "s81", "item": "b"}], "refused": {}}
    recs = b.update({"qwen_compute", "s81"}, res, {}, 100.0, die_t={"qwen_compute": 30.0})
    assert {r["row"]: r["t"] for r in recs} == {"qwen_compute/a": 30.0, "s81/b": 100.0}


def test_cmd_compare_runs_on_files(tmp_path, monkeypatch, capsys):
    sd, ap = tmp_path / "sched", tmp_path / "ap"
    sd.mkdir()
    ap.mkdir()
    now = time.time()
    S.append_jsonl(sd / "decisions.jsonl", {"t": now - 600, "decision": "WOULD-LAUNCH", "row": "s81/t1", "trigger": {"first_t": now - 620, "n": 1}})
    S.append_jsonl(sd / "evals.jsonl", {"t": now - 600, "die_lat": {"s81": 20.0, "qwen_compute": 8.0}, "trigger": {"n": 1}})
    ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(now - 300))
    (ap / "log.txt").write_text(f"{ts} PST AUTOPILOT: KIT-WAVE LAUNCH s81/t1 (type, 1 replicas) unit u\n")
    monkeypatch.setattr(S, "SCHED_DIR", sd)
    monkeypatch.setattr(S, "AP_DIR", ap)
    assert S.main(["compare", "--hours", "1", "--json"]) == 0
    r = json.loads(capsys.readouterr().out)
    assert r["agree"][0]["row"] == "s81/t1" and 290 <= r["agree"][0]["delay_s"] <= 310
    assert r["event_to_decision_median_s"] == 20.0 and r["would_launch_event_to_decision_median_s"] == 20.0


def test_dry_launch_leaves_a_synthetic_row_later_rows_see(fake_wave):
    (fake_wave["ap"] / "OWNERS.tsv").write_text("s81\tfam_a\ns81\tfam_b\ns81\tgood1\ns81\tswallows")
    res = S.evaluate_forked(["s81"], "s", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert [w["item"] for w in res["would"]] == ["infra_row", "fam_a", "good1"]   # fam_b sees fam_a LAUNCHING (a synthetic row)
    assert res["refused"]["s81/fam_b"].startswith("launch_safe:")
    assert res["refused"]["s81/swallows"].startswith("TAINTED") and "s81/swallows" in res["tainted"]


def test_compare_intervals_stale_and_permissive_divergence():
    dec = [{"t": 100.0, "decision": "WOULD-LAUNCH", "row": "s81/a"}, {"t": 200.0, "decision": "REFUSED", "row": "s81/a", "why": "x"},
           {"t": 100.0, "decision": "WOULD-LAUNCH", "row": "s81/b"}, {"t": 3000.0, "decision": "DROPPED", "row": "s81/b"},
           {"t": 100.0, "decision": "WOULD-LAUNCH", "row": "s81/c"},
           {"t": 50.0, "decision": "REFUSED", "row": "s81/d", "why": "TAINTED write /x"}]
    r = S.compare(dec, [(5000.0, "s81/a"), (400.0, "s81/c"), (600.0, "s81/d")], 0.0, 6000.0, grace_s=1800)
    assert [x["row"] for x in r["agree"]] == ["s81/c"] and r["agree"][0]["delay_s"] == 300.0
    assert [x["row"] for x in r["tick_only"]] == ["s81/a"]                 # eligible long before, refused at launch time: no false agree
    assert [x["row"] for x in r["shadow_only"]] == ["s81/b"]               # wanted 48 min, never launched, then dropped: still reported
    assert [x["row"] for x in r["tainted"]] == ["s81/d"] and r["agree_frac"] == round(1 / 3, 4)


def test_state_books_and_gate_fields_raise_events(tmp_path):
    p = tmp_path / "kit_wave_state.json"
    p.write_text(json.dumps({"items": {"k": {"die": "s81", "item": "t1", "status": "FAIL"}}, "struct_stops": {}}))
    src = S.StateSource(tmp_path)
    p.write_text(json.dumps({"items": {"k": {"die": "s81", "item": "t1", "status": "FAIL", "class": "INFRA"}}, "struct_stops": {}}))
    os.utime(p, (time.time() + 5, time.time() + 5))
    evs = src.poll()
    assert [(e["die"], e["src"]) for e in evs] == [("s81", "state")]
    p.write_text(json.dumps({"items": {"k": {"die": "s81", "item": "t1", "status": "FAIL", "class": "INFRA"}}, "struct_stops": {"s81|t1": {"force_once": 1}}}))
    os.utime(p, (time.time() + 10, time.time() + 10))
    assert [(e["die"], e["src"]) for e in src.poll()] == [("*", "state-books")]


def test_glob_source_die_from_stop_file(tmp_path):
    g = S.GlobSource("park", tmp_path, "kit_wave.*.stop", r"^kit_wave\.(.+)\.stop$")
    (tmp_path / "kit_wave.s81.stop").write_text("")
    assert [(e["kind"], e["die"]) for e in g.poll()] == [("park", "s81")]
    (tmp_path / "kit_wave.s81.stop").unlink()
    assert [e["die"] for e in g.poll()] == ["s81"] and g.poll() == []


def test_git_source_keeps_base_on_unreadable_diff(tmp_path, monkeypatch):
    g = S.GitSource.__new__(S.GitSource)
    g.ref, g.coord, g.paths_cfg, g.paths_receipt, g.last = "HEAD", tmp_path, True, True, "aaa"
    monkeypatch.setattr(g, "head", lambda: "bbb")
    monkeypatch.setattr(S, "git", lambda args, cwd, timeout=60: (128, ""))
    assert [e["die"] for e in g.poll()] == ["*"] and g.last == "aaa"


def test_host_back_and_load_drop_are_host_events():
    old = {"epyc7": {"admit": 100, "run": 3, "load": 90.0}}
    new = {"epyc7": {"admit": 100, "run": 3, "load": 40.0}, "epyc8": {"admit": 400, "run": 0, "load": 1.0}}
    whys = {e["detail"]["host"]: e["detail"]["why"] for e in S.host_events(old, new)}
    assert "load" in whys["epyc7"] and "back" in whys["epyc8"]


def test_timer_rechecks_time_refused_dies(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.last_reconcile = 1e12
    d.book.rows = {"s81/t1": {"state": "REFUSED", "why": "retry_probe_defer: 3 probes in flight"}, "hbm/x": {"state": "REFUSED", "why": "HELD"}}
    d.step(now=1000.0)
    d.step(now=1000.0 + S.DEBOUNCE_S + 1)
    assert calls == [["s81"]]


def test_parallel_chunks_recheck_would_rows_in_order(fake_wave, monkeypatch):
    monkeypatch.setattr(S, "ROWS_PER_CHUNK", 1)
    monkeypatch.setattr(S, "ROW_WORKERS", 4)
    (fake_wave["ap"] / "OWNERS.tsv").write_text("s81\tx0\ns81\tfam_a\ns81\tx1\ns81\tfam_b")
    res = S.evaluate_forked(["s81"], "s", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]))
    assert res["row_workers"] == 3 and res["rechecked"] == 3                         # x0 gated before the fork (warm-up), 3 workers
    assert [w["item"] for w in res["would"]] == ["infra_row", "x0", "fam_a", "x1"]       # fam_b saw fam_a's synthetic row on the re-check
    assert res["refused"]["s81/fam_b"].startswith("launch_safe:")


def test_sandbox_mkdir_existing_kill_chmod_symlink(tmp_path):
    code = (
        "import os, sys, json, pathlib; sys.path.insert(0, %r); import ot_sched as S; v=[]; S.install_sandbox([%r], v); r={}\n"
        "pathlib.Path(%r).mkdir(parents=True, exist_ok=True); r['mkdir_existing']='ok'\n"
        "for name, f in (('chmod', lambda: os.chmod(%r, 0o755)), ('kill', lambda: os.kill(os.getpid(), 15)),\n"
        "                ('symlink', lambda: os.symlink('/etc', %r)), ('mkdir_new', lambda: os.mkdir(%r))):\n"
        "    try:\n        f(); r[name]='ok'\n"
        "    except PermissionError:\n        r[name]='refused'\n"
        "os.kill(os.getpid(), 0); r['kill0']='ok'\nprint(json.dumps(r))"
    ) % (str(Path(S.__file__).parent), str(tmp_path / "sched"), str(tmp_path), str(tmp_path), str(tmp_path / "ln"), str(tmp_path / "newdir"))
    (tmp_path / "sched").mkdir()
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, timeout=60)
    assert json.loads(p.stdout.strip().splitlines()[-1]) == {"mkdir_existing": "ok", "chmod": "refused", "kill": "refused", "symlink": "refused",
                                                             "mkdir_new": "refused", "kill0": "ok"}, p.stderr[-500:]


def test_cgroup_probe_never_contacts_terminated_hosts():
    seen = []

    class P:
        returncode, stdout = 0, '{"cores": 8, "usage_usec": 1, "t": 1.0}'
    h = S.Hosts.__new__(S.Hosts)
    h.hub, h.cg, h.run = "intel2", {}, lambda cmd, **k: seen.append(cmd) or P()
    h.poll_cgroups(["epyc7", "epyc12", "epyc3"])
    assert [c[-2] for c in seen if c[0] == "ssh"] == ["epyc7"]


def test_redirect_caches_points_wave_writes_at_private_copies(tmp_path):
    class K:
        PHASE_SPLIT_LOG = "/real/coord/autopilot/kit_wave_phase_split.log"

        @staticmethod
        def _receipt_cache_path(AP):
            return Path(AP.AP_DIR) / "host_tree_receipts.json"

    class AP:
        AP_DIR = tmp_path / "ap"
    AP.AP_DIR.mkdir()
    (AP.AP_DIR / "host_tree_receipts.json").write_text('{"h|t|x": 1}')
    S.redirect_caches(K, AP, tmp_path / "sched")
    assert K._receipt_cache_path(AP) == tmp_path / "sched" / "cache" / "host_tree_receipts.json"
    assert json.loads(K._receipt_cache_path(AP).read_text()) == {"h|t|x": 1}
    assert K.PHASE_SPLIT_LOG.startswith(str(tmp_path / "sched" / "cache"))


def test_drive_launches_driven_die_for_real_and_journals_book_ops(fake_wave, tmp_path, monkeypatch):
    real_log = tmp_path / "real_log.txt"
    monkeypatch.setenv("FAKE_AP_REAL_LOG", str(real_log))
    res = S.evaluate_forked(["s81", "qwen_compute"], "s", str(fake_wave["rt"]), str(fake_wave["sched"]), ap_dir=str(fake_wave["ap"]), drive=["s81"])
    assert not res.get("error"), res
    assert sorted(w["item"] for w in res["launched"]) == ["good1", "infra_row"]
    assert (fake_wave["ap"] / "launched_good1").exists() and "KIT-WAVE LAUNCH s81/good1" in real_log.read_text()
    ops = [json.loads(ln) for ln in (fake_wave["ap"] / "journal_ops.jsonl").read_text().splitlines()]
    assert ["set", "struct_stops", "good1", {"forced_n": 1}] in [o for line in ops for o in line]
    assert "FAKE-DRIVE infra s81/infra_row edits ['k1']" in real_log.read_text()   # INFRA flag + the scan's own row edits reach drive_launch
    assert res["refused"]["qwen_compute/writes"].startswith("TAINTED")          # a shadow die stays sandboxed after the real launches
    assert [w["item"] for w in res["would"] if w["die"] == "qwen_compute"] == ["good2"]


def test_daemon_holds_drive_locks_only_when_enabled(tmp_path, monkeypatch):
    import fcntl
    got = []
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.evaluator = lambda dies, *a, **kw: got.append(kw.get("drive")) or {"would": [], "refused": {}}
    d.cfg_drive = {"qwen_compute"}
    d.run_eval(now=1.0, reconcile=True)
    assert got[-1] is None and d.drive_locks == {}                             # OT_SCHED_DRIVE off: shadow only
    d.drive_enabled = True
    d.run_eval(now=2.0, reconcile=True)
    assert got[-1] == ["qwen_compute"]
    f = open(S.drive_lock_path(tmp_path, "qwen_compute"), "a")
    try:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            held_elsewhere = False
        except BlockingIOError:
            held_elsewhere = True
    finally:
        f.close()
    assert held_elsewhere
    d.cfg_drive = set()
    d.run_eval(now=3.0, reconcile=True)
    assert d.drive_locks == {} and got[-1] is None


def test_daemon_records_launched_decision_with_delay(tmp_path, monkeypatch):
    monkeypatch.setattr(S, "RECONCILE_S", 1e9)
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}, "launched": [{"die": "s81", "item": "t1", "unit": "u1", "attempt": 2}]})
    d.last_reconcile = 1e12
    src.evs = [{"kind": "hold", "die": "s81", "t": 100.0}]
    d.step(now=100.0)
    d.step(now=100.0 + S.DEBOUNCE_S + 1)
    rec = [x for x in S.read_jsonl(d.dir / "decisions.jsonl") if x["decision"] == "LAUNCHED"]
    assert rec and rec[0]["row"] == "s81/t1" and rec[0]["unit"] == "u1" and rec[0]["event_to_launch_s"] >= 0


def test_systemctl_read_queries_pass_unit_changes_refused():
    assert not S.argv_mutates(["systemctl", "--user", "list-units", "--state=active", "--no-legend"])
    assert not S.argv_mutates(["systemctl", "--user", "show", "kw-x.service", "-p", "MainPID"])
    assert S.argv_mutates(["systemctl", "--user", "stop", "kw-x.service"])
    assert S.argv_mutates(["systemctl", "--user", "start", "kw-x.service"])
    assert S.argv_mutates(["bash", "-c", "systemctl --user list-units"])          # inside a shell line: still refused


def test_compare_counts_a_shadow_decision_after_the_ticks_own_sweep_as_late_agreement():
    dec = [{"t": 171.0, "decision": "WOULD-LAUNCH", "row": "s81/t7"}, {"t": 260.0, "decision": "DROPPED", "row": "s81/t7"}]
    r = S.compare(dec, [(100.0, "s81/t7"), (100.0, "s81/z")], 0.0, 5000.0)
    assert [x["row"] for x in r["agree_late"]] == ["s81/t7"] and r["agree_late"][0]["lag_s"] == 71.0
    assert [x["row"] for x in r["tick_only"]] == ["s81/z"] and r["agree_frac"] == 0.5 and r["shadow_only"] == []


def test_host_inputs_cache_applies_fresh_and_probes_when_stale(tmp_path):
    calls = []

    class K:
        __file__ = "/rt/abc/tools/autopilot/kit_wave.py"
        GEN_DISK_MIN_GB = 60

        @staticmethod
        def host_inputs(AP, cfg, st, status, ap_dir, sweep=True):
            calls.append(sweep)
            cfg["_otrun_status"] = status
            cfg["_spill_marked"] = {"epyc7": {"s81"}}
            cfg["_workroot_low"] = {}
            st["src_incomplete_last"] = {"t": 1, "dies": {}}
            K.GEN_DISK_MIN_GB = 90

    class AP:
        AP_DIR = tmp_path
    (tmp_path / "cache").mkdir()
    cfg, st = {"dies": {}}, {}
    assert S.host_inputs_cached(K, AP, cfg, st, {"h": {}}, tmp_path) == "probed" and calls == [False]
    K.GEN_DISK_MIN_GB = 60
    cfg2, st2 = {"dies": {}, "_otrun_status": {"new": 1}}, {}
    assert S.host_inputs_cached(K, AP, cfg2, st2, {}, tmp_path).startswith("cache") and calls == [False]
    assert cfg2["_spill_marked"] == {"epyc7": ["s81"]} and cfg2["_otrun_status"] == {"new": 1}       # status is never taken from the cache
    assert st2["src_incomplete_last"] == {"t": 1, "dies": {}} and K.GEN_DISK_MIN_GB == 90
    assert S.host_inputs_cached(K, AP, {"dies": {}}, {}, {}, tmp_path, max_age=0) == "probed" and len(calls) == 2


def test_daemon_heartbeat_and_release_after_failed_evaluations(tmp_path, monkeypatch):
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.drive_enabled, d.cfg_drive = True, {"s81"}
    d.evaluator = lambda dies, *a, **kw: {"would": [], "refused": {}, "drive_capable": True}
    d.run_eval(now=1.0, reconcile=True)
    hb = S.drive_hb_path(tmp_path, "s81")
    assert "s81" in d.drive_locks and hb.exists()
    os.utime(hb, (1.0, 1.0))
    d.run_eval(now=2.0, reconcile=True)
    assert hb.stat().st_mtime > 1000                                             # a deciding evaluation touches the heartbeat
    d.evaluator = lambda dies, *a, **kw: {"would": [], "refused": {}, "errors": {"s81": "boom"}}
    os.utime(hb, (1.0, 1.0))
    for i in range(S.DRIVE_FAIL_RELEASE):
        d.run_eval(now=3.0 + i, reconcile=True)
    assert "s81" not in d.drive_locks and hb.stat().st_mtime < 1000             # released, heartbeat left to age
    d.run_eval(now=10.0, reconcile=True)
    assert "s81" not in d.drive_locks                                            # not retaken before DRIVE_FAIL_RETRY_S
    d.drive_fail_t["s81"] = time.time() - S.DRIVE_FAIL_RETRY_S - 1
    d.evaluator = lambda dies, *a, **kw: {"would": [], "refused": {}, "drive_capable": True}
    d.run_eval(now=11.0, reconcile=True)
    d.run_eval(now=12.0, reconcile=True)
    assert "s81" in d.drive_locks


def test_probe_books_carry_the_shadows_newer_verdicts_only(tmp_path):
    (tmp_path / "cache").mkdir()
    st = {"bind_preflight": {"g1": {"t": 100, "sig_t": 500, "stale": {}}, "g2": {"t": 900}}}
    S.probe_books_save({"bind_preflight": {"g1": {"t": 100, "sig_t": 800, "stale": {"x": 1}}, "g2": {"t": 50}, "g3": {"t": 10}},
                        "bind_probe_host": {"s81": {"host": "epyc8"}}}, tmp_path)
    assert S.probe_books_load(st, tmp_path) == 3
    assert st["bind_preflight"]["g1"]["sig_t"] == 800 and st["bind_preflight"]["g2"] == {"t": 900} and "g3" in st["bind_preflight"]
    assert st["bind_probe_host"] == {"s81": {"host": "epyc8"}}


def test_compare_lists_tick_sweep_relaunches_apart(tmp_path):
    log = tmp_path / "log.txt"
    log.write_text("2026-11-29 04:44:10 PST AUTOPILOT: KIT-WAVE RESTAGE s81/t1 unit kw-a (epyc7 -> intel2)\n"
                   "2026-11-29 04:44:11 PST AUTOPILOT: KIT-WAVE HUNG-WATCH CANCEL s81/t3@2 units ['kw-b'] relaunched as a free infra retry\n"
                   "2026-11-29 04:45:54 PST AUTOPILOT: KIT-WAVE LAUNCH s81/t3 (type, 1 replicas) event-key e\n"
                   "2026-11-29 04:45:52 PST AUTOPILOT: KIT-WAVE LAUNCH s81/t1 (type, 1 replicas) event-key e\n"
                   "2026-11-29 04:45:53 PST AUTOPILOT: KIT-WAVE LAUNCH s81/t2 (type, 1 replicas) event-key e\n")
    sweeps = {}
    launches, _ = S.tick_launches(log, 0.0, sweeps=sweeps)
    assert sorted(sweeps) == ["s81/t1", "s81/t3"] and len(launches) == 3
    r = S.compare([], launches, 0.0, launches[-1][0] + 10, sweeps=sweeps)
    assert sorted(x["row"] for x in r["tick_sweep"]) == ["s81/t1", "s81/t3"] and [x["row"] for x in r["tick_only"]] == ["s81/t2"]


def test_memo_pure_calls_the_wave_function_once_per_distinct_text():
    calls = []

    class K:
        @staticmethod
        def _code_only(txt):
            calls.append(txt)
            return txt.upper()
    S.memo_pure(K)
    S.memo_pure(K)                                                               # idempotent: never wraps twice
    assert [K._code_only(x) for x in ("a", "b", "a", "a")] == ["A", "B", "A", "A"] and calls == ["a", "b"]


def test_daemon_counts_a_die_whose_every_driven_row_failed_and_keeps_heartbeats_only_when_capable(tmp_path, monkeypatch):
    d, src, calls = _daemon(tmp_path, {"would": [], "refused": {}})
    d.drive_enabled, d.cfg_drive = True, {"s81"}
    d.evaluator = lambda dies, *a, **kw: {"would": [], "refused": {}, "drive_capable": True, "drive_n": {"s81": 2}, "drive_bad": {"s81": 2}}
    for i in range(S.DRIVE_FAIL_RELEASE):
        d.run_eval(now=1.0 + i, reconcile=True)
    assert "s81" not in d.drive_locks                                            # every row failed, every time: released
    d2, _, _ = _daemon(tmp_path / "b", {"would": [], "refused": {}})
    (tmp_path / "b").mkdir(exist_ok=True)
    d2.ap_dir = tmp_path / "b"
    d2.drive_enabled, d2.cfg_drive = True, {"s81"}
    d2.evaluator = lambda dies, *a, **kw: {"would": [], "refused": {}, "drive_capable": False}
    d2.run_eval(now=1.0, reconcile=True)
    hb = S.drive_hb_path(d2.ap_dir, "s81")
    os.utime(hb, (1.0, 1.0))
    d2.drive_heartbeats(time.time())
    assert hb.stat().st_mtime < 1000                                             # an rt that cannot drive: the heartbeat ages
    d2.drive_capable = True
    d2.drive_heartbeats(time.time())
    assert hb.stat().st_mtime > 1000                                             # healthy and capable: kept fresh between evaluations
    d2.drive_fail["s81"] = 1
    os.utime(hb, (1.0, 1.0))
    d2.drive_hb_t["s81"] = 0.0
    d2.drive_heartbeats(time.time())
    assert hb.stat().st_mtime < 1000                                             # failing: not refreshed by the loop


def test_forked_children_drop_their_copies_of_the_drive_lock(tmp_path, monkeypatch):
    import fcntl
    f = open(tmp_path / "lk", "a")
    fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    S.DRIVE_LOCK_FDS.add(f.fileno())
    fd = f.fileno()

    def ev(*a, **k):
        try:
            os.fstat(fd)
            return {"fd": "open"}
        except OSError:
            return {"fd": "closed"}
    monkeypatch.setattr(S, "evaluate", ev)
    try:
        assert S.evaluate_forked(["s81"], "", str(tmp_path), str(tmp_path))["fd"] == "closed"     # the evaluation child
    finally:
        S.DRIVE_LOCK_FDS.discard(fd)
        f.close()


def test_local_python_probe_through_bash_is_read_like_ssh():
    assert not S.argv_mutates(["bash", "-c", "python3 -I -c 'import os; print(1)  # rm -rf mv git commit'"])
    assert S.argv_mutates(["bash", "-c", "rm -f x; python3 -c 1"])
