"""COUNT-INTEG 12-05 (COORD): logic cells empty inside a filled core are no merged-DRC PASS; the hold ends on a filled PASS;
a landing macro signed inside a parent kit is exported under its own name."""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for p in (HERE, HERE.parent / "die_plan", HERE.parent / "fleet"):
    sys.path.insert(0, str(p))
import auto_export as AE  # noqa: E402
import merged_drc_gate as G  # noqa: E402
import merged_drc_queue as Q  # noqa: E402
import merged_gds_drc as M  # noqa: E402

REC, ODB = "38d05ccfc27a" + "0" * 52, "61d58a295f71" + "1" * 52
WHY = G.LOGIC_EMPTY_HOLD + ": cbf: node empty; database 61d58a295f71; record 38d05ccfc27a"


def test_nested_logic_empty_names_logic_only(tmp_path):
    (tmp_path / "core_nk.gds.json").write_text(json.dumps(dict(empty_cells=[
        "ot_qwen_tile_lsl_rawfault_m3", "ot_qwen_tile_node", "ot_qwen_tile_romleaf", "ot_sram_1r1w_32x64_m1", "ot_rom_4096x274_m8"])))
    assert M.nested_logic_empty(tmp_path, None) == {"nk": ["ot_qwen_tile_lsl_rawfault_m3", "ot_qwen_tile_node", "ot_qwen_tile_romleaf"]}
    (tmp_path / "core_nk.gds.json").write_text(json.dumps(dict(empty_cells=["ot_rom_4096x274_m8", "ot_sram_1r1w_32x64_m1"])))
    assert M.nested_logic_empty(tmp_path, None) == {}
    for wrapper in ("ot_qwen_tile_romleaf", "my_rom_wrapper", "rom_ctl"):      # negative control: wrapper names are logic
        (tmp_path / "core_nk.gds.json").write_text(json.dumps(dict(empty_cells=[wrapper])))
        assert M.nested_logic_empty(tmp_path, None) == {"nk": [wrapper]}


def test_prebuilt_core_gds_input_is_read(tmp_path):
    (tmp_path / "c.gds.json").write_text(json.dumps(dict(empty_cells=["some_logic"])))
    assert M.nested_logic_empty(tmp_path / "none", [("c", str(tmp_path / "c.gds"))]) == {"c": ["some_logic"]}


def test_hold_ends_only_on_a_marked_pass(tmp_path):
    v = tmp_path / "MERGED-DRC.tsv"
    row = lambda verdict, detail: "\t".join([ODB, REC, "h:/k", "qc", "cbf", verdict, detail, "2026-12-05"]) + "\n"
    v.write_text(row("PASS", ""))
    assert not G.logic_released(WHY, v)                      # the old false PASS
    v.write_text(row("PASS", "") + row("UNVERIFIABLE", "x"))
    assert not G.logic_released(WHY, v)
    v.write_text(row("PASS", "") + row("PASS", G.FILLED_MARK))
    assert G.logic_released(WHY, v)
    v.write_text(row("PASS", G.FILLED_MARK) + row("FAIL", "m"))
    assert not G.logic_released(WHY, v)
    assert not G.logic_released("KNOWN-DEFECT[C-PG]: record 38d05ccfc27a", v)
    dnc = tmp_path / "COUNT-DO-NOT-COUNT.tsv"
    dnc.write_text("RECORD:x/\tHOLD\t%s\t2026-12-05\n" % WHY)
    v.write_text(row("PASS", ""))
    assert G.hold_identities(dnc)[0] == {"38d05ccfc27a"}
    v.write_text(row("PASS", G.FILLED_MARK))
    assert G.hold_identities(dnc)[0] == set()


def test_queue_keeps_and_reopens_a_logic_empty_hold(tmp_path, monkeypatch):
    text = "RECORD:x/\tHOLD\t%s\t2026-12-05\n" % WHY
    u = dict(where="h:/k", odb_sha=ODB, record=REC, element="cbf", signoff={}, dir=None)
    assert not Q.held(u, text)
    assert Q.reopened(text) == {"38d05ccfc27a"}
    monkeypatch.setattr(Q.G, "mgd_needed", lambda r, s=None: True)
    monkeypatch.setattr(Q, "STATE", tmp_path)
    old = [[ODB, REC, "h:/k", "qc", "cbf", "PASS", "", "d"]]
    assert Q.pending([u], old) == []
    assert Q.pending([u], old, reopen={"38d05ccfc27a"}) == [u]
    filled = old + [[ODB, REC, "h:/k", "qc", "cbf", "PASS", G.FILLED_MARK, "d"]]
    assert Q.pending([u], filled, reopen={"38d05ccfc27a"}) == []


def test_row_is_marked_only_when_checked_and_filled():
    u = dict(odb_sha=ODB, record=REC, where="h:/k", die="qc", element="cbf")
    assert G.FILLED_MARK in Q.row_of(u, dict(verdict="PASS", mgd=dict(nested_logic_checked=True)), "d")[6]
    assert G.FILLED_MARK not in Q.row_of(u, dict(verdict="PASS", mgd={}), "d")[6]
    assert G.FILLED_MARK not in Q.row_of(u, dict(verdict="NA"), "d")[6]


KIT = "/s/runs/qwen_compute/kit-wave/qwen_compute/w/items/sle_ctl__cla4f6f12f/attempt_2/gen/sle_ctl__cla4f6f12f"


def test_landing_macro_is_exported_under_its_own_name():
    u = dict(signoff=KIT + "/macros/landing/sle_cland_w517_n_s10/signoff.json", name="kq_sle_cland_w517_n_s10_synth0")
    for hint in ({}, dict(element="sle_ctl__cla4f6f12f", kind="t")):
        die, el, kind, _ = AE.infer(dict(u, hint=hint), [])
        assert (die, el, kind) == ("qwen_compute", "sle_cland_w517_n_s10", "c")
    deeper = dict(u, signoff=KIT + "/macros/landing/sle_cland_w517_n_s10/signoff/signoff.json")
    assert AE.infer(deeper, [])[1] == "sle_cland_w517_n_s10"


def test_parent_record_keeps_the_item_name():          # negative control
    die, el, _, how = AE.infer(dict(signoff=KIT + "/signoff/signoff.json", name="dp_sle_ctl__cla4f6f12f"), [])
    assert (die, el, how) == ("qwen_compute", "sle_ctl__cla4f6f12f", "wave path")


def test_owner_allowance_is_exactly_rom_sram_phy_pma(tmp_path):          # OWNER 12-05
    ok = ["ot_rom_4096x274_m8", "ot_sram_1r1w_32x64_m1", "ot_sram_1r1w2c_64x546_m1", "d2d_sram_x", "ot_qkvd_ucie_x64_phy", "ot_s81_pma_rxm", "ot_s81_pma_txm"]
    no = ["ot_qwen_tile_node", "ot_qwen_tile_lsl_rawfault_m3", "ot_qwen_tile_romleaf", "ot_s81_kp4_dchn", "my_sram_wrapper", "qkd_sram_ctl", "ot_s81_pmaxx_logic_not"]
    (tmp_path / "core_c.gds.json").write_text(json.dumps(dict(empty_cells=ok)))
    assert M.nested_logic_empty(tmp_path, None) == {}
    (tmp_path / "core_c.gds.json").write_text(json.dumps(dict(empty_cells=ok + no)))
    assert M.nested_logic_empty(tmp_path, None) == {"c": sorted(no)}
