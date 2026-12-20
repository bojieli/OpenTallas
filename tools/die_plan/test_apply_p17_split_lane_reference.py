"""Tests for apply_p17_split_lane_reference.py (KV-PV-REBUILD P17)."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

TOOL = Path(__file__).resolve().parent / "apply_p17_split_lane_reference.py"
sys.path.insert(0, str(TOOL.parent))
import apply_p17_split_lane_reference as T  # noqa: E402
import split_bind_routes as SBR  # noqa: E402


def ref():
    drivers = [["leaf%d" % (i // 100), "out", i] for i in range(671)]
    lanes = [{"id": "L1", "src": "a", "dst": "b", "drivers": [["x", "y", 0]]},
             {"id": "L2393", "src": "pv_S_2", "dst": "pv_S_3", "drivers": drivers},
             {"id": "L9", "src": "c", "dst": "d", "drivers": []}]
    return {"schema": "s", "lanes": lanes, "payload_sha256": SBR.payload_sha256(lanes), "cells": {}}


def ser(o):
    return json.dumps(o, indent=1).encode()


def run(tmp, d, *extra, raw=None, expect=None):
    src = tmp / "in.json"
    data = ser(d) if raw is None else raw
    src.write_bytes(data)
    out = tmp / "out.json"
    sha = hashlib.sha256(data).hexdigest() if expect is None else expect
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(out), "--expect-sha", sha, *extra],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    return rc, out, src


def test_split_sets_and_payload_sha():
    r = ref()
    old = r["lanes"][1]["drivers"]
    o = T.split_reference(r, "L2393", "L2858", 415, 256)
    assert r == ref(), "input must not be mutated"
    assert [x["id"] for x in o["lanes"]] == ["L1", "L2393", "L2858", "L9"]
    assert o["lanes"][1]["drivers"] == old[0:384] + old[640:671] and len(o["lanes"][1]["drivers"]) == 415
    assert o["lanes"][2]["drivers"] == old[384:640] and o["lanes"][2]["src"] == "pv_S_2" and o["lanes"][2]["dst"] == "pv_S_3"
    assert o["payload_sha256"] == SBR.payload_sha256(o["lanes"]) != r["payload_sha256"]
    assert o["lanes"][0] == r["lanes"][0] and o["lanes"][3] == r["lanes"][2]


def test_refuses_unreproducible_payload_sha():
    r = ref()
    r["payload_sha256"] = "0" * 64
    with pytest.raises(T.Refuse, match="does not reproduce"):
        T.split_reference(r, "L2393", "L2858", 415, 256)


def test_refuses_wrong_driver_count():
    r = ref()
    r["lanes"][1]["drivers"].pop()
    r["payload_sha256"] = SBR.payload_sha256(r["lanes"])
    with pytest.raises(T.Refuse, match="670 drivers"):
        T.split_reference(r, "L2393", "L2858", 415, 256)


def test_refuses_existing_new_lane_and_missing_lane():
    r = ref()
    r["lanes"].append({"id": "L2858", "src": "a", "dst": "b", "drivers": []})
    r["payload_sha256"] = SBR.payload_sha256(r["lanes"])
    with pytest.raises(T.Refuse, match="already"):
        T.split_reference(r, "L2393", "L2858", 415, 256)
    with pytest.raises(T.Refuse, match="0 rows"):
        T.split_reference(ref(), "L7", "L2858", 415, 256)


def test_refuses_split_that_does_not_give_a_and_b():
    with pytest.raises(T.Refuse, match="expected 415 \\+ 256"):
        T.split_reference(ref(), "L2393", "L2858", 415, 256, lo=383, hi=640)


def test_refuses_bounds_outside_lane():
    with pytest.raises(T.Refuse, match="bounds"):
        T.split_reference(ref(), "L2393", "L2858", 415, 256, lo=0, hi=640)


def test_permutation_guard_catches_duplicated_driver(monkeypatch):
    r = ref()
    # a lane whose drivers repeat: the head+tail / middle split is still a partition of the same multiset, so the guard
    # must only trip when the split is NOT a partition; force it by corrupting the slice helper
    orig = T.Counter
    calls = []

    def fake(it):
        c = orig(it)
        if not calls:
            c["extra"] += 1
        calls.append(1)
        return c
    monkeypatch.setattr(T, "Counter", fake)
    with pytest.raises(T.Refuse, match="not a permutation"):
        T.split_reference(r, "L2393", "L2858", 415, 256)


def test_cli_end_to_end_receipt_and_rereceipt(tmp_path):
    rr = tmp_path / "in.json.rereceipt.json"
    rr.write_text(json.dumps({"from_reference": "x", "payload_sha256": "old", "modules": {}}, indent=1))
    rc, out, src = run(tmp_path, ref(), "--rereceipt-in", str(rr))
    assert rc == 0
    o = json.loads(out.read_bytes())
    rec = json.loads((tmp_path / "out.json.receipt.json").read_text())
    assert rec["input"]["sha256"] == hashlib.sha256(src.read_bytes()).hexdigest()
    assert rec["output"]["sha256"] == hashlib.sha256(out.read_bytes()).hexdigest() and rec["output"]["bytes"] == out.stat().st_size
    assert rec["output"]["payload_sha256"] == o["payload_sha256"]
    r2 = json.loads((tmp_path / "out.json.rereceipt.json").read_text())
    assert r2["payload_sha256"] == o["payload_sha256"] and r2["from_reference"] == "x"
    assert ser(o) == out.read_bytes()


def test_cli_refuses_wrong_expect_sha(tmp_path):
    rc, out, _ = run(tmp_path, ref(), expect="1" * 64)
    assert rc == 2 and not out.exists()


def test_cli_refuses_non_canonical_input(tmp_path):
    rc, out, _ = run(tmp_path, ref(), raw=json.dumps(ref(), indent=3).encode())
    assert rc == 2 and not out.exists()


def test_cli_refuses_existing_out(tmp_path):
    (tmp_path / "out.json").write_text("{}")
    rc, out, _ = run(tmp_path, ref())
    assert rc == 2 and out.read_text() == "{}"


def test_cli_refuses_symlinked_directory_on_write_path(tmp_path):
    real = tmp_path / "real"
    real.mkdir()
    (tmp_path / "link").symlink_to(real)
    src = tmp_path / "in.json"
    src.write_bytes(ser(ref()))
    rc = subprocess.call([sys.executable, str(TOOL), str(src), str(tmp_path / "link" / "o.json"),
                          "--expect-sha", hashlib.sha256(src.read_bytes()).hexdigest()],
                         stderr=subprocess.DEVNULL, stdout=subprocess.DEVNULL)
    assert rc == 2 and not (real / "o.json").exists()


def test_driver_ranges_match_the_bound_v3_consumers():
    # EXTRACTED from the bound v3 RTL (P15b bind kv3_pv_v3_part.sv:17282 / :17567 and the P17 bind :17359 / :17644):
    #   old: u_ist_o_vport_E_N_vo_0   .d({i_vport_W_N_vo_d2_q[670:640], i_vport_W_N_vo_d2_q[383:0], ...})
    #        u_ist_o_vport_W_N_vo_d1_0 .d({..., i_vport_W_N_vo_d2_q[639:384]})
    #   new: u_ist_o_vport_E_N_vo_0   .d({i_vport_W_N_vo_d2_q[414:0], ...})        (A)
    #        u_ist_o_vport_W_N_vo_d1_0 .d({..., i_vport_W_N_vo_d2_s2_q[255:0]})     (B)
    # Each concat must list the SAME old positions in the SAME order, MSB first.
    r = ref()
    for k, d in enumerate(r["lanes"][1]["drivers"]):
        d[2] = k                                  # driver bit index = old lane position
    r["payload_sha256"] = SBR.payload_sha256(r["lanes"])
    o = T.split_reference(r, "L2393", "L2858", 415, 256)
    a = [d[2] for d in o["lanes"][1]["drivers"]]   # A[k] = old position of new A bit k
    b = [d[2] for d in o["lanes"][2]["drivers"]]

    def msb_first(seq, hi, lo):                    # seq[hi:lo] written MSB first
        return [seq[i] for i in range(hi, lo - 1, -1)]
    old_e = list(range(670, 639, -1)) + list(range(383, -1, -1))          # q[670:640], q[383:0]
    assert msb_first(a, 414, 0) == old_e
    assert msb_first(b, 255, 0) == list(range(639, 383, -1))              # q[639:384]
    assert sorted(a + b) == list(range(671))
