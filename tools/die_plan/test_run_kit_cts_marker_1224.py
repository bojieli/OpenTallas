"""CTS-MARKER 12-24 (COORD, PR-REVIEW #1091): run_kit.sh stamps /work/4_cts.stage ("stage=<1|2> odb_mtime=<mtime of 4_cts.odb>") AFTER the last hook of the CTS block (tapbal fallback,
private_leaf and tt_setup_repair rewrite 4_cts.odb), with the FINAL mtime, and only when its own cts step wrote 4_cts.odb; a step that left an existing 4_cts.odb alone (resume)
never stamps its stage on it.  The real RUN_KIT lines run in bash on a temp kit with a fake `M` (no tool, no signal, no process scan)."""
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys  # noqa: E402

RK = gen_phys.RUN_KIT.splitlines()


def pick(pred):
    got = [l for l in RK if pred(l)]
    assert len(got) == 1, len(got)
    return got[0]


def unesc(t, w):
    return t.replace("/work", str(w)).replace("\\$", "$").replace('\\"', '"').rstrip("\\").strip()


def run(tmp_path, s1, make_odb, pre_existing=False, hook=False, skip_block=False, pregrt=False):
    w = tmp_path / "work"
    d = w / "run/results/asap7/x/base"
    d.mkdir(parents=True)
    if pre_existing:
        (d / "4_cts.odb").write_text("old")
        os.utime(d / "4_cts.odb", (1000, 1000))
    cb = unesc(pick(lambda l: l.lstrip().startswith("CTSRAN=1; CB=")), w)
    cts = unesc(pick(lambda l: l.lstrip().startswith("\\$M cts SKIP_CTS_REPAIR_TIMING=")), w).replace("$M cts", "M cts")
    cm = unesc(pick(lambda l: l.lstrip().startswith("CM=")), w)
    stamp = unesc(pick(lambda l: "4_cts.stage" in l), w)
    cts_cmd = "sleep 1.1; echo new > %s/4_cts.odb" % d if make_odb else "true"
    hook_cmd = "sleep 1.1; echo hooked > %s/4_cts.odb" % d if hook else "true"        # tapbal fallback / private_leaf / tt_setup_repair rewrite the odb after cts
    pg_cmd = "sleep 1.1; echo pregrt > %s/4_cts.odb" % d if pregrt else "true"          # OT_PREGRT_FF_HOLD replaces the odb after the lint join, still before the stamp
    body = "%s\n%s\n%s\n%s\n%s\n%s\n" % (cb, cts, cm, hook_cmd, pg_cmd, stamp)
    if skip_block:
        body = "%s\n%s\n" % (hook_cmd, stamp)                                            # the CTS block was not entered (goal before cts)
    script = "M() { %s; }\nrc=0\nOT_S1=%s\n%s" % (cts_cmd, s1, body)
    r = subprocess.run(["bash", "-c", script], capture_output=True, text=True, timeout=60, cwd=tmp_path)
    return r, w / "4_cts.stage", d / "4_cts.odb"


def mt(odb):
    return int(odb.stat().st_mtime)


def test_a_stage_1_cts_writes_a_stage_1_marker_with_the_odb_mtime(tmp_path):
    r, mk, odb = run(tmp_path, "1", True)
    assert r.returncode == 0, (r.stdout, r.stderr)
    assert mk.read_text().split() == ["stage=1", "odb_mtime=%d" % mt(odb)]


def test_a_stage_2_cts_writes_a_stage_2_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", True)
    assert mk.read_text().split() == ["stage=2", "odb_mtime=%d" % mt(odb)]


def test_a_hook_that_rewrites_the_odb_after_the_cts_step_still_matches_the_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", True, hook=True)
    assert odb.read_text().strip() == "hooked"
    assert mk.read_text().split() == ["stage=2", "odb_mtime=%d" % mt(odb)], "the marker must carry the mtime AFTER the last hook"


def test_the_pregrt_ff_hold_rewrite_of_the_odb_still_matches_the_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", True, hook=True, pregrt=True)
    assert odb.read_text().strip() == "pregrt"
    assert mk.read_text().split() == ["stage=2", "odb_mtime=%d" % mt(odb)]


def test_a_cts_step_that_left_the_existing_odb_alone_writes_no_marker(tmp_path):
    r, mk, odb = run(tmp_path, "", False, pre_existing=True)
    assert not mk.exists() and mt(odb) == 1000


def test_hooks_rewriting_an_odb_the_cts_step_did_not_write_never_stamp_stage_2_on_it(tmp_path):
    """make cts was a no-op on an existing (stage-1) odb and a later hook rewrote it: its stage is not this run's"""
    r, mk, odb = run(tmp_path, "", False, pre_existing=True, hook=True)
    assert not mk.exists()


def test_a_block_that_was_not_entered_never_stamps_an_existing_odb(tmp_path):
    r, mk, odb = run(tmp_path, "", False, pre_existing=True, hook=True, skip_block=True)
    assert not mk.exists()


def test_the_stamp_sits_after_every_hook_that_rewrites_the_odb_and_before_the_post_cts_join():
    idx = lambda tok: [k for k, l in enumerate(RK) if tok in l]
    stamp = idx("4_cts.stage")
    assert len(stamp) == 1
    start = idx("CTSRAN=1; CB=")[0]
    for tok in ("OT_TAPBAL_FALLBACK", "$PL4.pl", "tt_setup_repair.tcl", "pregrt_ff_hold.tcl"):
        inside = [k for k in idx(tok) if start < k < stamp[0] + 3]       # the CTS block's own hooks (later blocks name the same tools)
        assert inside, tok
        assert min(inside) < stamp[0], (tok, inside, stamp)
        assert all(k < stamp[0] for k in inside if k < stamp[0] + 1), (tok, inside, stamp)
    assert RK[stamp[0] + 1].startswith("  HM=; if "), "the stamp is the last line that can rewrite 4_cts.odb: the hold-margin read follows it"


def test_no_writer_of_the_odb_runs_between_the_stamp_and_the_global_route_step():
    """every writer of 4_cts.odb between the CTS step and global route (tapbal, private_leaf, tt_setup cts, pregrt_ff_hold) is above the stamp; a new one below it fails here"""
    stamp = [k for k, l in enumerate(RK) if "4_cts.stage" in l][0]
    grt = [k for k, l in enumerate(RK) if "grt CORNER=BC CORNERS=bc HOLD_SLACK_MARGIN" in l and k > stamp][0]
    writers = ("openroad", "mv -f", "cp -p", "cp -f", "cp ", " > $C", "sqlite", "$M ")
    for k in range(stamp + 1, grt):
        line = RK[k]
        for w in writers:
            if w in line.replace("\\$", "$").replace("$M print-OT_HOLD_FF_MARGIN", ""):
                assert False, "line %d runs %r between the stamp and global route (a possible 4_cts.odb writer): move the stamp after it or allow it here: %s" % (k, w, line[:140])
