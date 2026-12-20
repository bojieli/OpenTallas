"""Tests for apply_p17_landing_table_rows.py (KV-PV-REBUILD P17): every guard has a test that goes red when the guard is removed."""
import copy
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parent / "apply_p17_landing_table_rows.py"
sys.path.insert(0, str(TOOL.parent))
import apply_p17_landing_table_rows as T  # noqa: E402

A_IN, B_IN, A_OUT, B_OUT = "i_vport_W_N_vo_d2", "i_vport_W_N_vo_d2_s2", "o_vport_W_N_vo", "o_vport_W_N_vo_s2"


def table():
    band = {"instance": "u_cland_" + A_IN, "width": 671, "ring_width": 704, "rect_um": [1, 2, 3, 4]}
    return {
        "schema": "x", "crossings": 10, "bits": 99,
        "ports": [{"port": "L1_0", "lane": "L1", "width": 8},
                  {"port": "L2393_0", "lane": "L2393", "width": 671, "added_cycles": 3, "src": "pv_S_2", "dst": "pv_S_3"},
                  {"port": "L9_0", "lane": "L9", "width": 4}],
        "count_aligned": {"root_settle_cycles": 796, "ports": {"L1_0": {"K": 1}, "L2393_0": {"K": 17, "depth": 4}}},
        "collector": {"types": {
            "kv3_pv_v3": {"mask": {"inputs": ["a", A_IN, "z"]},
                          "local_sources": [{"name": "a"}, {"name": A_IN, "ready": "landing_ready_" + A_IN, "band": {"instance": "u_cland_" + A_IN}}],
                          "bands": {A_IN: band},
                          "bus_geometry": {A_IN: {"name": A_IN, "face": "S", "window_um": [2119.8, 2169.6], "width": 671}}},
            "kv3_pv_v2": {"mask": {"outputs": ["q", A_OUT]},
                          "bus_geometry": {A_OUT: {"name": A_OUT, "face": "N", "window_um": [2119.8, 2169.6], "width": 671}}},
            "kv3_pv_other": {"mask": {"inputs": ["k"]}}}},
    }


def ser(o):
    return (json.dumps(o, separators=(",", ":")) + "\n").encode()


def run(tmp, d, *extra, raw=None, expect=None, out_name="out.json"):
    src = tmp / "in.json"
    data = ser(d) if raw is None else raw
    src.write_bytes(data)
    out = tmp / out_name
    sha = hashlib.sha256(data).hexdigest() if expect is None else expect
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(out), "--expect-sha", sha, *extra],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    return rc, out, src


def test_split_changes_exactly_the_listed_rows():
    d = table()
    o, changed = T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")
    assert d == table(), "input must not be mutated"
    ps = {r["port"]: r for r in o["ports"]}
    assert ps["L2393_0"]["width"] == 415 and ps["L2858_0"]["width"] == 256 and ps["L2858_0"]["lane"] == "L2858"
    assert [r["port"] for r in o["ports"]] == ["L1_0", "L2393_0", "L2858_0", "L9_0"]
    assert o["count_aligned"]["ports"]["L2858_0"] == d["count_aligned"]["ports"]["L2393_0"]
    assert o["crossings"] == 11 and o["bits"] == 99
    v3, v2 = o["collector"]["types"]["kv3_pv_v3"], o["collector"]["types"]["kv3_pv_v2"]
    assert v3["mask"]["inputs"] == ["a", A_IN, B_IN, "z"] and v2["mask"]["outputs"] == ["q", A_OUT, B_OUT]
    assert [e["name"] for e in v3["local_sources"]] == ["a", A_IN, B_IN]
    assert v3["local_sources"][2]["ready"] == "landing_ready_" + B_IN and v3["bands"][B_IN]["instance"] == "u_cland_" + B_IN
    assert v3["bands"][A_IN]["ring_width"] == 448 and v3["bands"][B_IN]["ring_width"] == 320
    ga, gb = v3["bus_geometry"][A_IN], v3["bus_geometry"][B_IN]
    assert ga["window_um"][1] == gb["window_um"][0] and ga["width"] == 415 and gb["width"] == 256
    assert o["collector"]["types"]["kv3_pv_other"] == d["collector"]["types"]["kv3_pv_other"]
    assert all(c.startswith(("/ports", "/crossings", "/count_aligned/ports/L2858_0", "/collector/types/kv3_pv_v")) for c in changed)


