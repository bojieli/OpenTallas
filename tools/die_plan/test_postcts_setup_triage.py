"""KIT-OPS-5 11-14 (FABLE-METHOD lever 4): a post-CTS TT setup estimate below -150 ps; since 12-25 (COORD, user rule 11-03) a loud report, no stop.
    python3 -m pytest -q tools/die_plan/test_postcts_setup_triage.py"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import gen_phys  # noqa: E402
import signoff  # noqa: E402
import test_insertion_band_advisory as B  # noqa: E402


def _gate(tmp, verdict):
    return B._run(B._snippet(gen_phys.RUN_KIT, B.HBM_START, B.GP_END), tmp, verdict)


LINE = "SETUP_REPORT setup_est -443.00 < -150 ps (not a stop, sign-off decides) "


def test_a_large_setup_miss_is_said_loudly_and_the_kit_goes_on(tmp_path):
    out, work = _gate(tmp_path, LINE + "PASS")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()
    assert "SETUP BELOW THE REPORT LIMIT" in out and "setup_est -443.00" in out
    assert "SETUP_REPORT (not a stop" in (work / "postcts_advisory.log").read_text()


def test_a_band_miss_beside_it_is_judged_on_its_own(tmp_path):
    out, work = _gate(tmp_path, LINE + "FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()
    txt = (work / "postcts_advisory.log").read_text()
    assert "SETUP_REPORT (not a stop" in txt and "pre-route insertion gate (not a stop" in txt


def test_a_kit_with_the_old_gate_file_does_not_stop_either(tmp_path):
    out, work = _gate(tmp_path, "SETUP_TRIAGE setup_est -443.00 < -150 ps (PLAN-TRIAGE) FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_plain_band_fail_is_still_advisory(tmp_path):
    out, work = _gate(tmp_path, "FAIL")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_passing_gate_unchanged(tmp_path):
    out, work = _gate(tmp_path, "PASS")
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists()


def test_kit_wave_still_reads_the_stop_in_old_logs():
    import kit_wave as KW
    rules = [r for r in KW.RULES if any(isinstance(x, str) and "SETUP_TRIAGE" in x for x in r)]
    assert len(rules) == 1 and rules[0][0] == "PLAN"


@pytest.mark.skipif(shutil.which("tclsh") is None, reason="tclsh not installed")
@pytest.mark.parametrize("ws,stop,expect", [(-443.0, "", 1), (-151.0, "", 1), (-149.0, "", 0), (-443.0, "0", 0), (-443.0, "off", 0)])
def test_gate_tcl_decision(ws, stop, expect):
    src = (HERE / "postcts_gate.tcl").read_text()
    i = src.index("set ot_pg_stop -150.0")
    j = src.index("set fh [open /work/postcts_gate_")
    block = src[i:j]
    script = (f"set n 5\nset ot_pg_C TT\nset ws {ws}\nset v PASS\n" + (f"set ::env(OT_POSTCTS_SETUP_STOP_PS) {stop}\n" if stop != "" else "")
              + block + "puts \"T=$ot_pg_triage V=$v\"\n")
    r = subprocess.run(["tclsh"], input=script, capture_output=True, text=True)
    assert f"T={expect} V=PASS" in r.stdout, r.stdout + r.stderr          # the estimate never touches the verdict


def _gate_with(tmp_path, setup):
    """the runner's block on a kit folder that setup(work) filled first"""
    snip = B._snippet(gen_phys.RUN_KIT, B.HBM_START, B.GP_END)
    real = Path.mkdir

    def mk(self, *a, **k):
        real(self, *a, **k)
        if self == tmp_path / "work":
            setup(self)
    Path.mkdir = mk
    try:
        return B._run(snip, tmp_path, "PASS" if setup is not probe else LINE + "PASS")
    finally:
        Path.mkdir = real


def probe(work):
    (work / "probe_through.on").write_text("1\n")


