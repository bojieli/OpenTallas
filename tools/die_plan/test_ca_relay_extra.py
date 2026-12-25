"""ca_relay_extra: (a) a relay of an origin type with landing_relay_tx_stages=2 goes 2 -> 4 and a non-tree port into the
relay moves K by -2 (sender/receiver edge re-referenced), tree ports and non-relay ports unchanged;
(b) a plan with no tx/rx stages gives a byte-identical table; (c) a relay-sender cascades to the child region."""
import copy
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ca_relay_extra as CRE  # noqa: E402


def _sidecar():
    ca = dict(
        regions={"R0": dict(parent=None, tree_port=None, origin_part="A"),
                 "R1": dict(parent="R0", tree_port="T1", origin_part="C")},
        parts={"A": dict(region="R0", role="origin", src=None, stages=0),
               "B": dict(region="R0", role="relay", src="A", stages=2),
               "C": dict(region="R1", role="origin", src=None, stages=0),
               "D": dict(region="R1", role="relay", src="C", stages=2)},
        start_ports={"T1": dict(launch_part="B", capture_part="C")},
        ports={"P_AB": dict(K=10, depth=4, sched_lat=12, tree=False),
               "P_BD": dict(K=20, depth=4, sched_lat=22, tree=False),
               "P_AC": dict(K=30, depth=4, sched_lat=32, tree=False),
               "T1": dict(K=5, depth=4, sched_lat=6, tree=True)})
    rows = [dict(port="P_AB", src="A", dst="B"), dict(port="P_BD", src="B", dst="D"),
            dict(port="P_AC", src="A", dst="C"), dict(port="T1", src="B", dst="C")]
    return dict(count_aligned=ca, ports=rows)


def _plan(tx=0):
    types = {"tA": ({"landing_relay_tx_stages": tx} if tx else {}), "tB": {}, "tC": {}, "tD": {}}
    return dict(partition_types=types, partitions=[dict(name=n, type="t" + n) for n in "ABCD"])


def test_tx_stages_restage_and_rereference():
    sc, rep = CRE.rederive(_sidecar(), _plan(tx=2))
    ca = sc["count_aligned"]
    assert ca["parts"]["B"]["stages"] == 4                      # QC N4.6c form: relay 2 -> 2 + tx
    assert ca["parts"]["D"]["stages"] == 2                      # origin type tC declares nothing
    assert ca["ports"]["P_AB"]["K"] == 8                        # A -> B: N(B) +2 => K -2
    assert ca["ports"]["P_BD"]["K"] == 20                       # B (+2) -> D (+2, cascaded via tree sender B): equal shift, unchanged
    assert ca["ports"]["T1"]["K"] == 5                          # tree port never changes


def test_cascade_through_relay_sender():
    sc, rep = CRE.rederive(_sidecar(), _plan(tx=2))
    # tree sender B shifts by +2 => origin C and relay D shift by +2 as well
    assert rep["ports_changed"] == 2
    ca = sc["count_aligned"]
    assert ca["ports"]["P_AC"]["K"] == 28                       # A -> C: dN(C) = +2


def test_no_tx_stages_identical_table():
    s0 = _sidecar()
    sc, rep = CRE.rederive(s0, _plan(tx=0))
    assert sc == s0 and rep["ports_changed"] == 0 and not rep["parts_changed"]


def test_cli_writes_new_file_and_identical_bytes_when_unchanged():
    d = Path(tempfile.mkdtemp())
    (d / "s.json").write_text(json.dumps(_sidecar(), indent=1) + "\n")
    (d / "p.json").write_text(json.dumps(_plan(0)))
    assert CRE.main([str(d / "s.json"), str(d / "p.json"), str(d / "o.json")]) == 0
    assert (d / "o.json").read_bytes() == (d / "s.json").read_bytes()
    assert CRE.main([str(d / "s.json"), str(d / "p.json"), str(d / "s.json")]) == 2
