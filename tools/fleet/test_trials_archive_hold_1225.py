"""FLEET / COORD 12-25: a counted database whose only archive copy lies in the trials archive may be deleted from a host only while ANOTHER fleet copy of the
same bytes is on hold without an end date.  Real files, the real hold driver against a real process that holds them, the real list and the real guard."""
import hashlib
import json
import os
import subprocess
import sys
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "../autopilot")]
import auto_export as AE  # noqa: E402
import ot_delete_guard as G  # noqa: E402

DB = b"routed-database-" * 80000                    # > 1 MiB
SHA = hashlib.sha256(DB).hexdigest()
NODE = os.uname().nodename


class Host:
    def __init__(self, tmp, monkeypatch):
        self.home, self.scratch, self.procs = tmp / "home", tmp / "srv/scratch/claude", []
        self.paths = self.home / ".local/state/ot-input-holder/paths.d"
        self.paths.mkdir(parents=True)
        self.list = tmp / "archived_dbs.txt"
        self.cache = tmp / "guard_cache.json"
        monkeypatch.setattr(G, "ARCHIVED_LIST", str(self.list))
        monkeypatch.setattr(AE, "alert", lambda msg, key=None: self.alerts.append(msg))
        self.alerts = []

    def copy(self, lane, data=DB):
        f = self.scratch / lane / "kit/base/6_final.odb"
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_bytes(data)
        return f

    def hold(self, f, why="counted, last fleet copy to keep, no end date; COORD 12-25", opened=True):
        with open(self.paths / "fleet.txt", "a") as fh:
            fh.write("%s\t%s\n" % (f, why))
        code = "import sys,time\nf=open(sys.argv[2]) if sys.argv[2] else 0\nprint('ok',flush=True)\ntime.sleep(60)"
        script = self.home / "ot_input_holder.py"
        script.write_text(code)
        p = subprocess.Popen([sys.executable, str(script), "hold", str(f) if opened else ""], stdout=subprocess.PIPE)
        p.stdout.readline()
        self.procs.append(p)
        (self.paths.parent / "status.json").write_text(json.dumps({"pid": p.pid}))

    def runner(self, h, payload):
        if h == "down":
            raise OSError("no route")
        return subprocess.run([sys.executable, "-I", "-c", AE.HOLD_DRIVER], input=payload, capture_output=True, text=True, env={"HOME": str(self.home), "PATH": "/usr/bin:/bin"})

    def write(self, hosts=("here",), node=None, path=None, now=None):
        """the list as the hub writes it: the archive lookup finds the bytes in the trials archive"""
        now = int(time.time() if now is None else now)
        path = path or "%s/%s/%s.odb.zst" % (AE.AGI_BYSHA, SHA[:2], SHA)
        rows = [["qc", "u", "t", "", path, "", str(len(DB)), SHA, "", "", "", ""]]
        rtx = self.home / "rtx.txt"
        rtx.write_text("%s %d root=/r files=0\n" % (AE.RTX_REPORT_HEADER, now))

        def held(want):
            got = AE.held_copies(want, hosts, runner=self.runner)
            return [[s, node or n, p, z] for s, n, p, z in got]
        text = AE.build_guard_archived(rows, lookup=lambda s: [[SHA, "ok", path, now]], rtx_report=str(rtx), counted={SHA}, now=now, held=held)
        assert text.startswith(AE.ARCHIVED_HEADER)
        self.list.write_text(text)
        return text

    def ask(self, target):
        return G.counted_db_refusal(str(target), counted={SHA: "u"}, cache_path=str(self.cache), alert_path=str(self.home / "alerts"))


@pytest.fixture
def host(tmp_path, monkeypatch):
    h = Host(tmp_path, monkeypatch)
    yield h
    for p in h.procs:
        p.kill()
        p.wait()


def test_1_no_hold_is_refused(host):
    f = host.copy("A")
    host.paths.parent.joinpath("status.json").write_text(json.dumps({"pid": os.getpid()}))
    host.write()
    assert "trials archive only" in host.ask(f)


def test_2_a_held_other_copy_releases_the_file_and_its_folder(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    text = host.write()
    assert "%s\theld\t/%s:%s\t%d\t" % (SHA, NODE, b, len(DB)) in text
    assert host.ask(a) is None and host.ask(a.parent.parent) is None


def test_3_the_only_held_copy_itself_is_refused_by_file_folder_and_hard_link(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    host.write()
    assert host.ask(b) and host.ask(b.parent) and host.ask(host.scratch)      # the last one holds both copies
    link = a.parent / "same.odb"
    os.link(b, link)
    assert host.ask(link)


@pytest.mark.parametrize("why", ("counted, expires 2026-12-26T14:12Z", "keep until the user answers", "no end date, expires 2026-12-26", ""))
def test_4a_a_hold_that_is_not_said_to_be_endless_does_not_count(host, why):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b, why)
    host.write()
    assert host.ask(a)


def test_4b_an_unreadable_host_does_not_count_and_is_alerted(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    host.write(hosts=("down",))
    assert host.ask(a) and "down" in host.alerts[0]
    host.write(hosts=("down", "here"))
    assert host.ask(a) is None                       # one proven copy is enough


def test_the_bytes_are_proven_not_the_text(host):
    a, b = host.copy("A"), host.copy("B", DB[:-1] + b"x")
    host.hold(b, "counted %s, no end date" % SHA[:12])
    host.write()
    assert host.ask(a)


def test_a_line_the_holder_does_not_have_open_does_not_count(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b, opened=False)
    host.write()
    assert host.ask(a)


def test_a_dead_holder_does_not_count(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    host.procs[0].kill()
    host.procs[0].wait()
    host.write()
    assert host.ask(a) and host.alerts


def test_a_copy_held_on_another_host_counts(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    host.write(node="elsewhere")
    assert host.ask(b) is None                       # the same path, but on the other host


def test_an_old_proof_and_an_old_guard_release_nothing(host):
    a, b = host.copy("A"), host.copy("B")
    host.hold(b)
    host.write(now=time.time() - 4 * 3600)
    assert host.ask(a)
    host.write()
    assert SHA not in G.load_archived(str(host.list))[0]      # what a guard without this change reads


def test_a_copy_in_the_main_archive_is_enough_as_before(host):
    a = host.copy("A")
    host.write(hosts=(), path=AE.AGI_ROOT + "/qc/u/6_final.odb")
    assert host.ask(a) is None
