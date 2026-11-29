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
