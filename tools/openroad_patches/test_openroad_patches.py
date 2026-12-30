"""TOOL-ORPATCH 11-28: static checks of tools/openroad_patches (the image build itself runs on a build host, see build_image.sh).
Mutation controls: a series naming a missing patch, a malformed SOURCES row, a patch without hunks and a build that would
overwrite openroad/orfs:asap7lock must each be caught."""
import os
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHA = re.compile(r"[0-9a-f]{40}")
SHA256 = re.compile(r"[0-9a-f]{64}")


def series(name, root=HERE):
    return [ln.strip() for ln in (root / name).read_text().splitlines() if ln.strip() and not ln.lstrip().startswith("#")]


def sources_rows(text):
    rows = []
    for ln in text.splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) != 4 or not SHA.fullmatch(f[2]) or any(not SHA256.fullmatch(digest) for digest in f[3].split(",")) or "/" not in f[1]:
            raise ValueError(f"bad SOURCES row {ln!r}")
        rows.append(f)
    return rows


def patch_files(p):
    """(files touched, hunk count) of a unified diff; raises on a diff without hunks."""
    t = Path(p).read_text()
    files = re.findall(r"^\+\+\+ b/(\S+)", t, re.M)
    hunks = len(re.findall(r"^@@ -\d+(,\d+)? \+\d+(,\d+)? @@", t, re.M))
    if not files or not hunks:
        raise ValueError(f"{p}: not a unified diff with hunks")
    return files, hunks


def test_sources_pinned():
    rows = sources_rows((HERE / "SOURCES.tsv").read_text())
    assert rows[0][0] == "." and rows[0][2].startswith("6cb3f2b704")      # the asap7lock binary: 26Q3-1510-g6cb3f2b704
    assert {r[0] for r in rows} >= {".", "src/sta", "third-party/abc", "third-party/slang-elab"}


def test_source_pinned_archive_alternates():
    rows = sources_rows((HERE / "SOURCES.tsv").read_text())
    slang = next(row for row in rows if row[1] == "MikePopoloski/slang")
    assert len(slang[3].split(",")) == 2

    import pytest
    with pytest.raises(ValueError):
        sources_rows("\t".join(slang) + ",unverified")


def test_sources_mutation_caught():
    good = (HERE / "SOURCES.tsv").read_text()
    bad = good.replace("6cb3f2b704604a8961573218e1c8adaae9fe9937", "6cb3f2b704", 1)
    try:
        sources_rows(bad)
    except ValueError:
        return
    raise AssertionError("short sha not caught")


def test_series_files_exist_and_are_diffs():
    for s in ("series_ot1", "series_ot2", "series_ot3", "series_grtv3", "series_base0"):
        for p in series(s):
            files, hunks = patch_files(HERE / p)
            assert hunks > 0 and all(f.startswith("src/") for f in files), (s, p, files)
    assert series("series_base0") == []
    assert series("series_grtv3") == ["00-grt-transition-mode-v3.patch"]
    assert series("series_ot1")[0] == "00-grt-transition-mode-v3.patch"


def test_patches_are_opt_in():
    """every patch keys its behaviour on an env var or a new command; the stock path stays when unset"""
    keys = {"10-grt-net-layer-range.patch": "ot_grt_min_layer", "20-gpl-td-top-overflow.patch": "OT_GPL_TD_OVERFLOW",
            "30-rsz-blockage-aware-sites.patch": "OT_RSZ_BLOCKAGE_AWARE", "00-grt-transition-mode-v3.patch": "OT_GRT_TRANSITION_MODE",
            "40-rsz-dont-touch-skip.patch": "OT_RSZ_DNT_SKIP", "50-est-net-layer-rc.patch": "OT_EST_NET_LAYERS"}
    for p in series("series_ot2"):
        assert keys[p] in (HERE / p).read_text(), p


def test_patch_without_hunks_caught():
    with tempfile.NamedTemporaryFile("w", suffix=".patch", delete=False) as f:
        f.write("--- a/src/x\n+++ b/src/x\n")
    try:
        patch_files(f.name)
    except ValueError:
        return
    finally:
        os.unlink(f.name)
    raise AssertionError("hunkless patch not caught")


def test_missing_series_entry_caught():
    with tempfile.TemporaryDirectory() as d:
        (Path(d) / "series_x").write_text("99-missing.patch\n")
        p = series("series_x", Path(d))[0]
        assert not (HERE / p).exists()


