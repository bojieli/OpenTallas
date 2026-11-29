"""TOOL-SCHED 11-29: pass_inputs() is the one place the wave pass derives its launch inputs; _step calls it and ot_sched.py evaluates with it"""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as K


class FakeAP:
    DRY = True
    HUB_NAME = "intel2"
    AP_DIR = None
    COORD = None
    NEAR_COUNT_FILE = "lanes/NEAR-COUNT.tsv"

    def __init__(self, ap_dir):
        self.AP_DIR = ap_dir
        self.lines = []

    def log(self, m):
        self.lines.append(m)

    def read_coord(self, rel):
        return ""

    def coord_append(self, rel, line):
        self.lines.append(line)


def test_step_calls_pass_inputs_and_keeps_pin_tags():
    src = inspect.getsource(K._step)
    assert "pass_inputs(AP, cfg, st, ap_dir)" in src and "pin_tags_step(AP, cfg, st)" in src
    assert src.index("pass_inputs(AP, cfg, st, ap_dir)") < src.index("collect(AP, cfg, st, notices)")
    body = inspect.getsource(K.pass_inputs)
    for part in ("compile_hold_records", "apply_tree_switches", "_item_cells", "_mem_x", "_unblocks", "hub_disk_gate"):
        assert part in body
    assert "pin_tags_step" not in body.split('"""', 2)[2]


def test_pass_inputs_derives_fields_and_never_raises(tmp_path):
    ap = FakeAP(tmp_path)
    cfg = {"dies": {}}
    st = {"items": {"k": {"die": "s81", "item": "t1", "status": "RUNNING", "cells": "1200"}},
          "repeat_ledger": {"s81|t1@ev": {"mem_x": 1.5}}}
    K.pass_inputs(ap, cfg, st, tmp_path)
    assert cfg["_item_cells"] == {("s81", "t1"): 1200}
    assert cfg["_item_names"] == {"s81": ["t1"]} and cfg["_item_active"] == {"s81": ["t1"]}
    assert cfg["_mem_x"] == {"s81|t1": 1.5} and cfg["_unblocks"] == []
    assert "_hub_disk_low" in cfg


def test_host_inputs_sweep_false_reads_only(tmp_path, monkeypatch):
    ap = FakeAP(tmp_path)
    called = []
    for n in ("reclaim_terminal_sweep", "sync_die_inputs", "sync_item_inputs"):
        monkeypatch.setattr(K, n, lambda *a, _n=n, **k: called.append(_n) or True)
    monkeypatch.setattr(K, "host_disk_fall", lambda *a: {"epyc7": 1.0})
    monkeypatch.setattr(K, "workroot_low", lambda *a: {})
    monkeypatch.setattr(K, "spill_marked", lambda *a: {})
    monkeypatch.setattr(K, "src_incomplete", lambda *a: {})
    cfg, st = {"dies": {}}, {"items": {}}
    K.host_inputs(ap, cfg, st, {"epyc7": {"admit": 100, "scratch_gb": 900}}, tmp_path, sweep=False)
    assert called == [] and cfg["_disk_fall"] == {"epyc7": 1.0} and cfg["_otrun_status"]["epyc7"]["admit"] == 100
    assert cfg["_ap_dir"] == tmp_path and "src_incomplete_last" in st
    K.host_inputs(ap, cfg, st, {}, tmp_path)
    assert called == ["reclaim_terminal_sweep", "sync_die_inputs", "sync_item_inputs"]


def test_step_uses_shared_host_inputs_and_infra_scan():
    src = inspect.getsource(K._step)
    assert "host_inputs(AP, cfg, st, status, ap_dir)" in src and "infra_relaunch_rows(AP, cfg, st, ap_dir, held)" in src
    assert src.index("host_inputs(") < src.index("infra_relaunch_rows(") < src.index("plan_dies(")
    assert "workroot_low(" not in src and "infra_relaunch_due(" not in src


def test_infra_relaunch_rows_marks_fail_and_avoid_host(monkeypatch, tmp_path):
    ap = FakeAP(tmp_path)
    monkeypatch.setattr(K, "infra_relaunch_due", lambda cfg, rec, st: rec["status"] == "RETRY-INFRA")
    monkeypatch.setattr(K, "counted_now", lambda *a: False)
    monkeypatch.setattr(K, "stop_reason", lambda *a: "")
    monkeypatch.setattr(K, "superseded_unstarted", lambda *a: "")
    monkeypatch.setattr(K, "load_hold", lambda cfg, die, item, *a: item == "held")
    monkeypatch.setattr(K, "ensure_plan_view", lambda *a: True)
    st = {"items": {"a": {"die": "s81", "item": "t1", "status": "RETRY-INFRA", "kill_host": "epyc8", "replicas": 2},
                    "b": {"die": "s81", "item": "held", "status": "RETRY-INFRA"},
                    "c": {"die": "s81", "item": "t3", "status": "RUNNING"}}}
    cfg, held = {"dies": {"s81": {}}}, {}
    got = list(K.infra_relaunch_rows(ap, cfg, st, tmp_path, held))
    assert [(r["item"], row["replicas"]) for r, row in got] == [("t1", 2)]
    assert st["items"]["a"]["status"] == "FAIL" and cfg["_avoid_host"] == {("s81", "t1"): "epyc8"} and held == {"s81": 1}