def test_refuses_wrong_width():
    d = table()
    d["ports"][1]["width"] = 670
    with pytest.raises(T.Refuse, match="expected 671"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_refuses_existing_new_port_and_lane():
    d = table()
    d["ports"].append({"port": "L2858_0", "lane": "L2858", "width": 1})
    with pytest.raises(T.Refuse, match="new port L2858_0 already"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")
    d = table()
    d["ports"].append({"port": "L2858_1", "lane": "L2858", "width": 1})   # the lane exists under another port
    with pytest.raises(T.Refuse, match="lane L2858"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_refuses_duplicate_or_missing_port_row():
    d = table()
    d["ports"].append(copy.deepcopy(d["ports"][1]))
    with pytest.raises(T.Refuse, match="2 rows"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_refuses_missing_collector_row():
    d = table()
    del d["collector"]["types"]["kv3_pv_v3"]["bands"][A_IN]
    with pytest.raises(T.Refuse, match="collector row missing"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_refuses_mask_or_geometry_already_listing_the_new_bus_and_missing_count_aligned():
    args = ("L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")
    d = table()
    d["collector"]["types"]["kv3_pv_v3"]["mask"]["inputs"].append(B_IN)
    with pytest.raises(T.Refuse, match="mask already"):
        T.split_table(d, *args)
    d = table()
    d["collector"]["types"]["kv3_pv_v2"]["bus_geometry"][B_OUT] = {}
    with pytest.raises(T.Refuse, match="bus_geometry already"):
        T.split_table(d, *args)
    d = table()
    del d["count_aligned"]["ports"]["L2393_0"]
    with pytest.raises(T.Refuse, match="count_aligned.ports has no"):
        T.split_table(d, *args)


def test_cli_end_to_end_and_receipt(tmp_path):
    rc, out, src = run(tmp_path, table())
    assert rc == 0
    r = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert r["input"]["sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert r["output"]["sha256"] == hashlib.sha256(out.read_bytes()).hexdigest() and r["output"]["bytes"] == out.stat().st_size
    assert ser(json.loads(out.read_bytes())) == out.read_bytes()


def test_cli_refuses_wrong_expect_sha(tmp_path):
    rc, out, _ = run(tmp_path, table(), expect="0" * 64)
    assert rc == 2 and not out.exists()


def test_cli_refuses_non_canonical_input(tmp_path):
    rc, out, _ = run(tmp_path, table(), raw=json.dumps(table(), indent=1).encode())
    assert rc == 2 and not out.exists()


def test_cli_refuses_existing_out(tmp_path):
    (tmp_path / "out.json").write_text("{}")
    rc, out, _ = run(tmp_path, table())
    assert rc == 2 and out.read_text() == "{}"


def test_cli_refuses_symlinked_directory_on_write_path(tmp_path):
    real = tmp_path / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    src = tmp_path / "in.json"
    src.write_bytes(ser(table()))
    out = tmp_path / "link" / "out.json"
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(out), "--expect-sha", hashlib.sha256(src.read_bytes()).hexdigest()],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    assert rc == 2 and not (real / "out.json").exists()


def test_cli_refuses_out_equal_to_input(tmp_path):
    src = tmp_path / "in.json"
    src.write_bytes(ser(table()))
    before = src.read_bytes()
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(src), "--expect-sha", hashlib.sha256(before).hexdigest()],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    assert rc == 2 and src.read_bytes() == before     # OUT == IN exists, so the no-overwrite guard stops it


def test_postcondition_diff_guard_catches_a_stray_change(monkeypatch):
    d = table()      # a bug that also edits a row outside the allowed set (here: top-level "schema")
    orig = T.copy.deepcopy

    def sneaky(o):
        c = orig(o)
        if isinstance(c, dict) and "schema" in c:
            c["schema"] = "tampered"
        return c
    monkeypatch.setattr(T.copy, "deepcopy", sneaky)
    with pytest.raises(T.Refuse, match="outside the allowed rows"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_refuses_duplicate_collector_local_source():
    d = table()
    d["collector"]["types"]["kv3_pv_v3"]["local_sources"].append({"name": A_IN})
    with pytest.raises(T.Refuse, match="local_sources"):
        T.split_table(d, "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")


def test_cli_refuses_missing_output_directory(tmp_path):
    src = tmp_path / "in.json"
    src.write_bytes(ser(table()))
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(tmp_path / "nodir" / "o.json"),
                          "--expect-sha", hashlib.sha256(src.read_bytes()).hexdigest()],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    assert rc == 2


def _split():
    return T.split_table(table(), "L2393_0", "L2858_0", 415, 256, A_IN, B_IN, A_OUT, B_OUT, "kv3_pv_v2", "kv3_pv_v3")[0]


def test_bus_geometry_window_split_point_is_pinned():
    # window [2119.8, 2169.6] split in the ratio of the ring widths 416 : 257 (data + epoch): mid = lo + (hi - lo) * 416 / 673
    o = _split()
    for tn, a, b in (("kv3_pv_v3", A_IN, B_IN), ("kv3_pv_v2", A_OUT, B_OUT)):
        ga, gb = o["collector"]["types"][tn]["bus_geometry"][a], o["collector"]["types"][tn]["bus_geometry"][b]
        assert ga["window_um"] == [2119.8, 2150.5828], tn
        assert gb["window_um"] == [2150.5828, 2169.6], tn
        assert gb["name"] == b and ga["name"] == a


def test_band_flop_counts_pinned_and_formula_reproduces_the_live_671_band():
    # EXTRACTED from the live plan (kv3_pv_v3 band i_vport_W_N_vo_d2, 671 data bits, ring 704): live_data_storage_flops
    # 3360 = 5 * 672, padded 3520 = 5 * 704, forwarded_write_flops 2816 = 4 * 704, local_read_flops 704.
    # The tool's formula must reproduce them, and the two new bands are pinned to literal numbers.
    def formula(nb):
        w = nb + 1
        rw = -(-w // 64) * 64
        return dict(live=5 * w, padded=5 * rw, fw=4 * rw, lr=rw)
    assert formula(671) == dict(live=3360, padded=3520, fw=2816, lr=704)
    bands = _split()["collector"]["types"]["kv3_pv_v3"]["bands"]
    a, b = bands[A_IN], bands[B_IN]
    assert (a["live_data_storage_flops"], a["padded_data_storage_flops"], a["clock_roles"]) == \
        (2080, 2240, {"forwarded_write_flops": 1792, "local_read_flops": 448})
    assert (b["live_data_storage_flops"], b["padded_data_storage_flops"], b["clock_roles"]) == \
        (1285, 1600, {"forwarded_write_flops": 1280, "local_read_flops": 320})
    assert (a["width"], b["width"], a["ring_width"], b["ring_width"]) == (415, 256, 448, 320)