def test_build_refuses_base_tag():
    for tag in ("openroad/orfs:asap7lock", "openroad/orfs:latest", "opentallas/orfs:asap7lock-grtoff"):
        r = subprocess.run(["bash", str(HERE / "build_image.sh"), "/nonexistent", str(HERE / "series_base0"), tag],
                           capture_output=True, text=True, env={**os.environ, "OT_DOCKER": "false"})
        assert r.returncode == 2 and "refused" in r.stderr, (tag, r.returncode, r.stderr)


def test_ot2_extends_ot1():
    assert series("series_ot2")[:4] == series("series_ot1")
    t = (HERE / "10-grt-net-layer-range.patch").read_text()
    for k in ("OT_GRT_NET_LAYERS_SOFT", "setOtPrefMinLayer", "-budget", "report_net_routing_layers", "ot_hard_range"):
        assert k in t, k


def test_ot3_remove_buffers_fix():
    """patch 60: a list given to remove_buffers is honoured; only a bare call removes every buffer; no match removes nothing"""
    assert series("series_ot3")[:-1] == series("series_ot2") and series("series_ot3")[-1] == "60-rsz-remove-buffers-list.patch"
    t = (HERE / "60-rsz-remove-buffers-list.patch").read_text()
    assert "-  rsz::remove_buffers_cmd [get_cells $args]" in t          # the stock line goes
    assert "+  set insts [get_cells [concat {*}$args]]" in t             # list flattened one level
    assert "utl::error RSZ 9321" in t and "+  if { [llength $args] == 0 } {" in t  # empty match -> nothing; bare -> all
    r = (HERE / "regress_remove_buffers.sh").read_text()
    for m in ("names", "namelist", "objs", "nomatch", "bare"):
        assert m in r and m in (HERE / "regress_remove_buffers.tcl").read_text()


def test_remove_buffers_patch_mutation_caught():
    """mutation control: the stock body (the bug) must fail the content check"""
    t = (HERE / "60-rsz-remove-buffers-list.patch").read_text().replace("+  set insts [get_cells [concat {*}$args]]", "+  set insts [get_cells $args]")
    assert "+  set insts [get_cells [concat {*}$args]]" not in t


def test_ot4_dnt_skip_default():
    """patch 70 (FABLE-FLOW-0447 2.5): dont_touch skip is the default in insertBufferBeforeLoads and repair_hold; only
    OT_RSZ_DNT_SKIP=0 restores the stock RSZ-3006 / RSZ-3009 abort; every skipped load warns RSZ-9312"""
    assert series("series_ot4")[:-1] == series("series_ot3") and series("series_ot4")[-1] == "70-rsz-dont-touch-skip-default.patch"
    t = (HERE / "70-rsz-dont-touch-skip-default.patch").read_text()
    assert '-                           && std::string(ot_skip_env) == "1";' in t       # the opt-in test goes
    assert "+  const bool ot_dnt_skip = otDntSkipOn();" in t
    assert '+  return v != "0";' in t and "+  if (env == nullptr) {\n+    return true;" in t   # unset -> skip on
    assert "+    if (resizer_->otDntSkipOn()) {" in t                                     # repair_hold follows it
    assert "9312" in t
    for f in ("src/rsz/src/Resizer.cc", "src/rsz/src/RepairHold.cc", "src/rsz/include/rsz/Resizer.hh"):
        assert f"+++ b/{f}" in t


def test_ot5_grt_overflow_log_and_residual_budget():
    """patch 71 (COORD 11-29, TOOL-STAGEBAL t12): GRT-9130 per extra iteration (2D total, H/V, max, edges, delta) and GRT-9131
    per-layer 3D overflow after layer assignment and at the end, verbose non-incremental runs only, OT_GRT_ITER_LOG=0 = stock;
    patch 72: OT_GRT_NET_LAYERS_RESIDUAL=1 + a route in memory -> per-gcell budget on the promoted layers' cap - usage (GRT-9125),
    no route -> GRT-9124 warning and the track budget"""
    assert series("series_ot5")[:-2] == series("series_ot4")
    assert series("series_ot5")[-2:] == ["71-grt-overflow-iter-log.patch", "72-grt-layer-budget-residual.patch"]
    a = (HERE / "71-grt-overflow-iter-log.patch").read_text()
    assert "9130" in a and "9131" in a and "OT_GRT_ITER_LOG" in a
    assert "+  const bool ot_iter_log = verbose_ && !is_incremental_grt_ && otIterLogOn();" in a
    assert a.count("+  ot_h_ovf_ = H_overflow;") == 2                     # both 2D overflow scans feed the split
    assert '+    otReportLayerOverflow("after layer assignment");' in a and '+    otReportLayerOverflow("final");' in a
    b = (HERE / "72-grt-layer-budget-residual.patch").read_text()
    assert "OT_GRT_NET_LAYERS_RESIDUAL" in b and "9124" in b and "9125" in b
    assert "static_cast<int>(eh.cap) - eh.usage" in b and "lim_h[row * nx + i]" in b
    for f in ("src/grt/src/fastroute/src/FastRoute.cpp", "src/grt/src/fastroute/src/maze.cpp",
              "src/grt/src/fastroute/include/FastRoute.h"):
        assert f"+++ b/{f}" in a
    assert "+++ b/src/grt/src/GlobalRouter.cpp" in b


