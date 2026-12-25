"""TOOLFIX 12-23: releases.d/*.txt releases dead kit arms from the automatic KIT RULE of ot_input_holder (everything below the released path, nothing from paths.d or the auto-export hold);
the holder closes its descriptors so ot-delete sees no process.  Real kit trees, real descriptors."""
import os
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import ot_input_holder as H  # noqa: E402

LANE = "claude/HEAD-LEP0N"


def make_kit(root, rel, age_h=1):
    k = root / "opentallas-scratch2" / rel
    (k / "run/results/asap7/x/base").mkdir(parents=True)
    cfg = k / "config.mk"
    cfg.write_text("x\n")
    t = time.time() - age_h * 3600
    os.utime(cfg, (t, t))
    return str(k)


def test_a_released_arm_and_everything_below_it_leaves_the_kit_rule_and_the_fds_close(tmp_path):
    arm = make_kit(tmp_path, f"{LANE}/arm_D/gen/hd_x")                 # a new kit (config.mk 1 h old): held by the kit rule
    other = make_kit(tmp_path, f"{LANE}/arm_E/gen/hd_y")
    kits = H.route_kits(roots=[str(tmp_path / "opentallas-scratch2")])
    assert arm in kits and other in kits
    held = {}
    want, gone = H.want_with_kits({}, kits, {})
    H.sync(held, want)
    assert arm in held and other in held
    released = {str(tmp_path / "opentallas-scratch2" / LANE / "arm_D"): "dead"}
    want, gone = H.want_with_kits({}, kits, released)
    H.sync(held, want)
    assert gone == [arm] and arm not in held and other in held         # D's gen/* is below the released arm: its fd is closed; the other arm stays held
    for fd in held.values():
        os.close(fd)


def test_read_releases_takes_only_scratch_claude_paths_and_comments_are_ignored(tmp_path):
    (tmp_path / "a.txt").write_text("# note\n/srv/opentallas-scratch2/claude/L/arm\tdead\n/etc/passwd\n/srv/opentallas-scratch2/claude/L/../x\n/srv/opentallas-scratch2/claude\n\n")
    assert H.read_releases(str(tmp_path)) == {"/srv/opentallas-scratch2/claude/L/arm": "dead"}
    assert H.read_releases(str(tmp_path / "missing")) == {}


def test_a_paths_d_hold_and_an_auto_export_hold_are_never_released():
    kits = {"/srv/opentallas-scratch2/claude/L/arm/gen/k": "new kit", "/srv/opentallas-scratch2/claude/L/arm/exp": "auto-export pending"}
    want = {"/srv/opentallas-scratch2/claude/L/arm/gen/k": "wave.txt"}            # also listed explicitly in paths.d
    w, gone = H.want_with_kits(dict(want), kits, {"/srv/opentallas-scratch2/claude/L/arm": "dead"})
    assert "/srv/opentallas-scratch2/claude/L/arm/gen/k" in w and w["/srv/opentallas-scratch2/claude/L/arm/gen/k"] == "wave.txt"
    assert "/srv/opentallas-scratch2/claude/L/arm/exp" in w and gone == []


def test_a_release_names_a_path_not_a_prefix_of_a_name():
    kits = {"/srv/opentallas-scratch2/claude/L/arm_D2/gen/k": "new kit"}
    w, gone = H.want_with_kits({}, kits, {"/srv/opentallas-scratch2/claude/L/arm_D": "dead"})
    assert gone == [] and "/srv/opentallas-scratch2/claude/L/arm_D2/gen/k" in w      # arm_D does not release arm_D2


def test_hold_reads_releases_next_to_paths_d(tmp_path):
    src = (Path(H.__file__)).read_text()
    assert "want, gone = want_with_kits(want, kits, read_releases(rel_dir))" in src
    assert '"releases.d")' in src
