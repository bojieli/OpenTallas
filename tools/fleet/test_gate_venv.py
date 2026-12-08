import subprocess, unittest
import gate_venv as G


class R:
    def __init__(self, rc): self.returncode = rc


class T(unittest.TestCase):
    def test_copies_from_a_donor_only_to_hosts_without_it(self):
        have = {"epyc8": True, "epyc9": False, "epyc13": False}
        calls = []
        def run(h, cmd, timeout=300):
            calls.append((h, cmd))
            if "set -o pipefail; tar -C" in cmd:     # the copy, run on the donor
                target = cmd.split("ControlPath=none ")[1].split()[0]
                have[target] = True
                return R(0)
            if "import pytest, xdist" in cmd:
                return R(0 if have[h] else 1)
            return R(1)
        out = G.ensure(["epyc8", "epyc9", "epyc13"], run=run, log=lambda *_: None)
        self.assertEqual(out, [("epyc9", "copied from epyc8"), ("epyc13", "copied from epyc8")])
        self.assertTrue(all(c[0] == "epyc8" for c in calls if "tar -C" in c[1]))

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
        calls = []
        def run(host, command, timeout=300):
            calls.append((host, command))
            if command.startswith("set -o pipefail; tar -C"):
                return R(0)
            if command.startswith('"$HOME/merge-queue/venv/bin/python"'):
                return R(0 if host == "intel2" else 1)
            return R(0 if len(calls) > 4 else 1)
        self.assertEqual(G.ensure(["epyc9", "intel2"], run=run, log=lambda *_: None),
                         [("epyc9", "copied from intel2"), ("intel2", "copied from intel2")])
        self.assertTrue(any(host == "intel2" and 'tar -C "$HOME/merge-queue/venv" -cf - .' in command for host, command in calls))


if __name__ == "__main__":
    unittest.main()
