"""Exercise the r17 consumer and fail-closed wide-child overlay."""

import json
from pathlib import Path
import re
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kvc_wide_parent as kvc  # noqa: E402


ROOT = kvc.PV_SOURCE.parents[3]
HUB_FIXTURE = """wire [15:0] w_kvs_ctl_dcfg_age_pv;
wire [15:0] d3_kvs_ctl_dcfg_age_pv;
wire [15:0] d44_kvs_ctl_dcfg_age_pv;
wire [108:0] w_kvs_ctl_o_attn;
wire [108:0] d4_kvs_ctl_o_attn;
ot_dp_dly #(.W(16), .D(3)) u_d3_kvs_ctl_dcfg_age_pv ();
ot_dp_dly #(.W(16), .D(44)) u_d44_kvs_ctl_dcfg_age_pv ();
ot_dp_dly #(.W(109), .D(4)) u_d4_kvs_ctl_o_attn ();
qkd_kvs_attn_fl u_kvs_attn (.i_ctl(d4_kvs_ctl_o_attn[108:0]));
ot_qwen_tp8_pv_wide_ctl_tbf #(.END_FLOOR(1), .FIRST_INPUT_AGE(127)) north
    (.cfg_fia(d3_kvs_ctl_dcfg_age_pv[15:8]));
ot_qwen_tp8_pv_wide_ctl_tbf #(.END_FLOOR(1), .FIRST_INPUT_AGE(127)) south
    (.cfg_fia(d44_kvs_ctl_dcfg_age_pv[7:0]));
"""


def test_append_only_child_packing():
    text = kvc.widen(kvc.HUB, HUB_FIXTURE)
    for d in [3, 44]:
        assert f".W(18), .D({d})) u_d{d}_kvs_ctl_dcfg_age_pv" in text
    assert ".W(110), .D(4)) u_d4_kvs_ctl_o_attn" in text
    assert text.count(".FIRST_INPUT_AGE(511)") == 2
    slices = re.findall(
        r"\.cfg_fia\(\{d(\d+)_kvs_ctl_dcfg_age_pv\[(\d+)\], d\1_kvs_ctl_dcfg_age_pv\[(\d+):(\d+)\]\}\)", text
    )
    assert len(slices) == 2
    for north in range(512):
        south = (139 * north + 211) % 512
        packed = ((north >> 8) << 17) | ((south >> 8) << 16) | ((north & 255) << 8) | (south & 255)
        for depth, msb, hi, lo in slices:
            assert int(hi) - int(lo) == 7
            decoded = (((packed >> int(msb)) & 1) << 8) | ((packed >> int(lo)) & 255)
            assert decoded == {"3": north, "44": south}[depth]
    with pytest.raises(ValueError):
        kvc.widen(kvc.HUB, text)


def test_private_overlay(tmp_path, monkeypatch):
    parent = tmp_path / "parent"
    parent.mkdir()
    child = tmp_path / "child"
    child.mkdir()
    out = tmp_path / "overlay"
    (parent / kvc.HUB).write_text(HUB_FIXTURE)
    for name, path in [(kvc.FACE, "lib/face_land"), (kvc.ATTN, "qwen_sys/kv_bootage_20261019")]:
        (parent / name).write_bytes((ROOT / "rtl" / path / name).read_bytes())
    (parent / kvc.NARROW).write_text("legacy")
    producer = child / "leaf.sv"
    producer.write_text("known packing")
    monkeypatch.setattr(
        kvc,
        "PARENT",
        dict(kvc.PARENT, **{n: kvc.digest((parent / n).read_bytes()) for n in [kvc.HUB, kvc.NARROW]}),
    )
    monkeypatch.setattr(kvc, "CHILD", {producer.name: kvc.digest(producer.read_bytes())})
    kvc.generate(parent, child, out)
    receipt = json.loads((out / "wide_parent.json").read_text())
    assert receipt["remove"] == [kvc.NARROW]
    assert len(receipt["replacements_sha256"]) == 4
    assert (out / kvc.PV).read_bytes() == kvc.PV_SOURCE.read_bytes()
    assert (parent / kvc.HUB).read_text() == HUB_FIXTURE
    assert ".W(110), .LAT(1)" in (out / kvc.FACE).read_text()
    attn = (out / kvc.ATTN).read_text()
    for fragment in (
        "{i_ctl[109], i_ctl[31:24]}",
        "c_dr=cfg_q[16:8]",
        "c_fd=cfg_q[24:17]",
        "c_dq=cfg_q[7:0]",
        ".D_RL(511)",
        "c_dr>9'(D_RL)",
        "i_ctl[108:91]",
    ):
        assert fragment in attn
    with pytest.raises(FileExistsError):
        kvc.generate(parent, child, out)
    for f in (producer, parent / kvc.HUB):
        original = f.read_bytes()
        f.write_bytes(original + b"changed")
        with pytest.raises(ValueError, match="unrecognized"):
            kvc.generate(parent, child, tmp_path / "bad")
        assert not (tmp_path / "bad").exists()
        f.write_bytes(original)
