"""TOOLFIX 12-23: snapshots on a host share unchanged files as hard links.  Measured: with `rsync -a --link-dest` 0 % of the files were shared (a fresh checkout has a new mtime for every
file); rsync_mode(prev) drops -t and compares checksums, so the same bytes are linked to the previous snapshot's inode.  Runs the real rsync locally with the same options."""
import importlib.machinery
import importlib.util
import os
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
loader = importlib.machinery.SourceFileLoader("ots_link", str(HERE / "ot-tools-sync"))
spec = importlib.util.spec_from_loader("ots_link", loader)
ots = importlib.util.module_from_spec(spec)
loader.exec_module(ots)


def tree(root, files, mtime):
    for rel, body in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body)
        os.utime(p, (mtime, mtime))


def copy(src, dst, prev, top="tools"):
    link = ["--link-dest", str(prev) + "/"] if prev else []
    subprocess.run(["rsync", *ots.rsync_mode(prev), "--relative", *link, f"{src}/./{top}", f"{dst}/"], check=True)


def test_unchanged_files_are_hard_linked_to_the_previous_snapshot_and_changed_ones_are_not(tmp_path):
    a_src, b_src = tmp_path / "srcA", tmp_path / "srcB"
    tree(a_src, {"tools/x.py": "same\n", "tools/y.py": "old\n", "tools/z.sh": "keep\n"}, 1_000_000)
    tree(b_src, {"tools/x.py": "same\n", "tools/y.py": "new!\n", "tools/z.sh": "keep\n"}, 2_000_000)      # a fresh checkout: every mtime differs
    a_dst, b_dst = tmp_path / "A", tmp_path / "B"
    copy(a_src, a_dst, None)
    copy(b_src, b_dst, a_dst)
    ino = lambda root, rel: (root / rel).stat().st_ino
    assert ino(a_dst, "tools/x.py") == ino(b_dst, "tools/x.py") and ino(a_dst, "tools/z.sh") == ino(b_dst, "tools/z.sh")       # linked
    assert ino(a_dst, "tools/y.py") != ino(b_dst, "tools/y.py") and (b_dst / "tools/y.py").read_text() == "new!\n"              # changed: its own bytes
    assert (a_dst / "tools/y.py").read_text() == "old\n"                                                                      # the older snapshot is untouched


def test_the_old_options_linked_nothing_which_is_the_measured_bug(tmp_path):
    a_src, b_src = tmp_path / "srcA", tmp_path / "srcB"
    tree(a_src, {"tools/x.py": "same\n"}, 1_000_000)
    tree(b_src, {"tools/x.py": "same\n"}, 2_000_000)
    a_dst, b_dst = tmp_path / "A", tmp_path / "B"
    subprocess.run(["rsync", "-a", "--relative", f"{a_src}/./tools", f"{a_dst}/"], check=True)
    subprocess.run(["rsync", "-a", "--relative", "--link-dest", str(a_dst) + "/", f"{b_src}/./tools", f"{b_dst}/"], check=True)
    assert (a_dst / "tools/x.py").stat().st_ino != (b_dst / "tools/x.py").stat().st_ino


def test_the_first_copy_on_a_host_is_plain_archive_and_host_sync_uses_rsync_mode():
    assert ots.rsync_mode(None) == ["-a"] and ots.rsync_mode("abc123abc123") == ["-rlpgoD", "--checksum", "--chmod=Du+w"]
    src = (HERE / "ot-tools-sync").read_text()
    assert 'args = ["rsync", *rsync_mode(prev), "--relative"' in src


def test_snapshots_are_made_read_only_after_the_copy_and_an_existing_snapshot_is_never_modified_in_place():
    src = (HERE / "ot-tools-sync").read_text()
    assert "chmod -R a-w {D}/.{name}.partial/* && mv -T {D}/.{name}.partial {D}/{name}" in src          # read-only for everyone, then the rename
    assert "test -e {D}/{name} && echo EXISTS" in src and '"EXISTS" in r.stdout' in src                  # a dir without a manifest: refused
    assert "never modified in place" in src and "FOR rt SNAPSHOTS ONLY" in rsync_doc()


def rsync_doc():
    return ots.rsync_mode.__doc__


def test_sealed_trees_with_two_sibling_directories_copy_with_a_previous_snapshot(tmp_path):
    """the 12-23 promotion failure, reproduced on the hub (rsync 3.4.1, tmpfs and xfs): `rsync -rlpgoD --checksum --link-dest` into an existing writable directory fails
    `mkdir <dir>/<second sub-directory>: Permission denied` (rc 23) when the source tree is sealed (a-w) and has TWO OR MORE sibling directories (the real
    physical/common_flow has stack13 and stack14); one sub-directory copies fine.  Red without --chmod=Du+w on rsync 3.4.x; the dev rsync 3.2.8 never fails (stated)."""
    for name in ("src", "prev", "dst"):
        (tmp_path / name / "physical" / "common_flow").mkdir(parents=True)
    for d in ("stack13", "stack14"):
        for name in ("src", "prev"):
            (tmp_path / name / "physical" / "common_flow" / d).mkdir()
            (tmp_path / name / "physical" / "common_flow" / d / "s.json").write_text(d)
    subprocess.run(["chmod", "-R", "a-w", str(tmp_path / "src"), str(tmp_path / "prev")], check=True)
    try:
        r = subprocess.run(["rsync", *ots.rsync_mode("prev"), "--relative", "--link-dest", str(tmp_path / "prev") + "/", "./physical/common_flow", str(tmp_path / "dst") + "/"],
                           cwd=tmp_path / "src", capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        a = (tmp_path / "prev/physical/common_flow/stack14/s.json").stat().st_ino
        assert a == (tmp_path / "dst/physical/common_flow/stack14/s.json").stat().st_ino        # still hard-linked
    finally:
        subprocess.run(["chmod", "-R", "u+w", str(tmp_path)], check=True)
