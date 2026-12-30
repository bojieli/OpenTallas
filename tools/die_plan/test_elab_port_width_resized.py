import elab_port_width as E

LOG = ("x\nWarning: Resizing cell port qfd_die.kvs_ctl.dcfg__age_pv from 18 bits to 16 bits.\n"
       "Warning: Resizing cell port qfd_die.kvs_ctl.o_attn from 110 bits to 109 bits.\n")


def test_resized_ports_reported(tmp_path):
    (tmp_path / "asbuilt.yosys.log").write_text(LOG)
    rz = E.resized_ports(tmp_path)
    assert rz == [("qfd_die.kvs_ctl.dcfg__age_pv", 18, 16), ("qfd_die.kvs_ctl.o_attn", 110, 109)]
    assert sum(x.startswith("WARN ELAB-PORT-WIDTH-RESIZED") for x in E.resize_lines(rz)) == 2
    # the netlist after the resize has equal widths: the report must still carry the warnings
    y = {"modules": {"qfd_die": {"ports": {}, "cells": {}}}}
    out = E.bind_report(y, {"top": "qfd_die"}, tmp_path)
    assert any("dcfg__age_pv connected 18 bits, port 16" in x for x in out)
    assert out[-1].startswith("LIST ELAB-PORT-WIDTH checked")


def test_no_log_is_not_a_clean_result(tmp_path):
    assert E.resized_ports(tmp_path) is None
    assert "not checked" in E.resize_lines(None)[0]
