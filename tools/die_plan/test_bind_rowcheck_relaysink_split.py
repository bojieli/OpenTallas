"""RELAYSINK-SPLIT-1225: RELAYSINK sees the leaves as bind does, after asbuilt.core_splits, and knows the bind's native stations."""
import bind_rowcheck as RC

SPLIT = {"from": "pc_head", "pcc": "pcc", "pcf": "pcf", "face": {"port": "fx", "width": 2},
         "split": {"i_grp": {"pcc": [0, 1], "pcf": [2], "pcc_port": "i_grp_c", "pcf_port": "i_grp_f"}},
         "shared": {"en": None}, "view_drop": ["ck2"]}
AB = {"top": "top", "core_splits": [SPLIT, dict(SPLIT, **{"from": "pc"})], "substitute_inst": [{"inst": "g_kvpc_0", "module": "pc_head"}],
      "map": {"parts": {"g_kvpc_1": ["pc_W", "kvpc1"]}}, "internal_stations_types": ["v4"]}


def yjs():
    leaf = lambda m: dict(type=m, connections={p: [1] for p in ("i_grp", "en", "ck2", "o")})
    return {"modules": {"top": {"cells": {"g_kvpc_0": leaf("pc_h"), "g_kvpc_1": leaf("pc"), "x_other": leaf("rly")}},
                        "pc": {"attributes": {"blackbox": 1}}, "pc_h": {"attributes": {"blackbox": 1}}, "rly": {"attributes": {"blackbox": 1}}}}


def plan(rows, tn="pc3"):
    return {"partition_types": {tn: {"relay_depth": [dict(side="sink", D=1, **r) for r in rows],
                                     "buses": [{"dir": "out", "name": "o_vo", "width": 8}],
                                     "internal_stations": [{"conn": "bus:o_vo", "regs_um": [[1, 1], [2, 2]]}]}}}


def run(rows, ab=AB, tn="pc3"):
    return RC.check_relaysink(plan(rows, tn), ab, yjs())


def test_split_ports_pass():
    assert run([dict(inst=i, port=p) for i, p in (("kvpc_0", "i_grp_c"), ("kvpc_0_f", "i_grp_f"), ("kvpc1", "i_grp_c"), ("kvpc1_f", "i_grp_f"),
                                                  ("kvpc1_f", "en"), ("kvpc1", "en"), ("kvpc1", "o"), ("other", "o"))]) == []


def test_red_controls():
    for inst, port in (("kvpc1", "i_grp_x"),        # a port neither before nor after the split
                       ("kvpc1", "i_grp"),          # the split bus itself is gone
                       ("kvpc1", "i_grp_f"), ("kvpc1_f", "i_grp_c"), ("kvpc1_f", "o"),      # the wrong half
                       ("kvpc1", "ck2"),            # view_drop: the emitted instance leaves it out
                       ("other_f", "i_grp_f")):     # a leaf that is not split has no second half
        out = run([dict(inst=inst, port=port)])
        assert out and out[0].startswith("FAIL RELAYSINK"), (inst, port)
    ab = {k: v for k, v in AB.items() if k != "core_splits"}
    assert run([dict(inst="kvpc1", port="i_grp_c")], ab)[0].startswith("FAIL RELAYSINK")


def test_native_station_row():
    ok = dict(inst="ist_o_vo_1", port="d", bits=[4, 7])
    assert run([ok], tn="v4") == []
    for bad, tn in ((dict(ok, inst="ist_o_vo_2"), "v4"), (dict(ok, inst="ist_o_vx_1"), "v4"), (dict(ok, bits=[4, 8]), "v4"),
                    (dict(ok, port="q"), "v4"), (ok, "pc3")):       # index, bus, bits, pin, type without stations
        assert run([bad], tn=tn)[0].startswith("FAIL RELAYSINK"), bad
