from marker_boxes import parse

RPT = """violation type: Short
	srcs: net:ck_a obstruction:
	bbox = (10.5000, 20.0000) - (10.5400, 20.0020) on Layer M8
violation type: Metal Spacing
	bbox = (1.0000, 2.0000) - (1.1000, 2.2000) on Layer M5
"""


def test_parse_reads_every_marker_with_its_layer():
    assert parse(RPT) == [("M8", (10.5, 20.0, 10.54, 20.002)), ("M5", (1.0, 2.0, 1.1, 2.2))]


def test_parse_empty_report():
    assert parse("") == []
