import view_taps as V

LEF = """MACRO m
  SIZE 10 BY 10 ;
  PIN clk_t2
    PORT
      LAYER M7 ;
        RECT 4 4 4.032 4.4 ;
    END
  END clk_t2
  PIN clk[0]
    PORT
      LAYER M7 ;
        RECT 1 1 1.032 1.4 ;
    END
  END clk[0]
  PIN clk_ref_i
  END clk_ref_i
  OBS
  END
END m
"""


def test_clock_pins_ordered_and_only_taps(tmp_path):
    p = tmp_path / "a.lef"
    p.write_text(LEF)
    assert V.clock_pins(p) == [["clk", 1.016, 1.2], ["clk_t2", 4.016, 4.2]]


def test_apply_sets_view_taps_and_keeps_others(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / "m.lef").write_text(LEF)
    plan = {"partition_types": {"a": {"module": "m"}, "b": {"module": "n", "clock": {"tap_um": [1, 1]}}}}
    changed, missing, taps = V.apply(plan, tmp_path)
    assert changed == ["a"] and missing == ["b"] and taps == 2
    assert plan["partition_types"]["a"]["clock"]["view_taps"][0][0] == "clk"
    assert "view_taps" not in plan["partition_types"]["b"]["clock"]
