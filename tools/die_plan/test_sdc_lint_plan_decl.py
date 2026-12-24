"""SIGN-S81 1224 PR4, classes 2 / 3 / 4: the written-SDC lint judges plan-declared constructs ONLY when the plan row declares them.
Material: slice_station__t46 of the S81 trial plan 3b8824a7930d -- its generator SDC (examples/written_sdc/t46_station_plan.sdc), the
database port lists of its counted db (t46_station_ports.json: clock ports spelt 'fclk_in_ft0_i[0]', data buses bus-whole) and the
plan declaration rows the kit writes (t46_station_plan_decl.json = its sdc_lint.json).
    python3 -m pytest -q tools/die_plan/test_sdc_lint_plan_decl.py"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import sdc_lint  # noqa: E402

EX = HERE / "examples" / "written_sdc"
TEXT = (EX / "t46_station_plan.sdc").read_text()
PORTS = json.loads((EX / "t46_station_ports.json").read_text())
DECL = json.loads((EX / "t46_station_plan_decl.json").read_text())
KW = dict(unc_setup_ps=0.0, unc_hold_ps=25.0, insertion_ps=250.0, design_name="slice_station__t46")


def _run(tmp_path, text=TEXT, decl=DECL, ports=PORTS, **over):
    f = tmp_path / "plan.sdc"
    f.write_text(text)
    return sdc_lint.lint_written_sdc(f, ports, db_sha256="0" * 64, **dict(KW, plan_decl=decl, **over))


def _decl(**drop_or_set):
    d = json.loads(json.dumps(DECL))
    for k, v in drop_or_set.items():
        if v is None:
            d.pop(k, None)
        else:
            d[k] = v
    return d


def _fails(r, needle):
    assert r["verdict"] == "FAIL", "mutant passed"
    assert any(needle in e for e in r["errors"]), r["errors"][:6]


def test_station_sdc_passes_with_its_plan_rows(tmp_path):
    r = _run(tmp_path)
    assert r["verdict"] == "PASS" and r["n_errors"] == 0, r["errors"]
    assert r["plan_decl_sha256"] and "straps" in r["plan_decl_keys"] and r["hold_basis"] == "plan"


def test_station_sdc_without_plan_rows_is_rejected(tmp_path):
    r = _run(tmp_path, decl=None)
    assert r["verdict"] == "FAIL" and "plan_decl_sha256" not in r
    for needle in ("set_false_path", "create_generated_clock", "set_max_delay -ignore_clock_latency", "min input delay 80 ps > -40",
                   "min input delay 12.5 ps > -40", "min output delay 10 ps > 0", "without a plan clock.tap_window",
                   "output fclk_out_cland_up has no max output delay"):
        assert any(needle in e for e in r["errors"]), needle


def test_one_bit_clock_port_either_spelling(tmp_path):
    assert "{fclk_in_ft0_i[0]}" in TEXT                                # the generator now writes the database name
    old = TEXT.replace("{fclk_in_ft0_i[0]}", "fclk_in_ft0_i")          # the pre-PR4 generator text
    assert _run(tmp_path, old)["verdict"] == "PASS"


# ---- class 2: forwarded clock outputs / landed clock inputs / static straps -- only the declared ones
def test_mutant_strap_not_declared(tmp_path):
    _fails(_run(tmp_path, decl=_decl(straps=["strap_ca_efall", "strap_ca_pad"])), "strap")
    _fails(_run(tmp_path, decl=_decl(straps=None)), "set_false_path")


def test_mutant_strap_false_path_on_a_data_port(tmp_path):
    bad = TEXT.replace("set_false_path -from [get_ports {strap_ca_efall strap_ca_k_ft0_i strap_ca_pad}]",
                       "set_false_path -from [get_ports {strap_ca_efall strap_ca_k_ft0_i strap_ca_pad arst_n}]")
    assert bad != TEXT
    _fails(_run(tmp_path, bad), "non-strap")


def test_mutant_forwarded_output_not_declared(tmp_path):
    fwd = [p for p in DECL["forwarded_clock_outputs"] if p != "fclk_out_ft2_o"]
    _fails(_run(tmp_path, decl=_decl(forwarded_clock_outputs=fwd)), "fclk_out_ft2_o")


def test_mutant_extra_generated_clock_on_a_data_port(tmp_path):
    bad = TEXT.replace("create_generated_clock -name fclk_out_ft2_o -master_clock clk -source [get_ports clk_t7] -divide_by 1 [get_ports {fclk_out_ft2_o[0]}]",
                       "create_generated_clock -name fclk_out_ft2_o -master_clock clk -source [get_ports clk_t7] -divide_by 1 [get_ports {ft0_o[*]}]")
    assert bad != TEXT
    _fails(_run(tmp_path, bad), "not one declared forwarded clock output")


def test_mutant_divided_forwarded_clock(tmp_path):
    bad = TEXT.replace("-source [get_ports clk_t7] -divide_by 1", "-source [get_ports clk_t7] -divide_by 2")
    _fails(_run(tmp_path, bad), "divide_by")


def test_mutant_landed_clock_not_declared(tmp_path):
    _fails(_run(tmp_path, decl=_decl(landed_clock_inputs=None, ring_clock_ports=None)), "set_max_delay -ignore_clock_latency")


def test_mutant_landed_crossing_window_wrong(tmp_path):
    bad = TEXT.replace("set_max_delay -ignore_clock_latency 416.5000 -from [get_clocks fclk_in_ft0_i]",
                       "set_max_delay -ignore_clock_latency 600.0000 -from [get_clocks fclk_in_ft0_i]")
    assert bad != TEXT
    _fails(_run(tmp_path, bad), "landed-crossing window")


def test_mutant_declared_name_not_in_the_database(tmp_path):
    _fails(_run(tmp_path, decl=_decl(forwarded_clock_outputs=DECL["forwarded_clock_outputs"] + ["fclk_out_zz_o"])),
           "fclk_out_zz_o is not a database port")
    _fails(_run(tmp_path, decl=_decl(straps=DECL["straps"] + ["strap_zz"])), "strap_zz is not a database input port")


def test_unknown_declaration_key_fails_closed(tmp_path):
    _fails(_run(tmp_path, decl=_decl(pad_clock_inputs={"x": 833})), "pad_clock_inputs")


# ---- class 3: the hold basis is the plan row's own (80 ps ring sender min on the ring inputs, 12.5 ps sender_min on ft1..3_i)
def test_mutant_min_input_delay_above_the_declared_limit(tmp_path):
    bad = TEXT.replace("set_input_delay -min 12.5000 -clock vclk [get_ports {ft1_i[*] ft2_i[*] ft3_i[*]}]",
                       "set_input_delay -min 30.0000 -clock vclk [get_ports {ft1_i[*] ft2_i[*] ft3_i[*]}]")
    assert bad != TEXT
    _fails(_run(tmp_path, bad), "min input delay 30 ps > 12.5 ps")


def test_mutant_declared_limit_lowered_in_the_plan_row(tmp_path):
    lim = dict(DECL["hold_in_min_ports_ps"], ft1_i=0.0)
    _fails(_run(tmp_path, decl=_decl(hold_in_min_ports_ps=lim)), "input ft1_i min input delay 12.5 ps > 0 ps")


def test_legacy_basis_is_the_strict_minus_40(tmp_path):
    r = _run(tmp_path, hold_basis="legacy")
    assert r["hold_basis"] == "legacy"
    _fails(r, "min input delay 80 ps > -40 ps")
    assert sum("> -40 ps" in e for e in r["errors"]) == 5                    # cland_fstart_in_ft0_i, ft0_i (80), ft1..3_i (12.5)
    # the same SDC written under the legacy basis (what the plan's io_hold=legacy / ring sender_ps_types=-40 rows generate) passes
    legacy = (TEXT.replace("set_input_delay -min 12.5000 -clock vclk [get_ports {ft1_i[*] ft2_i[*] ft3_i[*]}]\n", "")
              .replace("set_input_delay -min 80.0000 -clock fclk_in_ft0_i", "set_input_delay -min -40.0000 -clock fclk_in_ft0_i"))
    assert "-min 12.5000" not in legacy and legacy.count("-min -40.0000") >= 3
    assert _run(tmp_path, legacy, hold_basis="legacy")["verdict"] == "PASS"
    _fails(_run(tmp_path, hold_basis="bogus"), "hold_basis")


def test_output_min_shift_is_the_plan_tap_window(tmp_path):
    # set_output_delay -min 10 is the contract 0 + the plan clock.tap_window (10 ps); without the window row it is an error, above it too
    _fails(_run(tmp_path, decl=_decl(tap_window_ps=None, tap_window_port_ps=None, tap_window_in_ps=None)), "min output delay 10 ps")
    bad = TEXT.replace("set_output_delay -min 10.0000", "set_output_delay -min 25.0000")
    assert bad != TEXT
    _fails(_run(tmp_path, bad), "min output delay 25 ps")


# ---- class 4: a forwarded clock output is a clock, never a data output: no output delay on it (kit lint rule), no 'no max output delay'
def test_forwarded_clock_output_takes_no_output_delay(tmp_path):
    assert not any("fclk_out" in l and "set_output_delay" in l for l in TEXT.splitlines())
    bad = TEXT + "set_output_delay -max 166.6000 -clock vclk [get_ports {fclk_out_cland_up[0]}]\n"
    _fails(_run(tmp_path, bad), "fclk_out_cland_up")
    r = _run(tmp_path)
    assert not any("has no max output delay" in e for e in r["errors"])


def test_cli_plan_decl_and_hold_basis(tmp_path, capsys):
    sdc = tmp_path / "plan.sdc"
    sdc.write_text(TEXT)
    argv = ["--sdc", str(sdc), "--ports", str(EX / "t46_station_ports.json"), "--db-sha256", "0" * 64, "--design", "slice_station__t46",
            "--insertion-ps", "250", "--unc-setup", "0", "--unc-hold", "25"]
    assert sdc_lint.main_written(argv) == 1                                    # no plan rows: the constructs stay errors
    assert sdc_lint.main_written(argv + ["--plan-decl", str(EX / "t46_station_plan_decl.json")]) == 0
    assert sdc_lint.main_written(argv + ["--plan-decl", str(EX / "t46_station_plan_decl.json"), "--hold-basis", "legacy"]) == 1
