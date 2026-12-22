"""MEM-GUARD 12-22: ot-run lowers an over-sized --mem of a measured class (route_bind check asked 136 GB, peak 31.8 GB)."""
import importlib.machinery, importlib.util, os, pathlib, tempfile
H = pathlib.Path(__file__).parent
import sys
sys.path.insert(0, str(H))
import ot_mem_guard as G

T = {"route_bind.py:check": dict(peak_gb=43.5, n=66, suggest_gb=55), "stage#_close.py:run": dict(peak_gb=195, n=84, suggest_gb=244),
     "signoff.py:run": dict(peak_gb=67.1, n=22, suggest_gb=84), "signoff.py:stage#": dict(peak_gb=99.9, n=105, suggest_gb=125),
     "drc_truth.py": dict(peak_gb=52, n=80, suggest_gb=65), "drc_passes.sh": dict(peak_gb=28, n=4, suggest_gb=35)}
RB = ["python3", "-I", "/rt/tools/die_plan/route_bind.py", "check", "--odb", "{odb}", "--image", "x"]


def odb(mb):
    f = tempfile.NamedTemporaryFile(suffix=".odb", delete=False)
    f.truncate(int(mb * 1e6)); f.close()
    return f.name


def rb(mb):
    o = odb(mb)
    return [w.replace("{odb}", o) for w in RB]


def test_hd_spn_case_is_lowered_by_size():
    mem, msg = G.check(rb(300), 136, env={}, table=T)       # 300 MB: measured peak 26.5 -> suggestion 32; 136 > 48
    assert mem == 32 and msg.startswith("MEM-GUARD") and "lowered to 32" in msg


def test_size_table_never_below_measured_peak_of_that_size():
    for mb, peak in ((40, 4.94), (200, 17.56), (1000, 29.26), (2000, 43.55)):
        assert G.route_bind_peak(mb) >= peak
    assert G.route_bind_peak(3600) > 43.55 * 3600 / 2100 - 1e-6
    mem, msg = G.check(rb(2000), 136, env={}, table=T)       # 52.3 suggested, 136 > 78
    assert mem == 53


def test_request_within_1p5x_is_kept_and_below_peak_warns():
    assert G.check(rb(300), 48, env={}, table=T) == (48, "")
    mem, msg = G.check(rb(1500), 20, env={}, table=T)
    assert mem == 20 and msg.startswith("MEM-WARN") and "below the measured peak" in msg


def test_force_keeps_the_lane_number_and_prints_the_reason():
    mem, msg = G.check(rb(300), 136, env={"OT_MEM_FORCE": "ECO needs the room"}, table=T)
    assert mem == 136 and "OT_MEM_FORCE=ECO needs the room" in msg


def test_stage2_close_never_below_class_peak():
    cmd = ["python3", "stage2_close.py", "run", "--kit", "k"]
    t = {"stage#_close.py:run": dict(peak_gb=195, n=84, suggest_gb=150)}   # a stale low suggestion
    assert G.check(cmd, 400, env={}, table=t)[0] == 195
    assert G.check(cmd, 256, env={}, table=T) == (256, "")             # 256 <= 1.5 x 244
    assert G.check(cmd, 600, env={}, table=T)[0] == 244
    assert G.check(cmd, 100, env={}, table=T)[1].startswith("MEM-WARN")


def test_classes_and_unknowns():
    assert G.command_class(["bash", "-c", "cd /x && python3 -I signoff.py run --kit k"]) == "signoff.py:run"
    assert G.command_class(["python3", "signoff.py", "stage2", "k"]) == "signoff.py:stage#"
    assert G.command_class(["bash", "drc_passes_seeded.sh"]) == "drc_passes_seeded.sh"
    assert G.command_class(["python3", "drc_truth.py"]) == "drc_truth.py"
    assert G.check(["bash", "other.sh"], 500, env={}, table=T) == (500, "")


def test_thin_class_and_missing_table_are_not_lowered():
    assert G.check(["bash", "drc_passes.sh"], 200, env={}, table=T) == (200, "")       # n=4 < MIN_RUNS
    assert G.check(["python3", "drc_truth.py"], 200, env={"OT_SIZES_FLEET": "/nonexistent"}) == (200, "")


def test_unreadable_odb_falls_back_to_class():
    mem, msg = G.check(["python3", "route_bind.py", "check", "--odb", "/nonexistent/x.odb"], 192, env={}, table=T)
    assert mem == 55


def test_ot_run_calls_the_guard_before_admission():
    s = (H / "ot-run").read_text()
    assert s.index("ot_mem_guard") < s.index("_ew = emit_mem_refusal(os.environ")