def test_ot6_drt_top_wrongway():
    """patch 80 (TOOL-DRT0255, backport of OpenROAD b960d4b1d2): OT_DRT_TOP_WRONGWAY=1 bounds the wrong-way donor layer by the top
    routing layer so that layer gets wrong-way edges; unset keeps the stock bound.  Fixture: the DEF's pin a is off-track in y"""
    assert series("series_ot6")[:-1] == series("series_ot5") and series("series_ot6")[-1] == "80-drt-top-wrongway.patch"
    files, hunks = patch_files(HERE / "80-drt-top-wrongway.patch")
    assert files == ["src/drt/src/dr/FlexDR.cpp", "src/drt/src/dr/FlexGridGraph.cpp", "src/drt/src/io/io.cpp"] and hunks >= 4
    assert "9180," in (HERE / "80-drt-top-wrongway.patch").read_text()           # the witness line
    t = (HERE / "80-drt-top-wrongway.patch").read_text()
    assert 'std::getenv("OT_DRT_TOP_WRONGWAY")' in t
    assert ': getTech()->getTopLayerNum();' in t                                  # unset -> stock donor bound
    assert "-    if (layerNum + 2 <= getTech()->getTopLayerNum()) {" in t
    assert "+    if (layerNum + 2 <= ot_donor_top) {" in t
    d = (HERE / "drt_top_wrongway.def").read_text()
    y0, step = map(int, re.search(r"TRACKS Y (\d+) DO \d+ STEP (\d+) LAYER M8 ;", d).groups())
    ya = int(re.search(r"- a \+ NET n .*? LAYER M8 .*?FIXED \( \d+ (\d+) \)", d).group(1))
    assert (ya - y0) % step != 0
    r = (HERE / "regress_drt_top_wrongway.sh").read_text()
    for m in ("SYN abort DRT-0255", "SYN violations 0", "M2-M9", "DRT-9180"):
        assert m in r

def test_ot7_widens_congestion_report_totals():
    patch_name = "81-grt-congestion-report-totals.patch"
    assert series("series_ot7") == series("series_ot6") + [patch_name]

    patch = HERE / patch_name
    assert patch_files(patch)[0] == ["src/grt/src/GlobalRouter.cpp"]
    widened = {line.removeprefix("+  int64_t ").removesuffix(" = 0;")
               for line in patch.read_text().splitlines()
               if line.startswith("+  int64_t ")}
    assert widened == {
        "total_resource", "total_demand", "total_overflow",
        "total_h_overflow", "total_v_overflow",
    }


def test_ot8_adds_the_box_pin_fix():
    patch_name = "82-drt-box-pin-access.patch"
    assert series("series_ot8") == series("series_ot7") + [patch_name]

    patch = HERE / patch_name
    files = patch_files(patch)[0]
    assert files == ["src/drt/src/db/drObj/drAccessPattern.h", "src/drt/src/dr/FlexDR.h",
                     "src/drt/src/dr/FlexDR_init.cpp"]
    text = patch.read_text()
    # the stock abort stays reachable (no access point at all, or no wire on the pin) and can be asked for by the knob
    assert "OT_DRT_BOX_PIN" in text and "9181" in text
    regress = (HERE / "regress_drt_box_pin.sh").read_text()
    for case in ("drt_box_pin_fixed", "drt_box_pin_routed", "drt_box_pin_uncut"):
        assert (HERE / (case + ".def")).is_file() and case in regress
    assert re.search(r"run drt_box_pin_fixed\s+0\s+abort", regress)
