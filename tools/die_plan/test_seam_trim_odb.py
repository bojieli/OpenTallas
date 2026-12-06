"""seam_trim_odb: the open-terminals case (the ETILE DEF round trip: 231,091 instances, 32,000 kept supply, 398,182 terminals open) must fail, not pass."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import seam_trim_odb as S


def test_open_supply_terminals_after_roundtrip_are_an_error():
    err = S.check_supply(dict(supply_iterms=462182, instances=231091), dict(supply_iterms=64000, instances=231091))
    assert err and "398182 open" in err and "LOST" in err


def test_equal_supply_counts_pass():
    assert S.check_supply(dict(supply_iterms=462182, instances=231091), dict(supply_iterms=462182, instances=231091)) is None


def test_lost_global_connect_rules_are_an_error_even_with_equal_iterms():
    # the ETILE case: 5_2_route has 32,000 instances all connected; the 2 rules are what the later fill/tap cells need
    err = S.check_supply(dict(supply_iterms=64000, instances=32000, rules=2), dict(supply_iterms=64000, instances=32000, rules=0))
    assert err and "RULES LOST" in err and "2 before, 0 after" in err
    assert S.check_supply(dict(supply_iterms=64000, instances=32000, rules=2), dict(supply_iterms=64000, instances=32000, rules=2)) is None


class It:
    def __init__(s, sig, net): s.sig, s.net = sig, net
    def getSigType(s): return s.sig
    def getNet(s): return s.net


class Inst:
    def __init__(s, its): s.its = its
    def getITerms(s): return s.its


class Blk:
    def __init__(s, insts): s.insts = insts
    def getInsts(s): return s.insts
    def getGlobalConnects(s): return []


def test_census_counts_only_connected_supply_iterms():
    b = Blk([Inst([It("POWER", "VDD"), It("GROUND", None), It("SIGNAL", "n1")]), Inst([It("GROUND", "VSS")])])
    assert S.census(b)['supply_iterms'] == 2 and S.census(b)['instances'] == 2
