import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import kit_wave as KW  # noqa: E402


def test_a_unit_with_a_stage1_record_is_not_relaunched(tmp_path):
    t = tmp_path / "t.tsv"
    t.write_text("# x\ndie\tunit\tkind\tstage1\tbasis\nS81\tcol_a\ttype\tyes\tEVIDENCE\nS81\tcol_b\ttype\tno\t\n")
    cfg = {"stage1_tally": str(t), "counter_cache": str(tmp_path / "none.json"), "dies": {"s81": {}}}
    assert KW.load_counter_signed(cfg) == {"s81": {"col_a"}}
    assert KW.counted_now(cfg, {}, "s81", "col_a") and not KW.counted_now(cfg, {}, "s81", "col_b")
