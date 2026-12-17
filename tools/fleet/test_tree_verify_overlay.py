"""Exercise the SSH pipeline on two private local trees, including races after admission."""
import hashlib
import json
from pathlib import Path
import shlex
import stat
import tempfile
import unittest
from unittest.mock import patch

import tree_verify as V


class Overlay(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.tree = self.root / "ovl2"
        self.donor = self.root / "full"
        self.external = self.root / "base"
        self.rel = "results/run1/net.odb"
        self.man = ".src-manifest.json"
        for d in [self.tree, self.donor, self.external]:
            (d / "results/run1").mkdir(parents=True)
            (d / self.man).write_text(json.dumps({"files": {self.rel: "x"}}))
        (self.donor / self.rel).write_bytes(b"new")
        self.sends = 0
        self.before_send = lambda: None
        real = V.sh

        def private(host, cmd, **kwargs):
            if host == "D":
                if " | ssh " in cmd:
                    tx, rx = cmd.split(" | ssh ")
                    cmd = tx.replace(str(self.tree), str(self.donor)) + " | (" + shlex.split(rx)[-1] + ")"
                else:
                    tx, sep, rx = cmd.partition(" | (")
                    cmd = tx.replace(str(self.tree), str(self.donor)) + sep + rx
                if "set -o pipefail" in cmd:
                    self.sends += 1
                    self.before_send()
            return real("local", cmd, **kwargs)

        mock = patch.object(V, "sh", private)
        mock.start()
        self.addCleanup(mock.stop)

    def restore(self, *paths):
        return V.restore(str(self.tree), list(paths or [self.rel]), "D", "local")

    def borrow(self, root):
        (root / self.man).unlink()
        (root / self.man).symlink_to(self.external / self.man)

    def test_borrowed_manifest_visible_but_scan_never_authorizes_copy(self):
        self.borrow(self.tree)
        for sc in [V.scan("local", [str(self.root)]), V.scan("local", only=[str(self.tree)])]:
            self.assertEqual(sc[str(self.tree)], [self.rel])
        self.assertEqual(self.restore(), (False, False))
        self.assertFalse((self.tree / self.rel).exists())
        self.assertEqual(self.sends, 0)

    def test_borrowed_donor(self):
        self.borrow(self.donor)
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 0)

    def swap(self):
        (self.tree / "results").rename(self.root / "original")
        (self.tree / "results").symlink_to(self.external / "results")

    def test_symlink_ancestor_and_after_admission_swap(self):
        # External modes deliberately differ from the donor's. Neither chmod
        # u+w nor the cleanup chmod to donor mode is allowed to reach them.
        outside = self.external / "results"
        outside.chmod(0o555)
        self.addCleanup(outside.chmod, 0o755)
        self.before_send = self.swap
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 1)
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 1)
        self.assertEqual(stat.S_IMODE(outside.stat().st_mode), 0o555)
        self.assertFalse((self.external / self.rel).exists())

    def test_root_symlink_blocks_writes(self):
        self.tree.rename(self.root / "old")
        self.tree.symlink_to(self.external)
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 0)

    def test_manifest_swap_before_lock(self):
        self.before_send = lambda: self.borrow(self.tree)
        self.assertEqual(self.restore(), (False, False))
        self.assertFalse((self.tree / self.rel).exists())

    def test_malformed_names_and_donor_link(self):
        for bad in ["/abs", "../base/file", "out/../file", "./file", "a//b", "a\0b"]:
            self.assertEqual(self.restore(bad), (False, False))
        (self.donor / "alias").symlink_to(self.donor / self.rel)
        self.assertEqual(self.restore("alias"), (False, False))
        self.assertEqual(self.sends, 0)

    def required(self):
        sha = hashlib.sha256(b"new").hexdigest()
        return V.check_required(["D", "local"], [(sha, str(self.tree / self.rel))], log=lambda _: None)[0][2]

    def test_required_leaf_link_does_not_replace_or_modify_target(self):
        target = self.external / self.rel
        target.write_bytes(b"old")
        (self.tree / self.rel).symlink_to(target)
        self.assertIn("DEFERRED", self.required())
        self.assertTrue((self.tree / self.rel).is_symlink())
        self.assertEqual(target.read_bytes(), b"old")
        target.unlink()
        self.assertIn("DEFERRED", self.required())
        self.assertEqual(self.sends, 0)

    def test_required_rechecks_old_hash_after_lock(self):
        f = self.tree / self.rel
        f.write_bytes(b"old")
        self.before_send = lambda: f.write_bytes(b"concurrent")
        self.assertEqual(self.required(), "RESTORE-FAILED")
        self.assertEqual(f.read_bytes(), b"concurrent")

    def test_required_parent_swap(self):
        self.before_send = self.swap
        self.assertEqual(self.required(), "RESTORE-FAILED")
        self.assertFalse((self.external / self.rel).exists())

    def test_missing_directories_and_normal_mode_cleanup(self):
        wanted = ["results/a/x", "results/a-bin/-f", self.rel]
        for rel in wanted:
            f = self.donor / rel
            f.parent.mkdir(exist_ok=True)
            f.write_bytes(b"abc")
        (self.donor / "results/a/extra").touch()
        (self.donor / "results/a").chmod(0o555)
        self.addCleanup((self.donor / "results/a").chmod, 0o755)
        self.assertEqual(self.restore(*wanted), (True, True))
        self.assertFalse((self.tree / "results/a/extra").exists())
        self.assertEqual(stat.S_IMODE((self.tree / "results/a").stat().st_mode), 0o555)
        self.addCleanup((self.tree / "results/a").chmod, 0o755)
        for rel in wanted:
            self.assertEqual((self.tree / rel).read_bytes(), b"abc")

    def test_active_python_receiver(self):
        import fcntl
        import os
        fd = os.open(self.tree, os.O_DIRECTORY)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        self.assertIn("active restore receiver", V.admission(str(self.tree), [self.rel], "D", "local"))
        self.assertEqual(self.sends, 0)

    def test_donor_link_swap_refused_and_modes_restored(self):
        parent = self.tree / "results/run1"
        donor_parent = self.donor / "results/run1"
        target = self.external / self.rel
        target.write_bytes(b"external")

        def swap_file():
            (self.donor / self.rel).unlink()
            (self.donor / self.rel).symlink_to(target)
            donor_parent.chmod(0o555)
            self.addCleanup(donor_parent.chmod, 0o755)

        self.before_send = swap_file
        parent.chmod(0o555)
        self.addCleanup(parent.chmod, 0o755)
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 1)
        self.assertFalse((self.tree / self.rel).is_symlink())
        self.assertFalse((self.tree / self.rel).exists())
        self.assertEqual(stat.S_IMODE(parent.stat().st_mode), 0o555)

    def test_concurrent_file_kept(self):
        target = self.tree / self.rel
        self.before_send = lambda: target.write_bytes(b"concurrent")
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(target.read_bytes(), b"concurrent")
        self.assertEqual(list(target.parent.iterdir()), [target])

    def test_sealed_root_top_level_and_first_directory(self):
        (self.donor / "top").write_bytes(b"top")
        (self.donor / "first").mkdir()
        (self.donor / "first/f").write_bytes(b"f")
        self.tree.chmod(0o555)
        self.addCleanup(self.tree.chmod, 0o755)
        self.assertEqual(self.restore("top", "first/f"), (True, True))
        self.assertEqual((self.tree / "top").read_bytes(), b"top")
        self.assertEqual((self.tree / "first/f").read_bytes(), b"f")
        self.assertEqual(stat.S_IMODE(self.tree.stat().st_mode), 0o555)
        self.assertEqual(self.restore("alias"), (False, False))
        self.assertEqual(stat.S_IMODE(self.tree.stat().st_mode), 0o555)

    def test_late_donor_root_swap(self):
        (self.external / self.rel).write_bytes(b"external")
        def swap_root():
            self.donor.rename(self.root / "saved")
            self.donor.symlink_to(self.external)
        self.before_send = swap_root
        self.tree.chmod(0o555)
        self.addCleanup(self.tree.chmod, 0o755)
        self.assertEqual(self.restore(), (False, False))
        self.assertEqual(self.sends, 1)
        self.assertFalse((self.tree / self.rel).exists())
        self.assertEqual(stat.S_IMODE(self.tree.stat().st_mode), 0o555)

    def test_late_donor_directory_swap(self):
        (self.external / self.rel).write_bytes(b"external")
        def swap_directory():
            (self.donor / "results").rename(self.root / "saved")
            (self.donor / "results").symlink_to(self.external / "results")
        self.before_send = swap_directory
        self.assertEqual(self.restore(), (False, False))
        self.assertFalse((self.tree / self.rel).exists())

    def test_late_donor_manifest_swap(self):
        self.before_send = lambda: self.borrow(self.donor)
        self.assertEqual(self.restore(), (False, False))
        self.assertFalse((self.tree / self.rel).exists())

    def test_required_matching_links_are_not_files(self):
        (self.external / self.rel).write_bytes(b"new")
        (self.tree / self.rel).symlink_to(self.external / self.rel)
        self.assertEqual(V.sums("local", str(self.tree), [self.rel]), {})
        self.assertIn("DEFERRED", self.required())
        self.swap()
        self.assertEqual(V.sums("local", str(self.tree), [self.rel]), {})
        self.assertIn("DEFERRED", self.required())
        self.assertEqual(self.sends, 0)

    def test_skip_complete_borrowed_donor(self):
        self.borrow(self.donor)
        full = V.scan("local", only=[str(self.donor)])
        self.assertEqual(full[str(self.donor)], [])
        scans = {"R": {str(self.donor): [self.rel]}, "B": full}
        self.assertIsNone(V.pick_donor(str(self.donor), scans, "R"))
        scans["D"] = {str(self.donor): []}
        self.assertEqual(V.pick_donor(str(self.donor), scans, "R"), "D")
