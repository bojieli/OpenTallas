"""KV-CAL2-I: the cross-die link / dependency check of the KV boot image against the compute-die calendar."""
import shutil
from pathlib import Path

import pytest

from tools.qwen_static_schedule import mu_calendar as M
from tools.qwen_static_schedule import mu_kv_link_check as C
from tools.qwen_static_schedule import mu_qc_cal as Q

OLD = Q.IMAGE                                                            # results/rtl/kv_img_mu833_1203_vreq


@pytest.fixture(autouse=True)
def _restore():
    keep = dict(M.KV_PHASE), M.KV_ATT_END, M.KV_LINK
    yield
    M.KV_PHASE.clear()
    M.KV_PHASE.update(keep[0])
    M.KV_ATT_END, M.KV_LINK = keep[1], keep[2]


def _old():
    return C.load(OLD, Q.OUT / "dv", Q.INPUTS / "pair_calendar.json", Q.INPUTS / "kv_bench_starts.txt")


def _words(path, words):
    path.write_text("".join(f"{w:016x}\n" for w in words))


@pytest.fixture(scope="module")
def successor(tmp_path_factory):
    """the successor image bundle (KV-CAL-B candidate_link calendar + the image words its frame needs), written to tmp"""
    keep = dict(M.KV_PHASE), M.KV_ATT_END
    d = Q.load()
    cal, d2 = Q.successor(d)
    M.KV_PHASE.update(keep[0])
    M.KV_ATT_END = keep[1]
    p = tmp_path_factory.mktemp("succ") / "img"
    (p / "link").mkdir(parents=True)
    for n in ("d2d_cal_image.svh", "price.json"):
        shutil.copyfile(OLD / n, p / n)
    base = C._hex(OLD / "target1.hex")[:M.KV_LP_GAP0] + [M.KV_LP_SEAL]
    _words(p / "target1.hex", M.kv_layer_image_mu(base, d2["gaps"]))
    own = list(d2["own"])
    own[1] += 2                                                          # the c32 guard lead of the bound die
    _words(p / "target3.hex", own)
    shutil.copyfile(Q.INPUTS / "pair_calendar.json", p / "link/pair_calendar.json")
    shutil.copytree(Q.OUT / "candidate_link", p / "link/dv")
    H = cal["H"]
    two = sorted((s + k * H, u, i + k * len(ss)) for u, ss in d2["starts"].items() for i, s in enumerate(ss) for k in (0, 1))
    (p / "link/kv_bench_starts.txt").write_text("".join(f"{s} {u} {i}\n" for s, u, i in two))
    return p


def _mutant(successor, tmp_path, name, index, f):
    d = tmp_path / "m"
    shutil.copytree(successor, d)
    w = C._hex(d / name)
    w[index] = f(w[index])
    _words(d / name, w)
    return C.check(C.load(d, d / "link/dv", d / "link/pair_calendar.json", d / "link/kv_bench_starts.txt"))[0]


def test_old_image_of_record_fails_with_the_named_findings():
    fails, rec = C.check(_old())
    assert rec["o_proj_command"] == 2199 and rec["result_visible"] == 2738
    assert any(f.startswith("[causality] o_proj issues at layer edge 2199, before the KV RESULT is visible at 2738")
               for f in fails), fails
    assert any(f.startswith("[unit] stream unit double booked: user 0 L35.residual") and "user 1 L0.rmsnorm1" in f
               for f in fails), fails
    assert any(f.startswith("[link-slot] compute attention command") for f in fails), fails
    assert C.main(["--image", str(OLD), "--cal", str(Q.OUT / "dv"), "--pair", str(Q.INPUTS / "pair_calendar.json"),
                   "--starts", str(Q.INPUTS / "kv_bench_starts.txt")]) == 1


def test_successor_passes(successor):
    assert C.main(["--image", str(successor)]) == 0
    fails, rec = C.check(C.load(successor, successor / "link/dv", successor / "link/pair_calendar.json",
                                successor / "link/kv_bench_starts.txt"))
    assert fails == []
    assert (rec["H"], rec["stage_instances"], rec["gap_words_equal"], rec["ownership"][1]) == (1467195, 288, 144, 296889)
    assert rec["o_proj_min_margin"] == dict(edges=39, issue=2777, visible=2738)


def test_one_gap_word_shifted_fails(successor, tmp_path):
    fails = _mutant(successor, tmp_path, "target1.hex", M.KV_LP_GAP0 + 36 + 6, lambda w: w + 8)
    assert any(f.startswith("[stage] KV GAP words differ") and "(368, 1, 7," in f for f in fails), fails


def test_ownership_bit_flipped_fails(successor, tmp_path):
    fails = _mutant(successor, tmp_path, "target3.hex", 2, lambda w: w ^ 4)
    assert any(f.startswith("[ownership] target3 deadline") for f in fails), fails


def test_old_calendar_against_the_successor_image_fails(successor):
    fails = C.check(C.load(successor, Q.OUT / "dv", Q.INPUTS / "pair_calendar.json", successor / "link/kv_bench_starts.txt"))[0]
    assert any(f.startswith("[causality]") for f in fails), fails


def test_filler_start_moved_onto_the_latency_user_fails(successor, tmp_path):
    """compute-side mutant: the first stage-2 leaf run of user 1 played one stage-frame later"""
    d = tmp_path / "m"
    shutil.copytree(successor, d)
    rom = C._hex(d / "link/dv/leaf_rom.memh")
    i = next(i for i, w in enumerate(rom) if i and (w >> 41) & 3 == 1 and (w >> 43) & 63 == 2)
    rom[i] += 3000 << 19
    (d / "link/dv/leaf_rom.memh").write_text("".join(f"{w:018x}\n" for w in rom))
    fails = C.check(C.load(d, d / "link/dv", d / "link/pair_calendar.json", d / "link/kv_bench_starts.txt"))[0]
    assert any(f.startswith("[stage]") or f.startswith("[unit]") for f in fails), fails