def test_a_probe_kit_keeps_the_line_in_probe_stops(tmp_path):
    out, work = _gate_with(tmp_path, probe)
    assert "RC=0" in out and "SETUP_TRIAGE pre-route setup estimate below the stop" in (work / "PROBE_STOPS.log").read_text()


def test_the_runner_looks_for_the_words_the_gate_prints():
    """renamed on one side, the report would vanish without a red test (PR-REVIEW #1481)"""
    said = re.search(r'\[format "(\w+) setup_est', (HERE / "postcts_gate.tcl").read_text()).group(1)
    assert gen_phys.RUN_KIT.count(f"grep -hq 'OT_POSTCTS_GATE.*{said}'") == 1 and LINE.startswith(said + " ")
    hold = re.findall(r'puts \[format "(OT_HOLD_GATE \w+ FF wns_ps) %', (HERE / "hold_gate.tcl").read_text())
    assert {"OT_HOLD_GATE INFO FF wns_ps"} <= set(hold)


@pytest.mark.parametrize("ps,said", [(-281.5, True), (-200.01, True), (-199.0, False), (-60.0, False), (12.0, False)])
def test_a_deep_hold_miss_is_in_the_report(tmp_path, ps, said):
    line = f"OT_HOLD_GATE INFO FF wns_ps {ps:.2f} endpoints 1175 (true negative slack): beyond the pre-repair screen, information only"
    out, work = _gate_with(tmp_path, lambda w: (w / "hold_gate.log").write_text("x\n" + line + "\n"))
    log = work / "postcts_advisory.log"
    assert "RC=0" in out and not (work / "FAIL_POSTCTS").exists() and log.exists() == said
    assert not said or (f"wns_ps {ps:.2f} endpoints 1175" in log.read_text() and "HOLD_REPORT" in log.read_text())


def test_the_values_are_in_the_signoff_record(tmp_path):
    (tmp_path / "postcts_gate_tt.json").write_text(json.dumps(dict(pinreg_mean_ps=1, bound_ps=1, tol_ps=20, pinreg_n=1, dev_ps=0, verdict="PASS")))
    assert "timing_reports" not in signoff.insertion_band_record(tmp_path)
    keep = ["OT_POSTCTS_ADVISORY SETUP_REPORT (not a stop): setup_est -443.00", "OT_POSTCTS_ADVISORY HOLD_REPORT FF hold: wns_ps -281.50 endpoints 1175",
            "OT_LEGACY_GATE ADVISORY G2 setup_tt setup WNS -60.0 ps at global-route RC"]
    (tmp_path / "postcts_advisory.log").write_text("\n".join(keep + ["OT_POSTCTS_ADVISORY band"]) + "\n")
    r = signoff.insertion_band_record(tmp_path)
    assert r["timing_reports"] == keep and r["verdict"] == "PASS"


@pytest.mark.parametrize("wns,said", [(-60.0, "FAIL"), (-42.5, "FAIL"), (-41.9, "PASS")])
def test_signoff_itself_still_refuses(wns, said):
    """a kit at -60 ps goes on after the clock step and after global route, but it is not signed"""
    import signoff_profile
    import test_signoff_profile as P
    assert signoff_profile.judge(P.rec(tt=wns))["gates"]["setup_tt"] == said


def test_the_record_names_its_database_and_the_label_says_what_the_number_is():
    s = (HERE / "signoff.py").read_text()
    i, j = s.index('disc["odb_sha256"] = _sha_file(disc["odb"])'), s.index("inputs=disc,")
    assert 0 < j - i < 600                                          # set in the block the record is made from, before it is made
    line = signoff.summary_line(dict(name="k", verdict="SIGNED", checks=dict(hold_ff=dict(wns_ps=3.0, sdc_wns_ps=-41.0)))) if hasattr(signoff, "summary_line") else s
    assert "at the TT clock latency" in line
