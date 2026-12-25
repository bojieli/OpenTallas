"""landing_infra provisional START boundary ports have no pin geometry; the combined die GRT must leave them unrouted."""
import mk_combo_kv as M


def kit(tmp_path, names):
    (tmp_path / 'grt').mkdir()
    (tmp_path / 'grt' / 'landing_boundary_ports.txt').write_text(''.join(n + '\n' for n in names))
    return tmp_path


BODY = '\n  input rst_n;\n  input pa;\n  input pb;\n  output q;\n  BUF u (.A(pa), .Y(q));\n'


def test_unplaced_provisional_port_becomes_wire(tmp_path):
    tcl = 'place_pin -pin_name rst_n -layer M8\nplace_pin -pin_name pb -layer M8\n'
    ports, body, drop = M.demote_provisional(kit(tmp_path, ['pa', 'pb']), tcl, ['rst_n', 'pa', 'pb', 'q'], BODY)
    assert drop == ['pa'] and ports == ['rst_n', 'pb', 'q']
    assert '  wire pa;' in body and '  input pb;' in body and '.A(pa)' in body


def test_kit_without_list_is_unchanged(tmp_path):
    ports = ['rst_n', 'pa']
    assert M.demote_provisional(tmp_path, '', ports, BODY) == (ports, BODY, [])
