"""KV-HG-V3 12-16 (COORD option 2): a bind whose pair image is stale must still emit the ECTL RESPONSE_LAT / QK_ISSUE_AGE of the
landed krq / krs depths for qkd_ectl3_kiss_st.  Before, the hook failure was all-or-nothing and every hg bound RTL kept the
as-built 80 / 91 while the plan lanes land at 26 / 37, so the hardened quarters' CORE_QK / CORE_RL guard refused the kit.
Stub binder, no Yosys.   python3 -m pytest tools/die_plan/test_param_pending_ectl.py"""
import os
import sys
import tempfile
import types
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(HERE))
import bind  # noqa: E402

STALE = ("def regen(ctx):\n    raise ValueError('pair image pair_image_txdp.json is stale for this bind: "
         "record K [1] vs bind K [2]')\n")
OTHER = "def regen(ctx):\n    raise ValueError('PV columns not equalised')\n"


def _legs(krq, krs, frames):
    """ectl cells are 0..n-1; slg leaves are n.. ; ectl.req_* -> slg.kreq and slg.krsp -> ectl.rsp_*"""
    legs = {}
    for ci, p in enumerate(frames):
        legs[(len(frames) + ci, "kreq", 0)] = (p, "req_k", krq, krq)
        legs[(ci, "rsp_k", 0)] = (f"slg{ci}", "krsp", krs, krs)
    return legs


def stub(tmp, hook=STALE, krq=7, krs=11, frames=("ectl_EN_0", "ectl_WS_3"), plan_params=None):
    cells = [types.SimpleNamespace(path=p, params={"RESPONSE_LAT": "80", "QK_ISSUE_AGE": "91"}, ytype="T",
                                   module="qkd_ectl3_kiss_st_x", kind="leaf") for p in frames]
    (Path(tmp) / "hook.py").write_text(hook)
    s = types.SimpleNamespace()
    s.ab = {"param_regen": {"file": str(Path(tmp) / "hook.py")}}
    s.base = str(ROOT)           # the repo tree holds bind/kv_regen.py (the rule reads its helpers)
    s.errors = bind.AdvisoryErrors()
    s.F = types.SimpleNamespace(cells=cells)
    s.cell_index = lambda: {c.path: i for i, c in enumerate(cells)}
    s.param_defaults = {}
    s.plan_leaf_params = lambda: (plan_params or {}, [])
    s._legs_fixture = _legs(krq, krs, frames)
    return s, cells


def _run(s, monkeypatch):
    import param_pending_rules as P
    real = P._load_kv_regen

    def load(base):
        KR = real(base)
        KR._legs = lambda ctx: s._legs_fixture
        return KR
    monkeypatch.setattr(P, "_load_kv_regen", load)
    os.environ.pop("OT_BIND_PARAM_STRICT", None)
    bind.Binder.regen_params(s)


def test_stale_pair_image_still_emits_26_37(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        s, cells = stub(d)                       # krq 7 + krs 11 + 8 = 26 -> QK 37
        _run(s, monkeypatch)
        for c in cells:
            assert c.params["RESPONSE_LAT"] == "26" and c.params["QK_ISSUE_AGE"] == "37", c.params
        assert s.param_pending["status"] == "PENDING: pair image stale"      # still PENDING for the pair image
        assert s.param_pending["applied_independent"]["ectl"]["RESPONSE_LAT"] == 26
        assert "independent rules applied: ectl" in s.param_regen["record"]["status"]
        assert {r["param"] for r in s.param_regen["changed"]} == {"RESPONSE_LAT", "QK_ISSUE_AGE"}
        assert len(s.errors) == 0


def test_qk_floor_and_above_floor(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        s, cells = stub(d, krq=2, krs=2)         # RL 12 -> 12 + 11 < 34 -> floor
        _run(s, monkeypatch)
        assert (cells[0].params["RESPONSE_LAT"], cells[0].params["QK_ISSUE_AGE"]) == ("12", "34")


def test_other_hook_failure_stays_all_or_nothing(monkeypatch):
    # only the stale-pair class is independent of the ectl rule's inputs; any other PARAM_REGEN failure keeps the as-built values
    with tempfile.TemporaryDirectory() as d:
        s, cells = stub(d, hook=OTHER)
        _run(s, monkeypatch)
        assert cells[0].params["RESPONSE_LAT"] == "80"
        assert "applied_independent" not in (s.param_pending or {})


def test_unequal_frames_are_named_not_guessed(monkeypatch):
    with tempfile.TemporaryDirectory() as d:
        s, cells = stub(d)
        s._legs_fixture[(0, "rsp_k", 0)] = ("slg0", "krsp", 13, 13)     # frame 0 round trip 28, frame 1 26
        _run(s, monkeypatch)
        assert cells[0].params["RESPONSE_LAT"] == "80"                  # no per-frame guess: as-built kept
        assert "differ per frame" in s.param_pending["applied_independent"]["ectl"]["error"]
