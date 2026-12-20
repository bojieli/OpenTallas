"""plan_prov integration (PLAN-PROV 12-16 review fix): the library tests in test_plan_prov.py say what a stamp looks like;
these say that the TOOLS actually write one, that it hashes the plan they READ (not the file they write), and that the
committed plan artefacts are what their filename claims.  Review: stripping the ft_hop_fix stamp left 91 passed, and
stamping the output instead of the input also passed."""
import ast
import gzip
import hashlib
import json
import re
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(ROOT))
import plan_prov as PROV  # noqa: E402,F401

TEN = ["ft_hop_fix", "ft_channel_route", "ft_throat_fix", "ft_seam_fix", "ft_nudge", "ft_reach_fix", "ft_add_station",
       "reset_long_hops", "core_pins_orient", "core_face_repin"]
BODY = b'{"note": "PRIOR-NOTE", "latency": {"lanes": {}}}'


def _in_sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:12]


# ------------------------------------------------ behavioural: the two tools whose main is cheap to drive

def _drive_hop_fix(tmp_path, monkeypatch):
    import ft_hop_fix as FH
    plan, out, led = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "led.json"
    plan.write_bytes(BODY)
    monkeypatch.setattr(FH.S, "Plan", lambda raw: object())
    monkeypatch.setattr(FH, "long_hops", lambda *a, **k: [])
    monkeypatch.setattr(FH, "grow_gaps", lambda *a, **k: [])
    assert FH.main([str(plan), str(out), str(led), "--grow-gaps"]) == 0
    return plan, out


def _drive_reset(tmp_path, monkeypatch):
    import reset_long_hops as RL
    plan, out, led = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "led.json"
    plan.write_bytes(BODY)
    monkeypatch.setattr(RL, "load_plan", lambda raw, p: object())
    monkeypatch.setattr(RL, "long_parts", lambda P: ({}, {}))
    assert RL.main([str(plan), str(out), str(led), "--no-pin-move"]) == 0
    return plan, out


@pytest.mark.parametrize("drive", [_drive_hop_fix, _drive_reset])
def test_tool_writes_a_stamp_naming_the_input_it_read_and_its_argv(drive, tmp_path, monkeypatch):
    plan, out = drive(tmp_path, monkeypatch)
    note = json.loads(out.read_text())["note"]
    head, _, tail = note.partition(" <- ")
    assert "in=%s" % _in_sha(plan) in head                      # the INPUT's sha, which differs from the output file's
    assert _in_sha(plan) != _in_sha(out)
    assert "@" in head and "argv=[.../in.json .../out.json .../led.json" in head
    assert tail == "PRIOR-NOTE"                                 # history kept behind the arrow


def test_hop_fix_records_the_geometry_changing_flag(tmp_path, monkeypatch):
    _, out = _drive_hop_fix(tmp_path, monkeypatch)
    assert "--grow-gaps" in json.loads(out.read_text())["note"]


# ------------------------------------------------ static: all ten conversions

def _stamp_calls(tool):
    tree = ast.parse((HERE / (tool + ".py")).read_text())
    return [n for n in ast.walk(tree) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
            and n.func.attr == "stamp" and isinstance(n.func.value, ast.Name) and n.func.value.id == "PROV"]


@pytest.mark.parametrize("tool", TEN)
def test_each_converted_tool_stamps_the_plan_it_reads_not_the_one_it_writes(tool):
    calls = _stamp_calls(tool)
    assert len(calls) == 1, "%s must call PROV.stamp exactly once (found %d)" % (tool, len(calls))
    c = calls[0]
    assert isinstance(c.args[2], ast.Name) and c.args[2].id == "__file__"
    plan_expr = ast.unparse(c.args[3])
    assert plan_expr in ("a.plan", "plan"), "%s stamps %r: that is not the input plan argument" % (tool, plan_expr)
    src = (HERE / (tool + ".py")).read_text()
    assert re.search(r"Path\(\s*%s\s*\)\.read_text" % re.escape(plan_expr), src), "%s never reads %s" % (tool, plan_expr)


@pytest.mark.parametrize("tool", TEN)
def test_each_converted_tool_no_longer_writes_a_name_only_note(tool):
    assert not re.search(r'raw\["note"\]\s*=\s*"[^"]*<- "', (HERE / (tool + ".py")).read_text())


# ------------------------------------------------ the committed artefacts are what their filenames say

ARTEFACT = re.compile(r"_([0-9a-f]{12})\.json\.gz$")


def _artefacts():
    return sorted(p for p in (ROOT / "physical" / "die_plan").rglob("*.json.gz") if ARTEFACT.search(p.name))


def test_the_four_live_artefacts_are_present():
    names = {p.name for p in _artefacts()}
    assert {"plan_roll_qwen_compute_r002t_por_7180415f8a94.json.gz", "plan_row_REFLOOR-KV_launch_5974a7f6a577.json.gz",
            "plan_s81_formG2g_nonsvc_1203_por_33aebeb712b4.json.gz", "source_plan_por_24ed59fea755.json.gz"} <= names, \
        "found %d hex-suffixed artefacts: %s" % (len(names), sorted(names))


@pytest.mark.parametrize("path", _artefacts(), ids=lambda p: p.name)
def test_artefact_filename_sha_is_its_decompressed_sha256(path):
    h = hashlib.sha256()
    n = 0
    with gzip.open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(4 << 20), b""):
            h.update(chunk)
            n += len(chunk)
    assert n > 0
    assert h.hexdigest()[:12] == ARTEFACT.search(path.name).group(1), "%s: %d decompressed bytes" % (path.name, n)
