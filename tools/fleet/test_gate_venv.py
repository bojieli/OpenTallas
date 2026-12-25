import subprocess, unittest
import gate_venv as G


class R:
    def __init__(self, rc): self.returncode = rc


class T(unittest.TestCase):
    def test_copies_from_a_donor_only_to_hosts_without_it(self):
        have = {"epyc8": True, "epyc9": False, "epyc13": False}
        relays = []
        def run(h, cmd, timeout=300):
            if "import pytest, xdist" in cmd:
                return R(0 if have[h] else 1)
            return R(1)
        def relay(cmd, timeout=600):
            relays.append(cmd)
            target = cmd.split("|")[1].split("ControlPath=none ")[1].split()[0]
            have[target] = True
            return R(0)
        out = G.ensure(["epyc8", "epyc9", "epyc13"], run=run, relay=relay, log=lambda *_: None)
        self.assertEqual(out, [("epyc9", "copied from epyc8"), ("epyc13", "copied from epyc8")])
        self.assertEqual(len(relays), 2)

    def test_copy_is_relayed_through_this_machine_never_ssh_from_the_donor(self):
        # R78 C1: the donor cannot resolve the hub alias of the target ('Could not resolve hostname intel3', rc 255)
        have = {"epyc8": True, "intel3": False}
        seen = {"donor_cmds": [], "relay": []}
        def run(h, cmd, timeout=300):
            if "import pytest, xdist" in cmd:
                return R(0 if have[h] else 1)
            seen["donor_cmds"].append((h, cmd))
            return R(1)
        def relay(cmd, timeout=600):
            seen["relay"].append(cmd)
            have["intel3"] = True
            return R(0)
        G.ensure(["epyc8", "intel3"], run=run, relay=relay, log=lambda *_: None)
        self.assertEqual(seen["donor_cmds"], [])
        left, right = seen["relay"][0].split(" | ")
        self.assertIn("epyc8", left)
        self.assertIn("tar -C", left)
        self.assertIn("intel3", right)

    def test_failed_copy_is_a_failure(self):
        have = {"epyc8": True, "intel3": False}
        run = lambda h, cmd, timeout=300: R(0 if have.get(h) and "import pytest" in cmd else 1)
        out = G.ensure(["epyc8", "intel3"], run=run, relay=lambda cmd, timeout=600: R(255), log=lambda *_: None)
        self.assertEqual(out, [("intel3", "COPY-FAILED rc 255")])
        self.assertEqual(G.failed(out), [("intel3", "COPY-FAILED rc 255")])
        self.assertEqual(G.failed([("a", "NO-DONOR")]), [("a", "NO-DONOR")])
        self.assertEqual(G.failed([("a", "copied from b"), ("c", "would copy from b")]), [])
        import unittest.mock as M
        with M.patch.object(G, "ensure", return_value=out):
            self.assertEqual(G.main(["--hosts", "epyc8,intel3"]), 1)
        with M.patch.object(G, "ensure", return_value=[]):
            self.assertEqual(G.main(["--hosts", "epyc8"]), 0)

    def test_no_donor_and_dry(self):
        run = lambda h, cmd, timeout=300: R(1)
        self.assertEqual(G.ensure(["a", "b"], run=run, log=lambda *_: None), [("a", "NO-DONOR"), ("b", "NO-DONOR")])
        have = {"a": 0, "b": 1}
        run2 = lambda h, cmd, timeout=300: R(have[h])
        self.assertEqual(G.ensure(["a", "b"], dry=True, run=run2, log=lambda *_: None), [("b", "would copy from a")])


    def test_copies_contents_and_repairs_a_dangling_link(self):
        import io
        import tarfile
        import tempfile
        from pathlib import Path

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp) / "gate"
            root.mkdir()
            (root / "venv").symlink_to(root / "missing")
            archive = io.BytesIO()
            with tarfile.open(fileobj=archive, mode="w") as tar:
                payload = b"#!/bin/sh\nexit 0\n"
                item = tarfile.TarInfo("bin/python")
                item.mode = 0o755
                item.size = len(payload)
                tar.addfile(item, io.BytesIO(payload))
            result = subprocess.run(["bash", "-c", G.install_command(str(root))], input=archive.getvalue(), capture_output=True, check=True)
            self.assertEqual(result.returncode, 0)
            self.assertEqual((root / "venv/bin/python").read_bytes(), payload)

    def test_hub_home_seed_is_available_when_all_fleet_links_are_dangling(self):
        calls, relays = [], []
        copied = []
        def run(host, command, timeout=300):
            calls.append((host, command))
            if command.startswith('"$HOME/merge-queue/venv/bin/python"'):
                return R(0 if host == "intel2" else 1)
            if "import pytest, xdist" in command:
                return R(0 if host in copied else 1)
            return R(1)
        def relay(cmd, timeout=600):
            relays.append(cmd)
            copied.append(cmd.split("|")[1].split("ControlPath=none ")[1].split()[0])
            return R(0)
        out = G.ensure(["epyc9", "intel2"], run=run, relay=relay, log=lambda *_: None)
        self.assertEqual(out, [("epyc9", "copied from intel2"), ("intel2", "copied from intel2")])
        self.assertTrue(any('tar -C "$HOME/merge-queue/venv" -cf - .' in c for c in relays))


if __name__ == "__main__":
    unittest.main()
