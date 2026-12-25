"""KV-LAG: declared head front-rank lag (kv_rank_lag), its consumers (kv_head_kst d_qk/hxk) and the lag-consumer bench."""
import json
import os
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import kv_rank_lag  # noqa: E402
import kv_rank_lag_check as CHK  # noqa: E402
import kv_head_kst as KST  # noqa: E402


def table(tmp, ea, ec, odd=0):
    p = tmp / f"t_{ea}_{ec}.json"
    p.write_text(json.dumps({"schema": kv_rank_lag.SCHEMA, "columns": {"ea": {"net_rank": ea}, "ec": {"net_rank": ec}, "odd": {"net_rank": odd}}}))
    return p


def test_derive_max_and_pad(tmp_path):
    d = kv_rank_lag.load(table(tmp_path, 4, 1))
    assert d["R"] == 4 and d["pad"] == {"ea": 0, "ec": 3, "odd": 4}


@pytest.mark.parametrize("bad", [-1, 1.5, True, "1"])
def test_bad_rank_refused(bad):
    with pytest.raises(ValueError):
        kv_rank_lag.derive({"columns": {"ea": {"net_rank": bad}}})


def test_schema_and_empty_refused(tmp_path):
    p = tmp_path / "x.json"
    p.write_text(json.dumps({"schema": "nope", "columns": {"ea": {"net_rank": 1}}}))
    with pytest.raises(ValueError):
        kv_rank_lag.load(p)
    with pytest.raises(ValueError):
        kv_rank_lag.derive({"columns": {}})


def test_consumers_follow_table(tmp_path, monkeypatch):
    monkeypatch.delenv(KST.RANK_FLAG, raising=False)
    monkeypatch.delenv(KST.FLAG, raising=False)
    assert KST.d_qk(3) == 3 and KST.hxk(13) == 13               # default: byte-identical
    monkeypatch.setenv(KST.RANK_FLAG, str(table(tmp_path, 3, 0)))
    monkeypatch.setenv(KST.FLAG, "2")
    assert KST.d_qk(3) == 8 and KST.hxk(13) == 18


def fake(tmp, name, d_qk, boot, prog):
    d = tmp / name / "cmp_mu833"
    d.mkdir(parents=True)
    (d / "report.json").write_text(json.dumps(dict(
        profile=dict(d_qk=d_qk, attn_service_pad=160, v_rl=231, d_rl=212, qk_age=37, f_dly=1),
        mu_frame=dict(T=1, first_starts=[0, 2047], user_tok_s=[1.0]), boot_bundle_sha256=boot, programme_sha256=prog)))
    return tmp / name


def test_bench_passes_and_negative_control(tmp_path):
    t = table(tmp_path, 1, 0)
    base = fake(tmp_path, "base", 3, "a", "p")
    good = fake(tmp_path, "good", 4, "b", "q")
    (good / "compile.env").write_text(f'OT_KV_RANK_DECLARED="{t.resolve()}"\n')
    bad, _ = CHK.check(t, base, good)
    assert bad == []
    stale = fake(tmp_path, "stale", 3, "a", "p")                 # a missed consumer: nothing recompiled
    (stale / "compile.env").write_text("")
    bad, _ = CHK.check(t, base, stale)
    assert len(bad) == 3 and any("D_QK" in b for b in bad) and any("byte-identical" in b for b in bad)
    nl = tmp_path / "die.v"
    nl.write_text(".HXK(15)\n.HXK(15)\n")
    bad, _ = CHK.check(t, base, good, nl, 15)                     # hardened ECTL parameter not rebuilt
    assert any("HXK consumer" in b for b in bad)


def test_zero_rank_must_be_identical(tmp_path):
    t = table(tmp_path, 0, 0)
    base = fake(tmp_path, "base", 3, "a", "p")
    other = fake(tmp_path, "other", 3, "b", "p")
    (other / "compile.env").write_text("")
    bad, _ = CHK.check(t, base, other)
    assert any("R = 0" in b for b in bad)


def test_rank_edges_from_the_asbuilt_die(monkeypatch):
    """KV-LAG: no table; run_mu833.sh exports OT_KV_RANK_EDGES = ECTL HXK - 13 - KST read from the bound netlist"""
    monkeypatch.delenv(KST.RANK_FLAG, raising=False)
    monkeypatch.delenv(KST.FLAG, raising=False)
    monkeypatch.setenv("OT_KV_RANK_EDGES", "4")
    assert KST.d_qk(3) == 7 and KST.hxk(13) == 17
    monkeypatch.setenv("OT_KV_RANK_EDGES", "-1")
    with pytest.raises(ValueError):
        KST.rank_lag()
