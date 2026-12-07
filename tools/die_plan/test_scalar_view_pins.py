import die_trial as D

LEF = """MACRO m
  PIN a[0]
    DIRECTION INPUT ;
  END a[0]
  PIN b[0]
  END b[0]
  PIN b[1]
  END b[1]
END m
"""


def test_one_bit_pin_loses_index():
    out = D.scalar_view_pins(LEF, {"a", "b"})
    assert "PIN a\n" in out and "END a\n" in out


def test_real_bus_untouched():
    out = D.scalar_view_pins(LEF, {"a", "b"})
    assert "PIN b[0]" in out and "PIN b[1]" in out


def test_unknown_name_untouched():
    assert D.scalar_view_pins(LEF, set()) == LEF
