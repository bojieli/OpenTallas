"""qc_s1_reach main(): the PLAN-PROV stamp it writes (review of #93: the stamp had no test and recorded no argv).

main() is driven end to end with the geometry stubbed out, so this exercises the provenance wiring: the note carries the
input plan's sha256 (not the output's), the argv main() was called with, and the aggregate counts the old prose carried.
"""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parents[1]))
import qc_s1_reach as Q  # noqa: E402
import ft_nudge, placement_obstacles  # noqa: E402,F401  (real imports first: main() imports them from sys.modules)
import tools.die_trial.legal_sites  # noqa: E402,F401

BODY = {"note": "PRIOR-NOTE", "lanes": {}}


def _run(tmp_path, monkeypatch, *flags):
    pin, pout, led = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "led.json"
    pin.write_text(json.dumps(BODY))
    plan = SimpleNamespace(parts={}, types={}, ports={})
    fake_s = SimpleNamespace(Plan=lambda raw, p=None: plan, DIE_PART="die")
    monkeypatch.setitem(sys.modules, "schema", fake_s)
    monkeypatch.setitem(sys.modules, "check", SimpleNamespace(CLOCK_BUF_HALO_UM=1.0))
    monkeypatch.setitem(sys.modules, "die_hop_scan", SimpleNamespace())
    monkeypatch.setattr(Q, "scan", lambda P, H, S, tabs: [("p0", "A", "B", None, 0, 1.0, 0.0, 0.0)])
    monkeypatch.setattr(Q.PROV, "_git", lambda *a, **k: None)           # unversioned scratch copy
    monkeypatch.setattr(sys, "argv", ["pytest-not-the-tool"])           # the fallback must not be what is recorded
    rc = Q.main([str(pin), str(pout), str(led), *flags])
    assert rc == 0
    return pin, pout


def test_main_stamps_the_input_sha_the_argv_and_the_counts(tmp_path, monkeypatch):
    pin, pout = _run(tmp_path, monkeypatch, "--limit", "290")
    head, _, tail = json.loads(pout.read_text())["note"].partition(" <- ")
    assert head.startswith("DIE-QC-97 S1 qc_s1_reach@unknown in=%s " % hashlib.sha256(pin.read_bytes()).hexdigest()[:12])
    assert " n=0 slots=0 limit_um=290.0 added_cycles=0 " in head
    assert "argv=[.../in.json .../out.json .../led.json --limit 290]" in head
    assert "pytest-not-the-tool" not in head
    assert tail == "PRIOR-NOTE"


def _run_with_moves(tmp_path, monkeypatch, nbits, slots):
    """a plan with `slots` type slots each holding `nbits` over-reach last-station bits that CAN be re-sited, so the counts the
    stamp records are nonzero (re review of #93: n= and slots= replaced by 0 stayed green on the all-zero fixture)"""
    import placement_obstacles
    import tools.die_trial.legal_sites as LS
    types = {"T%d" % i: dict(outline_um=[1000.0, 1000.0],
                             ft_slots=[dict(name="s", stations=2, bit_sites_um=[[[0.0, 0.0] for _ in range(nbits)]])])
             for i in range(slots)}
    raw = {"note": "PRIOR-NOTE", "lanes": {"L%d" % i: dict(ports=["P%d" % i]) for i in range(slots)},
           "partition_types": types}
    pin, pout, led = tmp_path / "in.json", tmp_path / "out.json", tmp_path / "led.json"
    pin.write_text(json.dumps(raw))
    plan = SimpleNamespace(parts={"p%d" % i: dict(type="T%d" % i) for i in range(slots)}, types=types,
                           ports={"P%d" % i: dict(src=dict(part="p%d" % i, bus="b")) for i in range(slots)},
                           buses=lambda part: {"b": dict(slot="s")})
    calls = []

    def scan(P, H, S, tabs):
        calls.append(1)
        if len(calls) == 1:                                           # before: every bit is over the limit
            return [("P%d" % i, "p%d" % i, "q", "s", b, 500.0, 0.0, 0.0) for i in range(slots) for b in range(nbits)]
        return [("P0", "p0", "q", "s", 0, 100.0, 0.0, 0.0)]           # after: all in reach
    chains = {"s": [[(0.0, 0.0), (0.0, 100.0)] for _ in range(nbits)]}
    pins = {"s_o": [(0.0, 200.0) for _ in range(nbits)]}

    class Alloc:
        def __init__(self, *a, **k):
            pass

        def reserve_rectangle(self, *a):
            pass

        def allocate(self, c, n, max_radius_um=0):
            return [(float(c[0]), float(c[1]))], None

    monkeypatch.setitem(sys.modules, "schema", SimpleNamespace(Plan=lambda r, p=None: plan, DIE_PART="die"))
    monkeypatch.setitem(sys.modules, "check", SimpleNamespace(CLOCK_BUF_HALO_UM=1.0))
    monkeypatch.setitem(sys.modules, "die_hop_scan", SimpleNamespace(type_tables=lambda P, tn: (pins, chains)))
    monkeypatch.setattr(Q, "scan", scan)
    monkeypatch.setattr(placement_obstacles, "placement_boxes", lambda t: {})
    monkeypatch.setattr(ft_nudge, "clock_points", lambda t: [])
    monkeypatch.setattr(LS, "RowAllocator", Alloc)
    monkeypatch.setattr(Q.PROV, "_git", lambda *a, **k: None)
    assert Q.main([str(pin), str(pout), str(led)]) == 0
    return json.loads(pout.read_text()), json.loads(led.read_text())


def test_the_stamp_records_the_nonzero_counts_it_acted_on(tmp_path, monkeypatch):
    out, led = _run_with_moves(tmp_path, monkeypatch, nbits=3, slots=2)
    assert sum(r["moved"] for r in led["resite"]) == 6 and len(led["resite"]) == 2     # the fixture really moved 3 bits x 2 slots
    head = out["note"].partition(" <- ")[0]
    assert " n=6 slots=2 " in head, head


def test_the_counts_follow_the_work_not_a_constant(tmp_path, monkeypatch):
    out, _ = _run_with_moves(tmp_path, monkeypatch, nbits=1, slots=1)
    assert " n=1 slots=1 " in out["note"].partition(" <- ")[0]


def test_main_stamp_hashes_the_input_not_the_output(tmp_path, monkeypatch):
    pin, pout = _run(tmp_path, monkeypatch)
    note = json.loads(pout.read_text())["note"]
    assert hashlib.sha256(pin.read_bytes()).hexdigest()[:12] in note
    assert hashlib.sha256(pout.read_bytes()).hexdigest()[:12] not in note
