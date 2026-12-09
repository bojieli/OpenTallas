"""clip_abstract_pins: rows of MDRC-CORES' overhang table as planted cases"""
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clip_abstract_pins as C  # noqa: E402

LEF = """MACRO cfg7
  SIZE 1.0 BY 1.0 ;
  PIN q2[23]
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.0000 17.8080 0.1700 17.8320 ;
    END
  END q2[23]
  PIN h_x_a[118]
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.1300 65.8080 0.1320 65.8320 ;
    END
  END h_x_a[118]
  PIN ghost
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.5000 1.0000 0.6000 1.0240 ;
    END
  END ghost
  PIN VDD
    USE POWER ;
    PORT
      LAYER M4 ;
        RECT 0.0000 0.0000 9.0000 0.0300 ;
    END
  END VDD
  PIN nodata
    USE SIGNAL ;
    PORT
      LAYER M4 ;
        RECT 0.0000 2.0000 0.2000 2.0240 ;
    END
  END nodata
END cfg7
"""
# q2[23]: abstract stub 0..170 nm, the real metal (bterm + internal wire) ends at 138 -> 32 nm overhang (cfg7_seq_bfp row)
# h_x_a[118]: 1 nm overhang (bf_col3_c row): tolerated.  ghost: the pin has real metal only on another layer.
REAL = {"cfg7": {"q2[23]": [["M4", 0, 17808, 100, 17832], ["M4", 100, 17808, 138, 17832], ["M5", 0, 0, 10, 10]],
                 "h_x_a[118]": [["M4", 130, 65808, 131, 65832]],
                 "ghost": [["M5", 500, 1000, 600, 1024]]}}


def test_overhang_is_clipped_to_all_real_metal_of_the_port_net():
    new, rep = C.process(LEF, {"cfg7": {k: v for k, v in REAL["cfg7"].items() if k == "q2[23]"}})
    assert [c[0:3] for c in rep["clipped"]] == [("cfg7", "q2[23]", "M4")] and rep["clipped"][0][5] == 32
    assert "RECT 0.0000 17.8080 0.1380 17.8320 ;" in new and "0.1700" not in new       # bterm rect + internal wire merged: stub ends at 138
    assert C.process(new, {"cfg7": {"q2[23]": REAL["cfg7"]["q2[23]"]}})[1]["clipped"] == []     # verify passes after the clip


def test_one_nm_overhang_is_tolerated_and_power_and_no_data_pins_are_left_alone():
    new, rep = C.process(LEF, {"cfg7": {"h_x_a[118]": REAL["cfg7"]["h_x_a[118]"]}})
    assert rep["tolerated"] == 1 and not rep["clipped"] and rep["power"] == 1 and rep["no_data"] >= 2
    assert new == LEF


def test_a_pin_left_without_a_rectangle_fails_loudly(tmp_path, capsys):
    (tmp_path / "in.lef").write_text(LEF)
    (tmp_path / "real.json").write_text(json.dumps(REAL))
    assert C.main(["clip", str(tmp_path / "in.lef"), str(tmp_path / "out.lef"), str(tmp_path / "real.json")]) == 2
    assert not (tmp_path / "out.lef").exists() and "no real metal left for cfg7 ghost" in capsys.readouterr().err
    assert C.main(["verify", str(tmp_path / "in.lef"), str(tmp_path / "real.json")]) == 1


def test_clip_then_verify_round_trip(tmp_path):
    real = dict(REAL["cfg7"])
    real["ghost"] = [["M4", 500, 1000, 600, 1024]]
    (tmp_path / "in.lef").write_text(LEF)
    (tmp_path / "real.json").write_text(json.dumps({"cfg7": real}))
    assert C.main(["verify", str(tmp_path / "in.lef"), str(tmp_path / "real.json")]) == 1
    assert C.main(["clip", str(tmp_path / "in.lef"), str(tmp_path / "out.lef"), str(tmp_path / "real.json")]) == 0
    assert C.main(["verify", str(tmp_path / "out.lef"), str(tmp_path / "real.json")]) == 0


def test_a_flat_single_core_dump_needs_no_master_name(tmp_path):
    (tmp_path / "in.lef").write_text(LEF)
    (tmp_path / "real.json").write_text(json.dumps(REAL["cfg7"]))
    assert C.main(["verify", str(tmp_path / "in.lef"), str(tmp_path / "real.json")]) == 1


def test_a_redundant_stub_is_dropped_when_the_pin_keeps_another_rect_on_the_layer():
    lef = LEF.replace("RECT 0.1300 65.8080 0.1320 65.8320 ;", "RECT 0.1300 65.8080 0.1320 65.8320 ;\n        RECT 0.1410 65.8080 2.8650 65.8320 ;")
    real = {"cfg7": {"h_x_a[118]": [["M4", 141, 65808, 2865, 65832]]}}
    new, rep = C.process(lef, real)
    assert [d[:3] for d in rep["dropped"]] == [("cfg7", "h_x_a[118]", "M4")] and not rep["failed"]
    assert "0.1300 65.8080" not in new and "0.1410 65.8080 2.8650 65.8320" in new
    assert C.process(new, real)[1]["dropped"] == []
