"""XGO-FRAME (PR-REVIEW 12-26): what cannot be judged is named and stops: a bit without a traceable source, a frame without its three blocks, one UNKNOWN element."""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import xgo_frame_check as X  # noqa: E402
from test_xgo_frame_check import P, ROOT  # noqa: E402

B = {int(p["name"][-1]): p["type"] for p in P["partitions"] if p["name"].startswith("fE2_p4_b")}


def test_one_bit_without_a_source_stops_its_element(monkeypatch):
    real = X.Frame.pin
    monkeypatch.setattr(X.Frame, "pin", lambda s, k, i, p, b: (0, 0, "OPEN") if (k, i, p, b) == (1, "u_e6", "xs_p", 0) else real(s, k, i, p, b))
    r = {x[0]: x for x in X.run(P, ROOT, only=["E2_p4"])["E2_p4"][1]}
    assert r["r1.u_e6"][2] == "UNKNOWN" and r["r1.u_e6"][4] == [("xs_p", 0, "OPEN")] and r["r1.u_e7"][2] == "PASS"
    got = X.build_gate(P, ROOT, [B[1]], env={})
    assert len(got) == 1 and "r1.u_e6 UNKNOWN" in got[0]


def test_a_frame_needs_its_three_blocks():
    q = copy.deepcopy(P)
    q["partitions"] = [p for p in q["partitions"] if p["name"] != "fE2_p4_b2"]
    r = X.run(q, ROOT, only=["E2_p4"])["E2_p4"][1]
    assert [x[2:4] for x in r] == [("UNKNOWN", "blocks [0, 1]")]
    assert "blocks [0, 1]" in X.build_gate(q, ROOT, [B[1]], env={})[0]
