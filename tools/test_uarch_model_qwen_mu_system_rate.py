"""KV-COSIM-M: a compiled Qwen ROM multi-user frame is not a system rate until a compute + KV pair co-simulation of the
same image verifies the filler-user path."""
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "tools"), str(ROOT / "src")]

import uarch_model as U  # noqa: E402

IMAGE = "results/rtl/kv_img_mu833_1203_f5link"
RECORD = json.loads((ROOT / IMAGE / "price.json").read_text())


def price(tmp_path, verdict=None):
    path = tmp_path / "verdict.json"
    if verdict is not None:
        path.write_text(json.dumps(verdict))
    return U.qwen_kv_mu_frame_price(cosim_record=str(path))


def verdict(**kw):
    return dict(dict(filler_path_verified=True, multi_user_verdict="PASS", image=IMAGE), **kw)


def check_unverified(r):
    assert r["multi_user_status"].startswith("COMPILED-ONLY: ")
    assert r["system_users_tok_s"] == [r["compiled_users_tok_s"][0], 0.0, 0.0, 0.0]
    assert r["system_aggregate_tok_s"] == r["compiled_users_tok_s"][0]
    assert r["system_aggregate_tok_s"] < r["compiled_aggregate_tok_s"]


def test_no_cosim_record_counts_the_latency_user_only(tmp_path):
    r = price(tmp_path)
    check_unverified(r)
    assert "missing" in r["multi_user_status"]
    assert r["compiled_aggregate_tok_s"] == pytest.approx(RECORD["tok_s"]["aggregate"], abs=0.1)
    assert r["compiled_users_tok_s"][0] == pytest.approx(RECORD["tok_s"]["latency_user"], abs=0.05)
    assert r["compiled_users_tok_s"][1:] == pytest.approx([RECORD["tok_s"]["filler_each"]] * 3, abs=0.05)
    assert r["system_aggregate_tok_s"] == pytest.approx(RECORD["tok_s"]["latency_user"], abs=0.05)
    assert r["grade"] == RECORD["grade"]
    assert r["single_user_token_cycles"] == RECORD["frame"]["T_latency_user"]


def test_period_flag_is_data_from_the_image(tmp_path):
    r = price(tmp_path)
    svh = (ROOT / IMAGE / "d2d_cal_image.svh").read_text()
    assert f"D2D_TOKEN_PERIOD = {r['d2d_token_period_edges']};" in svh
    assert r["period_reconciled"] is (r["d2d_token_period_edges"] == r["single_user_token_cycles"])


@pytest.mark.parametrize("image", [IMAGE, IMAGE + "/", str(ROOT / IMAGE)])
def test_pass_verdict_for_the_same_image_counts_the_fillers(tmp_path, image):
    r = price(tmp_path, verdict(image=image))
    assert r["multi_user_status"].startswith("VERIFIED: ")
    assert r["system_users_tok_s"] == r["compiled_users_tok_s"]
    assert r["system_aggregate_tok_s"] == r["compiled_aggregate_tok_s"]


@pytest.mark.parametrize("change", [
    dict(image="results/rtl/kv_img_mu833_1203_vreq"),
    dict(image=None),
    dict(multi_user_verdict="COMPILED-ONLY"),
    dict(filler_path_verified=False),
    dict(filler_path_verified="true"),
])
def test_other_image_or_failed_verdict_is_not_counted(tmp_path, change):
    check_unverified(price(tmp_path, verdict(**change)))


@pytest.mark.parametrize("v", [None, verdict()])
def test_no_ambiguous_rate_keys(tmp_path, v):
    r = price(tmp_path, v)
    assert not {"aggregate_tok_s", "users_tok_s"} & set(r)
