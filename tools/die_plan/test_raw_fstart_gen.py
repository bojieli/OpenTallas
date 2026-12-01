"""C-RAWFSTART-GENBASE (KV-LANDREACH 11-29): raw_fstart_gen.fold_back rebases a generated branch that gen_type based on an
existing branch's generated Q (cland_raw_<br>_<i>) onto that branch's original base: same relay count from the original
chain node (0 added cycles), every stage original an original chain node, the existing branch's sites copied in front."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import raw_fstart_gen as R  # noqa: E402


def st(o, x):
    return dict(original=o, xy_um=[float(x), 0.0])


O = dict(name="o", base="rst_rl_49", consumers=["origin"], stages=[st(f"rst_rl_{50 + i}", 10 * i) for i in range(6)])


def depth_from_original(b, existing):
    """relays between the first original chain node and the consumer (the release cycle)"""
    m = R.GEN.match(b["base"])
    if m and m.group(1) in existing:
        return int(m.group(2)) + 1 + len(b["stages"]) + depth_from_original(dict(existing[m.group(1)], stages=[]), existing)
    return len(b["stages"])


def test_fold_keeps_relay_count_and_maps_originals():
    gen = dict(name="fs_x", base="cland_raw_o_2", consumers=["fstart:x"],
               stages=[st("cland_raw_o_3", 100), st("cland_raw_o_4", 200), st("cland_raw_o_5", 300)])
    ex = {"o": O}
    f = R.fold_back(gen, ex)
    assert f["base"] == "rst_rl_49" and len(f["stages"]) == depth_from_original(gen, ex) == len(O["stages"]) == 6
    assert [s["original"] for s in f["stages"]] == [f"rst_rl_{50 + i}" for i in range(6)]       # == branch o's chain
    assert [s["xy_um"][0] for s in f["stages"]] == [0, 10, 20, 100, 200, 300]                    # o's sites 0..2, then its own
    assert gen["base"] == "cland_raw_o_2" and len(gen["stages"]) == 3                             # input not mutated
    assert not any(R.GEN.match(x) for x in [f["base"]] + [s["original"] for s in f["stages"]])


def test_fold_through_two_generated_levels():
    b2 = dict(name="b2", base="cland_raw_o_1", consumers=["fstart:y"], stages=[st("cland_raw_o_2", 50), st("cland_raw_o_3", 60)])
    ex = {"o": O, "b2": b2}
    gen = dict(name="fs_z", base="cland_raw_b2_0", consumers=["fstart:z"], stages=[st("cland_raw_b2_1", 70)])
    f = R.fold_back(gen, ex)
    assert f["base"] == "rst_rl_49" and len(f["stages"]) == 4                                    # o_0, o_1 | b2_0 | b2_1 copy
    assert [s["original"] for s in f["stages"]] == ["rst_rl_50", "rst_rl_51", "rst_rl_52", "rst_rl_53"]


def test_original_based_branch_untouched():
    gen = dict(name="fs_w", base="rst_rl_49", consumers=["fstart:w"], stages=[st("rst_rl_50", 5)])
    assert R.fold_back(gen, {"o": O}) == gen
