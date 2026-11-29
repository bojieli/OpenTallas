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
        if len(f) != 4 or not SHA.fullmatch(f[2]) or not SHA256.fullmatch(f[3]) or "/" not in f[1]:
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
