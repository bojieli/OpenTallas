"""QC-SWEEP-FIX 12-12: the archived SDCs write the strap false path as a continued multi-line `-from [list [get_ports {...}] ...]` statement; the
kit declares the bus (sdc_lint.json straps).  declared_static_straps / face_guard.sdc_false_path_ports / kitless.declared_straps read it."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import face_guard  # noqa: E402
import kitless  # noqa: E402
import signoff  # noqa: E402

SDC = """set_max_delay -ignore_clock_latency\\
    -from [get_clocks {fclk}]\\
    -to [get_clocks {clk}] 416.5000
set_false_path\\
    -from [list [get_ports {strap_k[0]}]\\
           [get_ports {strap_k[1]}]\\
           [get_ports {strap_k[2]}]\\
           [get_ports {strap_k[3]}]\\
           [get_ports {strap_k[4]}]\\
           [get_ports {strap_k[5]}]]
set_load -pin_load 2.0000 [get_ports {fault}]
"""


def kit(tmp_path, straps=("strap_k",)):
    (tmp_path / "sdc_lint.json").write_text(json.dumps({"straps": list(straps)}))
    return tmp_path


def test_continued_list_form_declares_the_bus(tmp_path):
    assert signoff.declared_static_straps(kit(tmp_path), SDC) == ["strap_k"]


def test_ports_of_the_continued_form():
    assert face_guard.sdc_false_path_ports(SDC) == {"strap_k[%d]" % i for i in range(6)}


def test_other_false_paths_are_not_straps(tmp_path):
    k = kit(tmp_path)
    for s in ("set_false_path -from [get_ports {strap_*}]", "set_false_path -from [get_clocks {clk}]",
              "set_false_path -from [get_ports {strap_k[0]}] -to [get_ports {x}]", "set_false_path -from [list [get_ports {strap_k[0]}] foo]", ""):
        assert signoff.declared_static_straps(k, s) == [], s


def test_the_one_line_form_still_works(tmp_path):
    k = kit(tmp_path, ("strap_row0",))
    assert signoff.declared_static_straps(k, "set_false_path -from [get_ports {strap_row0}]") == ["strap_row0"]


def test_undeclared_bus_stays_undeclared(tmp_path):
    assert signoff.declared_static_straps(kit(tmp_path, ("strap_other",)), SDC) == []


def test_kitless_declares_straps_only_with_record_evidence_and_the_sdc_false_path():
    rec = {"corners": {"tt": {"static_strap_endpoints": ["a/D"]}}}
    assert kitless.declared_straps(rec, SDC) == ["strap_k"]
    assert kitless.declared_straps({"corners": {"tt": {"static_strap_endpoints": []}}}, SDC) == []      # no observed strap endpoints
    assert kitless.declared_straps(rec, "set_load 1 [get_ports {x}]\n") == []                       # no false path in the SDC
