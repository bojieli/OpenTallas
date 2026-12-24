"""FLEET-FIX 12-23: ot-run --status listed BLOCKED tickets whose client no longer exists (up to TICKET_TTL_S after its death)."""
import importlib.machinery, importlib.util, json, os, pathlib, socket, subprocess, sys, time
H = pathlib.Path(__file__).parent
l = importlib.machinery.SourceFileLoader("ot_run_deadowner", str(H / "ot-run"))
RUN = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_run_deadowner", l)); l.exec_module(RUN)


def _dead_pid():
    p = subprocess.Popen([sys.executable, "-c", "pass"]); p.wait(); return p.pid


def _blocked(tmp_path, owner):
    """a ticket blocked for 20 min whose owner fields are overwritten with `owner`"""
    p = str(tmp_path / "t.json"); now = time.time()
    RUN.ticket_open("/srv/x/job", now=now - 1200, path=p, lane="L")
    RUN.ticket_touch("/srv/x/job", state="waiting", why="08:30 held", now=now, path=p)
    t = json.load(open(p)); t["/srv/x/job"].update(owner); json.dump(t, open(p, "w"))
    return [x[0] for x in RUN.blocked_tickets(path=p, now=now)]


def test_ticket_records_its_owner(tmp_path):
    p = str(tmp_path / "t.json"); RUN.ticket_open("/srv/x/job", path=p)
    e = json.load(open(p))["/srv/x/job"]
    assert e["pid"] == os.getpid() and e["node"] == socket.gethostname() and e["pid_start"]


def test_live_owner_is_listed(tmp_path):
    assert _blocked(tmp_path, {}) == ["/srv/x/job"]


def test_dead_owner_is_dropped(tmp_path):
    assert _blocked(tmp_path, {"pid": _dead_pid()}) == []
    assert _blocked(tmp_path, {"pid": _dead_pid(), "pid_start": 12345}) == []     # the normal record carries start ticks


def test_recycled_pid_is_dropped(tmp_path):
    me = RUN._proc_start_ticks(os.getpid())
    assert _blocked(tmp_path, {"pid": os.getpid(), "pid_start": me + 5}) == []


def test_other_node_and_old_format_are_kept(tmp_path):
    assert _blocked(tmp_path, {"pid": _dead_pid(), "node": "some-other-host"}) == ["/srv/x/job"]
    assert _blocked(tmp_path, {"pid": None}) == ["/srv/x/job"]


def test_resubmit_takes_over_the_ticket(tmp_path):
    p = str(tmp_path / "t.json"); now = time.time()
    RUN.ticket_open("/srv/x/job", now=now - 600, path=p)
    t = json.load(open(p)); t["/srv/x/job"]["pid"] = _dead_pid(); json.dump(t, open(p, "w"))
    assert RUN.ticket_open("/srv/x/job", now=now, path=p) == now - 600       # queue age kept
    assert json.load(open(p))["/srv/x/job"]["pid"] == os.getpid()


def test_a_live_pid_without_start_ticks_is_not_dead(tmp_path):
    """older ticket: pid but no pid_start -> judged by the process existing"""
    assert _blocked(tmp_path, {"pid": os.getpid(), "pid_start": None}) == ["/srv/x/job"]
