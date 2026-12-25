"""Restrict the ORFS patch to two reports in the detailed-placement summary."""

import os
from pathlib import Path
import subprocess
import sys

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import gen_phys  # noqa: E402

WRAPPER = HERE.parents[1] / "physical/common_flow/grt183_make.sh"
ENABLE = "export OT_DPL_DEFER_PERIOD_REPORTS = 1\n"
FULL_SKIP = "export OT_SKIP_PRECTS_METRICS = 1\n"
BODY = """proc report_metrics { stage when { include_erc true } { include_clock_skew true } } {
  set filename report.txt
  lappend ::calls tns wns
  report_clock_min_period -include_port_paths >> $filename
  report_fmax_metric
  lappend ::calls checks erc skew area
}
"""


def install(tmp_path, config, text=None):
    (tmp_path / "config.mk").write_text(config)
    code = tmp_path / "report_metrics.tcl"
    if text is not None:
        code.write_text(text)
    env = dict(os.environ, OT_GRT183_WORK=str(tmp_path), OT_GRT183_SCRIPTS=str(tmp_path))
    proc = subprocess.run(["bash", WRAPPER, "true"], capture_output=True, text=True, env=env)
    return proc, code


def test_generation(monkeypatch):
    monkeypatch.delenv("OT_SKIP_PRECTS_METRICS", raising=False)
    monkeypatch.delenv("OT_DPL_DEFER_PERIOD_REPORTS", raising=False)
    assert gen_phys.detailed_place_period_exports() == []
    monkeypatch.setenv("OT_DPL_DEFER_PERIOD_REPORTS", "0")
    assert gen_phys.detailed_place_period_exports() == []
    monkeypatch.setenv("OT_DPL_DEFER_PERIOD_REPORTS", "true")
    with pytest.raises(ValueError):
        gen_phys.detailed_place_period_exports()
    monkeypatch.setenv("OT_DPL_DEFER_PERIOD_REPORTS", "1")
    assert gen_phys.detailed_place_period_exports() == [ENABLE.strip()]
    monkeypatch.setenv("OT_SKIP_PRECTS_METRICS", "1")
    with pytest.raises(ValueError, match="conflicts"):
        gen_phys.detailed_place_period_exports()


def test_only_two_commands_deferred(tmp_path):
    proc, target = install(tmp_path, "", BODY)
    assert proc.returncode == 0 and target.read_text() == BODY
    proc, target = install(tmp_path, ENABLE)
    assert proc.returncode == 0, proc.stderr
    once = target.read_bytes()
    assert install(tmp_path, ENABLE)[0].returncode == 0
    assert target.read_bytes() == once
    script = tmp_path / "test.tcl"
    script.write_text("""source report_metrics.tcl
proc report_puts {line} {lappend ::calls deferred}
proc report_clock_min_period {args} {
  if {$args ne {-include_port_paths >> report.txt}} {error "args $args"}
  lappend ::calls period
}
proc report_fmax_metric {} {lappend ::calls fmax}
proc verify {stage when expected} {
  set ::calls {}
  report_metrics $stage $when
  if {$::calls ne $expected} {error "stage $stage $when got $::calls"}
}
set full {tns wns period fmax checks erc skew area}
set env(OT_DPL_DEFER_PERIOD_REPORTS) 1
verify 3 {detailed place} {tns wns deferred checks erc skew area}
foreach stage {1 2 4 5 6 custom} {verify $stage {detailed place} $full}
foreach when {global resize finish signoff custom} {verify 3 $when $full}
set env(OT_DPL_DEFER_PERIOD_REPORTS) 0
verify 3 {detailed place} $full
unset env(OT_DPL_DEFER_PERIOD_REPORTS)
verify 3 {detailed place} $full
""")
    subprocess.run(["tclsh", script], cwd=tmp_path, check=True)


@pytest.mark.parametrize("config,body", [
    (ENABLE + FULL_SKIP, BODY),
    (ENABLE, BODY * 2),
    (ENABLE, BODY.replace("when", "label")),
    (ENABLE, BODY.replace("report_fmax_metric", "report_frequency")),
    (ENABLE, "# OT_DPL_PERIOD_REPORTS_DEFERRED\n" + BODY),
])
def test_incompatible_input_stops_before_make(tmp_path, config, body):
    proc, target = install(tmp_path, config, body)
    assert proc.returncode == 2
    assert target.read_text() == body
