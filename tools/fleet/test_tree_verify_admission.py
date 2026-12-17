import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import tree_verify as V


class TestAdmission(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = directory.name
        self.name = "sub file"
        with open(os.path.join(self.root, self.name), "w") as f:
            f.write("retained")

    def test_held_before_rpc(self):
        with tempfile.NamedTemporaryFile(mode="w") as f:
            f.write("epyc8 DISK-SPACE\n")
            f.flush()
            with patch.object(V.os.path, "expanduser", return_value=f.name), patch.object(V, "sh") as rpc:
                self.assertEqual(V.restore(self.root, [self.name], "D", "epyc8"), (False, False))
                rpc.assert_not_called()

    def test_stale_refused_before_write(self):
        self.assertIn("stale scan", V.admission(self.root, [self.name], "local", "local"))

    def test_no_space(self):
        real = V.sh

        def override_size(host, cmd, **kwargs):
            if host == "donor":
                return subprocess.CompletedProcess(cmd, 0, stdout=str(2**63))
            return real(host, cmd, **kwargs)

        with patch.object(V, "sh", override_size):
            self.assertIn("disk reserve", V.admission(self.root, [self.name], "donor", "local"))

    def test_prior_receiver(self):
        p = subprocess.Popen(["tar", "-C", self.root, "-xpf", "-"], stdin=subprocess.PIPE, stderr=subprocess.DEVNULL)
        try:
            self.assertIn("active tar receiver", V.admission(self.root, [self.name], "local", "local"))
        finally:
            p.communicate(b"\0" * 1024, timeout=5)

    def test_required_respects_admission_for_missing_and_different(self):
        for old in ["", "c" * 64]:
            def probe(host, cmd):
                self.assertTrue(cmd.startswith("sha256sum "))
                return subprocess.CompletedProcess(cmd, 0, stdout="a" * 64 if host == "D" else old)

            with patch.object(V, "sh", probe), patch.object(V, "admission", return_value="host held"):
                state = V.check_required(["D", "R"], [("a" * 64, "/missing/file")], log=lambda _: None)
                self.assertEqual(state, [("R", "/missing/file", "DEFERRED: host held")])

    def test_required_transfer_to_absent_parent_then_repair(self):
        import hashlib
        import shlex
        real = V.sh
        target = os.path.join(self.root, "absent")
        filename = os.path.join(target, self.name)

        def private(host, cmd, **kwargs):
            if host == "D":
                if " | ssh " in cmd:
                    send, receive = cmd.split(" | ssh ")
                    cmd = send.replace(target, self.root) + " | (" + shlex.split(receive)[-1] + ")"
                else:
                    cmd = cmd.replace(target, self.root)
            return real("local", cmd, **kwargs)

        with patch.object(V, "sh", private):
            for content in (b"retained", b"new value"):
                with open(os.path.join(self.root, self.name), "wb") as f:
                    f.write(content)
                sha = hashlib.sha256(content).hexdigest()
                states = V.check_required(["D", "local"], [(sha, filename)], log=lambda _: None)
                self.assertEqual(states, [("local", filename, "RESTORED from D")])
