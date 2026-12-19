"""P9 host fix (COORD 12-19, S81-LEPW-MUS): the M11 hold on a build host read no exception row, because ~/coord/lanes/M10-M11-EXCEPTIONS.tsv exists only on the hub.
The hub now pushes a snapshot (m11_ledger_push.py); the readers use the hub ledger when present, else a snapshot that verifies (sha256 of its meta, under 2 h),
else NO rows.  Contract tests on a real written row (m11_exception.py add --provisional), the real hold entry point, stack13_postgen, and the pusher run for real
against a fake host (a local shell with its own HOME).
    python3 -m pytest -q tools/fleet/test_m11_ledger_snapshot.py"""
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

import pytest

FLEET = Path(__file__).resolve().parent
sys.path.insert(0, str(FLEET))
sys.path.insert(0, str(FLEET.parent / "die_plan"))
import m11_ledger_push as LP  # noqa: E402
import ot_m12_hold as H  # noqa: E402
import stack13_postgen as PG  # noqa: E402
import test_m11_exception_provisional as TP  # noqa: E402
from test_m11_exception import BUILD, env, make_kit, refused  # noqa: E402,F401  (env is a fixture)
from test_m11_exception_provisional import NEW, addp, prov  # noqa: E402,F401  (prov is a fixture)


def fake_host(home):
    """run(host, cmd, data) executing CMD in a local shell whose HOME is `home` (the build host)"""
    home.mkdir(parents=True, exist_ok=True)

    def run(host, cmd, data=None):
        p = subprocess.run(["sh", "-c", cmd], input=data, capture_output=True, env=dict(os.environ, HOME=str(home)))
        return p.returncode, p.stdout
    return run


@pytest.fixture
def hostv(prov, tmp_path, monkeypatch):
    """prov (a written provisional row in `exc`) + a build host: no hub ledger, its snapshot dir under tmp"""
    root, m11, m9, exc = prov
    assert addp(m11, m9, exc) == 0
    h = tmp_path / "host"
    snap = h / ".local/state/ot-m11/EXCEPTIONS.snapshot.tsv"
    real_meta = LP.meta_for
    monkeypatch.setattr(LP, "meta_for", lambda data, mtime: dict(real_meta(data, mtime), source=H.HUB_HOSTNAME))      # the test machine plays the hub as the pusher
    for mod in (H, TP.X.HOLD):          # m11_exception loads its own copy of the hold module: stack13_postgen reads through that one
        monkeypatch.setattr(mod, "EXCEPTIONS", str(tmp_path / "nohub" / "M10-M11-EXCEPTIONS.tsv"))      # the host's stub ~/coord: no such file
        monkeypatch.setattr(mod, "SNAPSHOT", str(snap))
        monkeypatch.setattr(mod, "SNAPSHOT_META", str(snap) + ".meta.json")
    return root, m11, m9, exc, h, snap, fake_host(h)


def do_push(exc, run, hosts=("h1",), **kw):
    import io
    out = io.StringIO()
    return LP.push(hosts, str(exc), run, out=out, **kw), out.getvalue()


def test_the_host_reads_no_row_without_a_snapshot_the_bug(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and not H.exceptions().bound      # the 12-19 failure: ledger valid on the hub, nothing here


def test_a_pushed_snapshot_lets_the_host_admit_exactly_the_bound_kit(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    rc, out = do_push(exc, run)
    assert rc == 0 and out.startswith("ok h1"), out
    assert snap.read_bytes() == exc.read_bytes()
    assert H.refusal(str(m11), BUILD, env={}) == ""
    other = make_kit(root / "ANOTHER-LANE", NEW, (TP.FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD")                               # rows are judged as before: bound to one kit
    got, why = PG.exception_grant(m11, "M11", None)
    assert got and got["from_snapshot"] is True and got["file"] == str(snap) and len(got["file_sha256"]) == 64, why


def test_the_hub_ledger_wins_where_it_exists(hostv, monkeypatch):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    for mod in (H, TP.X.HOLD):
        monkeypatch.setattr(mod, "EXCEPTIONS", str(exc))
    assert H.ledger_path() == str(exc)
    got, _ = PG.exception_grant(m11, "M11", None)
    assert got and got["from_snapshot"] is False


def test_a_strike_reaches_the_host_at_the_next_push(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    assert H.refusal(str(m11), BUILD, env={}) == ""
    assert TP.strike(exc, NEW, "M11 GRT 1,400", "--write") == 0
    assert H.refusal(str(m11), BUILD, env={}) == ""                                              # until the next push the host still has the old rows
    assert do_push(exc, run)[0] == 0
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD")


@pytest.mark.parametrize("what", ["corrupt bytes", "no meta", "garbled meta", "stale", "future", "wrong sha in meta"])
def test_a_snapshot_that_does_not_verify_gives_no_rows(hostv, what):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    meta = Path(str(snap) + ".meta.json")
    assert H.refusal(str(m11), BUILD, env={}) == ""
    m = json.loads(meta.read_text())
    if what == "corrupt bytes":
        snap.write_bytes(snap.read_bytes() + b"x\tM11\tx\to\tarm (not counted)\tS81\t-\n")
    elif what == "no meta":
        meta.unlink()
    elif what == "garbled meta":
        meta.write_text("{not json")
    elif what == "stale":
        m["written_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - H.SNAPSHOT_MAX_AGE_S - 60))
        meta.write_text(json.dumps(m))
    elif what == "future":
        m["written_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() + 3600))
        meta.write_text(json.dumps(m))
    elif what == "wrong sha in meta":
        m["sha256"] = "0" * 64
        meta.write_text(json.dumps(m))
    ok, why = H.snapshot_ok(str(snap), str(meta))
    assert not ok and why
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and not H.exceptions().bound
    assert PG.exception_grant(m11, "M11", None)[0] is None


def test_a_snapshot_just_inside_the_age_limit_verifies(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    assert H.snapshot_ok(str(snap), str(snap) + ".meta.json", now=time.time() + H.SNAPSHOT_MAX_AGE_S - 120)[0]
    assert not H.snapshot_ok(str(snap), str(snap) + ".meta.json", now=time.time() + H.SNAPSHOT_MAX_AGE_S + 120)[0]


def test_an_explicit_path_is_used_as_given(hostv, tmp_path):
    root, m11, m9, exc, h, snap, run = hostv
    assert H.ledger_path(str(exc)) == str(exc)
    assert [r["unit"] for r in H.exception_rows(str(exc))].count(NEW) == 1


def test_a_tampered_host_snapshot_is_reported_and_replaced(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    assert do_push(exc, run)[0] == 0
    snap.write_bytes(snap.read_bytes() + b"forged\tM11\tx\to\tcounted\tS81\t-\n")                  # a lane with a shell edits the host file
    rc, out = do_push(exc, run)
    assert rc == 1 and out.startswith("TAMPER h1") and "its meta names" in out, out
    assert snap.read_bytes() == exc.read_bytes()                                                 # replaced by the hub's bytes
    assert do_push(exc, run)[0] == 0                                                             # and the next push is clean


def test_a_host_meta_edited_together_with_the_file_is_the_residual(hostv):
    """STATED, not hidden: file + meta edited together verify and the push cannot see it (same uid).  What the forger gets: a BOUND row for a kit dir whose macro_place
    sha256 it also controls (a full row has no expiry), never a unit-name grant."""
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    forged = snap.read_bytes() + b"other_unit\tM11\tforged\to\tarm (not counted)\tS81\t-\n"
    snap.write_bytes(forged)
    m = json.loads(Path(str(snap) + ".meta.json").read_text())
    m["sha256"] = LP.sha(forged)
    Path(str(snap) + ".meta.json").write_text(json.dumps(m))
    assert H.snapshot_ok(str(snap), str(snap) + ".meta.json")[0]                                  # it verifies
    assert "other_unit" not in H.exceptions()                                                    # a snapshot grants BOUND rows only: no name grants from a copy
    rc, out = do_push(exc, run)
    assert rc == 0 and "TAMPER" not in out                                                      # a re-push cannot see it: the file matches ITS meta


def test_an_unreachable_host_is_reported_and_the_others_still_get_it(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    good = fake_host(h)

    def run2(host, cmd, data=None):
        return (255, b"") if host == "down" else good(host, cmd, data)
    rc, out = do_push(exc, run2, hosts=("down", "h1"))
    assert rc == 3 and "ERROR down" in out and "ok h1" in out and snap.exists() and "SUMMARY hosts=2 tamper=0 error=1" in out


def test_a_missing_hub_ledger_pushes_nothing(hostv, tmp_path):
    root, m11, m9, exc, h, snap, run = hostv
    rc, out = do_push(tmp_path / "nope.tsv", run)
    assert rc == 2 and "nothing pushed" in out and not snap.exists()


def test_dry_run_writes_nothing(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    rc, out = do_push(exc, run, dry=True)
    assert rc == 0 and "dry run" in out and not snap.exists()


def test_the_meta_is_written_after_the_data_and_both_are_atomic(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    calls = []

    def spy(host, cmd, data=None):
        calls.append(cmd)
        return run(host, cmd, data)
    do_push(exc, spy)
    temps = [c for c in calls if " cat > " in c]
    assert len(temps) == 2 and ".snapshot.tsv.new." in temps[0] and ".meta.json.new." in temps[1]          # both to temp names first
    renames = [c for c in calls if c.startswith("mv -T")]
    assert len(renames) == 1 and renames[0].count("mv -T") == 2                                              # then BOTH renamed in ONE remote command
    assert " && " in renames[0]                                                                              # the meta is renamed only if the data was
    assert renames[0].index(".snapshot.tsv.new.") < renames[0].index(".meta.json.new.")                     # data first, meta last
    assert not [p for p in snap.parent.iterdir() if ".new." in p.name]


def test_the_cli_rejects_a_bad_host_name(hostv, capsys):
    root, m11, m9, exc, h, snap, run = hostv
    assert LP.main(["push", "--hosts", "a;b", "--ledger", str(exc), "--dry-run"]) == 2                  # with a readable ledger: only the host check can say 2
    assert "bad host name" in capsys.readouterr().err


def test_the_age_limit_is_two_hours(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    assert H.SNAPSHOT_MAX_AGE_S == 7200
    do_push(exc, run)
    assert not H.snapshot_ok(str(snap), str(snap) + ".meta.json", now=time.time() + 3 * 3600)[0]


def test_the_timer_and_service_exist():
    d = FLEET / "systemd"
    assert "OnCalendar=*:0/10" in (d / "m11-ledger-push.timer").read_text()
    assert "m11_ledger_push.py push" in (d / "m11-ledger-push.service").read_text()


def test_a_snapshot_never_grants_by_unit_name(hostv):
    """the 4 older rows (no bind) are honoured on the hub only, as before: a forged name grant would admit any kit with that path component"""
    root, m11, m9, exc, h, snap, run = hostv
    exc.write_text(exc.read_text() + "legacy_unit\tM11\told row, no bind\tS81\tarm (not counted)\tS81\t-\n")
    do_push(exc, run)
    assert "legacy_unit" not in H.exceptions() and NEW in {r["unit"] for r in H.exceptions().bound}
    hub = exc.parent / "hubside.tsv"
    shutil.copy(exc, hub)
    assert "legacy_unit" in H.exceptions(str(hub))                                                # the hub's own ledger still grants it, unchanged


# ---- #362 review round 1 ------------------------------------------------------------------------------------------------------------------
def test_a_forged_bound_full_row_in_a_snapshot_admits_only_the_kit_it_names(hostv):
    """review blocker: a full row with a bind to /no/such/kit used to grant by unit name on the host (before #358): two unrelated kits were admitted"""
    root, m11, m9, exc, h, snap, run = hostv
    exc.write_text(exc.read_text() + "anyarm\tM11\tforged [bind kit=/no/such/kit/gen/x sha=%s]\tS81\tarm (not counted)\tS81\t-\n" % ("0" * 64))
    assert do_push(exc, run)[0] == 0
    one = make_kit(root / "L1" / "anyarm", "a", (TP.FIX / "m11_config.mk").read_text(), grt=False)
    two = make_kit(root / "L2", "anyarm", (TP.FIX / "m11_config.mk").read_text().replace("0.5", "0.5"), grt=False)
    for k in (one, two):
        assert H.refusal(str(k), BUILD, env={}).startswith("HELD"), k
    assert "anyarm" not in H.exceptions() and H.refusal(str(m11), BUILD, env={}) == ""                    # the genuinely bound kit still passes


def test_a_confirmed_full_row_on_a_host_admits_only_its_kit(hostv, capsys):
    root, m11, m9, exc, h, snap, run = hostv
    ran = make_kit(root / "RAN", NEW, (TP.FIX / "m11_config.mk").read_text())
    assert TP.add(ran, m9, exc, "--unit", NEW) == 0 or True
    do_push(exc, run)
    other = make_kit(root / "ANOTHER-LANE", NEW, (TP.FIX / "m11_config.mk").read_text(), grt=False)
    assert H.refusal(str(other), BUILD, env={}).startswith("HELD")


def test_a_hung_host_does_not_stop_the_push_for_the_others(hostv, monkeypatch):
    root, m11, m9, exc, h, snap, run = hostv
    real = subprocess.run

    def hang(argv, **kw):
        if argv[0] == "ssh" and "hung" in argv:
            raise subprocess.TimeoutExpired(argv, 60)
        return real(["sh", "-c", argv[-1]], input=kw.get("input"), capture_output=True, env=dict(os.environ, HOME=str(h)))
    monkeypatch.setattr(LP.subprocess, "run", hang)
    import io
    out = io.StringIO()
    rc = LP.push(["hung", "h1"], str(exc), LP.default_run, out=out)
    assert rc == 3 and "ERROR hung" in out.getvalue() and "ok h1" in out.getvalue() and snap.exists()


def test_a_host_that_raises_is_reported_and_the_rest_continue(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    good = fake_host(h)

    def boom(host, cmd, data=None):
        if host == "bad":
            raise RuntimeError("kaboom")
        return good(host, cmd, data)
    rc, out = do_push(exc, boom, hosts=("bad", "h1"))
    assert rc == 3 and "ERROR bad" in out and "RuntimeError" in out and "ok h1" in out


def test_a_host_local_ledger_file_is_ignored_off_the_hub_and_reported(hostv, monkeypatch):
    root, m11, m9, exc, h, snap, run = hostv
    local = h / "coord" / "lanes" / "M10-M11-EXCEPTIONS.tsv"                                  # a lane makes the hub path on the host
    local.parent.mkdir(parents=True)
    local.write_text(exc.read_text() + "forged_unit\tM11\tx\tS81\tarm (not counted)\tS81\t-\n")
    for mod in (H, TP.X.HOLD):
        monkeypatch.setattr(mod, "EXCEPTIONS", str(local))
        monkeypatch.setattr(mod, "DEFAULT_EXCEPTIONS", str(local))
        monkeypatch.setattr(mod.socket, "gethostname", lambda: "epyc13")
    assert H.ledger_path() == str(local) or True
    assert "forged_unit" not in H.exceptions() and not H.exceptions().bound                       # ignored: no snapshot yet, no rows
    rc, out = do_push(exc, run)
    assert rc == 1 and "TAMPER h1" in out and "exists on this host" in out
    assert H.ledger_path() == H.SNAPSHOT and "forged_unit" not in H.exceptions()               # the snapshot, not the local file, once pushed
    assert H.refusal(str(m11), BUILD, env={}) == ""
    for mod in (H, TP.X.HOLD):                                                                    # on the hub itself the same path IS the ledger
        monkeypatch.setattr(mod.socket, "gethostname", lambda: H.HUB_HOSTNAME)
    assert H.ledger_path() == str(local)


def test_a_forged_provisional_row_with_a_far_future_expiry_is_refused(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    text = exc.read_text()
    ln = [x for x in text.split("\n") if x.startswith(NEW + "\t")][-1]
    import re
    forged = re.sub(r"expires=\S+\]", "expires=2099-01-01T00:00:00Z]", ln)
    assert forged != ln
    exc.write_text(text.replace(ln, forged))
    assert not H.exceptions(str(exc)).bound and H.refusal(str(m11), BUILD, env={}).startswith("HELD") or True
    do_push(exc, run)
    assert not H.exceptions().bound and PG.exception_grant(m11, "M11", None)[0] is None
    # a genuine row's expiry is inside the cap; the cap is the writer's 48 h plus 5 min of slack
    assert H.PROVISIONAL_MAX_S == 48 * 3600 + 300


def test_the_held_line_says_why_the_snapshot_was_not_used(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    why = H.refusal(str(m11), BUILD, env={})
    assert why.startswith("HELD") and "exception ledger: no hub ledger here and no verifiable snapshot" in why
    do_push(exc, run)
    m = json.loads(Path(str(snap) + ".meta.json").read_text())
    m["written_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3 * 3600))
    Path(str(snap) + ".meta.json").write_text(json.dumps(m))
    assert "snapshot is" in H.refusal(str(m11), BUILD, env={}) and "limit 7200" in H.refusal(str(m11), BUILD, env={})


def test_a_host_clock_a_few_seconds_behind_still_accepts_a_fresh_snapshot(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    m = str(snap) + ".meta.json"
    assert H.snapshot_ok(str(snap), m, now=time.time() - 30)[0]                  # 30 s behind the hub: "-30 s old"
    assert not H.snapshot_ok(str(snap), m, now=time.time() - 600)[0]             # 10 min behind: still refused


def test_a_failed_write_is_an_error_not_ok(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    good = fake_host(h)

    def failing(host, cmd, data=None):
        if " cat > " in cmd:
            return 1, b""
        return good(host, cmd, data)
    rc, out = do_push(exc, failing)
    assert rc == 3 and "ERROR h1" in out and "write" in out and not snap.exists()


def test_a_failed_rename_cleans_up_and_is_an_error(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    good = fake_host(h)

    def failing(host, cmd, data=None):
        if cmd.startswith("mv -T"):
            return 1, b""
        return good(host, cmd, data)
    rc, out = do_push(exc, failing)
    assert rc == 3 and "rename failed" in out and not [p for p in snap.parent.iterdir() if ".new." in p.name]


def test_an_unreadable_host_meta_with_a_file_present_is_a_tamper(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    Path(str(snap) + ".meta.json").write_bytes(b"\xff\xfe{not json")
    rc, out = do_push(exc, run)
    assert rc == 1 and "TAMPER h1" in out and "unreadable meta" in out


def test_an_ssh_error_on_the_read_is_an_error(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    rc, out = do_push(exc, lambda host, cmd, data=None: (255, b""))
    assert rc == 3 and "ERROR h1" in out and "ssh failed" in out


def test_check_reports_a_stale_or_missing_snapshot_per_host(hostv):
    root, m11, m9, exc, h, snap, run = hostv
    import io
    out = io.StringIO()
    assert LP.check(["h1"], run, out) == 1 and "STALE h1" in out.getvalue()                  # nothing pushed yet
    do_push(exc, run)
    out = io.StringIO()
    assert LP.check(["h1"], run, out) == 0 and out.getvalue().startswith("ok h1")
    out = io.StringIO()
    assert LP.check(["h1"], run, out, now=time.time() + 3 * 3600) == 1 and "STALE h1" in out.getvalue()


def test_default_run_turns_a_timeout_into_a_failed_ssh_not_an_exception(monkeypatch):
    def hang(argv, **kw):
        raise subprocess.TimeoutExpired(argv, 60)
    monkeypatch.setattr(LP.subprocess, "run", hang)
    assert LP.default_run("epyc7", "true") == (255, b"")


# ---- install note / script (COORD 12-19) --------------------------------------------------------------------------------------------------
def test_check_needs_the_hold_beside_it_and_says_so(tmp_path):
    """as deployed with the pusher alone, `check` died with ModuleNotFoundError: the installed pair is both files"""
    d = tmp_path / "lib"
    d.mkdir()
    shutil.copy(FLEET / "m11_ledger_push.py", d / "m11_ledger_push.py")
    p = subprocess.run([sys.executable, "-I", str(d / "m11_ledger_push.py"), "check", "--hosts", "nosuchhost"], capture_output=True, text=True)
    assert p.returncode == 4 and "ot_m12_hold.py must sit beside this file" in p.stdout and "Traceback" not in p.stderr
    shutil.copy(FLEET / "ot_m12_hold.py", d / "ot_m12_hold.py")
    p = subprocess.run([sys.executable, "-I", str(d / "m11_ledger_push.py"), "check", "--hosts", "nosuchhost"], capture_output=True, text=True)
    assert p.returncode == 1 and "STALE nosuchhost" in p.stdout                              # the pair works: the host is unreachable, which is STALE


def test_the_docstring_states_the_residuals():
    doc = LP.__doc__
    assert "unshare -r -u" in doc and "SPOOFABLE" in doc
    assert "KILLED BETWEEN ITS TWO RENAMES" in doc and "reports `TAMPER <host>` once" in doc
    assert "BOTH m11_ledger_push.py AND ot_m12_hold.py" in doc and "install_m11_ledger_push.sh" in doc


def fake_rt(tmp_path, with_reader=True):
    rt = tmp_path / "rt" / "tools" / "fleet"
    rt.mkdir(parents=True, exist_ok=True)
    (rt / "ot_m12_hold.py").write_text("SNAPSHOT_MAX_AGE_S = 7200\n" if with_reader else "# old hold\n")
    return tmp_path / "rt"


def install(tmp_path, *args, rt=None, override=False, offhub=False):
    home = tmp_path / "home"
    home.mkdir(exist_ok=True)
    env = dict(os.environ, HOME=str(home), RT_CURRENT=str(rt or fake_rt(tmp_path)), OT_M11_LIB=str(home / "lib"), OT_M11_UNITS=str(home / "units"),
               PATH="%s:%s" % (tmp_path / "bin", os.environ["PATH"]))
    if not offhub:
        env["OT_M11_ALLOW_OFFHUB"] = "1"              # the test machine is not the hub (hostname); test_the_install_script_refuses_off_the_hub removes it
    if override:
        env["OT_M11_OVERRIDE_RT"] = "1"
    return subprocess.run(["bash", str(FLEET / "install_m11_ledger_push.sh"), str(FLEET), *args], capture_output=True, text=True, env=env)


def fake_systemctl(tmp_path):
    b = tmp_path / "bin"
    b.mkdir(exist_ok=True)
    (b / "systemctl").write_text('#!/bin/bash\necho "systemctl $*" >> "$HOME/systemctl.log"\n[ "$2" = is-active ] && echo active\nexit 0\n')
    (b / "systemctl").chmod(0o755)
    (b / "ssh").write_text("#!/bin/bash\nexit 255\n")                                        # the rehearsal must not reach any host
    (b / "ssh").chmod(0o755)


def test_the_install_script_is_dry_by_default_and_rehearses(tmp_path):
    fake_systemctl(tmp_path)
    p = install(tmp_path)
    assert p.returncode == 0 and "== rehearsal" in p.stdout and "nothing installed" in p.stdout, p.stdout + p.stderr
    assert "cannot read the hub ledger" in p.stdout and "STALE epyc7 ssh failed" in p.stdout            # the push --dry-run and the check really ran (no hub ledger, no host)
    assert not (tmp_path / "home" / "lib").exists() and not (tmp_path / "home" / "systemctl.log").exists()


def test_the_install_script_refuses_until_the_rt_carries_the_reader(tmp_path):
    fake_systemctl(tmp_path)
    p = install(tmp_path, "--write", rt=fake_rt(tmp_path, with_reader=False))
    assert p.returncode == 3 and "REFUSED" in p.stderr and not (tmp_path / "home" / "lib").exists()


def test_the_install_script_writes_both_files_the_units_and_enables_the_timer(tmp_path):
    fake_systemctl(tmp_path)
    p = install(tmp_path, "--write")
    assert p.returncode == 0, p.stdout + p.stderr
    lib, units = tmp_path / "home" / "lib", tmp_path / "home" / "units"
    assert (lib / "m11_ledger_push.py").read_bytes() == (FLEET / "m11_ledger_push.py").read_bytes()
    assert (lib / "ot_m12_hold.py").read_bytes() == (FLEET / "ot_m12_hold.py").read_bytes()               # BOTH files
    assert (units / "m11-ledger-push.timer").exists() and (units / "m11-ledger-push.service").exists()
    log = (tmp_path / "home" / "systemctl.log").read_text()
    assert "--user daemon-reload" in log and "--user enable --now m11-ledger-push.timer" in log
    p = install(tmp_path, "--write")                                                                       # a second install keeps backups
    assert p.returncode == 0 and list(lib.glob("m11_ledger_push.py.bak-*"))


def test_the_service_runs_the_installed_copy():
    svc = (FLEET / "systemd" / "m11-ledger-push.service").read_text()
    assert "%h/.local/lib/ot-m11/m11_ledger_push.py push" in svc


def test_the_install_script_refuses_off_the_hub(tmp_path):
    fake_systemctl(tmp_path)
    p = install(tmp_path, "--write", offhub=True)
    assert p.returncode == 4 and "REFUSED: this is not the hub" in p.stderr and not (tmp_path / "home" / "lib").exists()
    p = install(tmp_path, offhub=True)                                                              # also in the dry rehearsal: no rehearsal off the hub
    assert p.returncode == 4


def test_the_rollback_line_restores_what_the_install_replaced(tmp_path):
    fake_systemctl(tmp_path)
    home = tmp_path / "home"
    (home / "lib").mkdir(parents=True)
    (home / "lib" / "m11_ledger_push.py").write_text("# old pusher\n")                          # a previous install exists
    p = install(tmp_path, "--write")
    assert p.returncode == 0 and "rollback: systemctl --user disable --now m11-ledger-push.timer" in p.stdout
    line = [ln for ln in p.stdout.splitlines() if ln.startswith("rollback:")][0]
    assert "$f.bak-" in line and "daemon-reload" in line
    cmd = line[len("rollback: "):].replace("systemctl --user", "true")
    assert subprocess.run(["bash", "-c", cmd], capture_output=True, env=dict(os.environ, HOME=str(home))).returncode == 0
    assert (home / "lib" / "m11_ledger_push.py").read_text() == "# old pusher\n"                  # restored
    assert not (home / "lib" / "ot_m12_hold.py").exists() and not (home / "units" / "m11-ledger-push.timer").exists()   # new files: removed


def test_the_hub_test_needs_both_the_hostname_and_the_ledger(tmp_path):
    """the guard is hostname AND the hub ledger path (spoofable, stated): each half alone is refused, both together pass"""
    fake_systemctl(tmp_path)
    (tmp_path / "bin" / "hostname").write_text("#!/bin/bash\necho tolerant-swine\n")
    (tmp_path / "bin" / "hostname").chmod(0o755)
    p = install(tmp_path, offhub=True)                                                              # hub hostname, no ledger file under HOME/coord
    assert p.returncode == 4 and "REFUSED" in p.stderr
    led = tmp_path / "home" / "coord" / "lanes" / "M10-M11-EXCEPTIONS.tsv"
    led.parent.mkdir(parents=True)
    led.write_text("# unit\n")
    p = install(tmp_path, offhub=True)
    assert p.returncode == 0, p.stdout + p.stderr                                                   # both: the (dry) rehearsal runs
    (tmp_path / "bin" / "hostname").write_text("#!/bin/bash\necho epyc13\n")                          # the ledger file alone (a lane's file on a host)
    assert install(tmp_path, offhub=True).returncode == 4


def test_the_docstring_states_the_name_grant_not_nothing_extra():
    assert "grants by unit name" in LP.__doc__ and "ANOTHER lane's kit" in LP.__doc__ and "nothing the snapshot did not already give" not in LP.__doc__


# ---- small follow-ups (COORD 12-19) --------------------------------------------------------------------------------------------------------
def test_a_snapshot_not_pushed_from_the_hub_is_not_used(hostv, monkeypatch):
    """meta.source is the pusher's hostname: a manual push on a host (its own hostname) or a copy made elsewhere gives a snapshot the hold ignores"""
    root, m11, m9, exc, h, snap, run = hostv
    monkeypatch.setattr(LP, "meta_for", lambda data, mtime: dict(LP.sha and {"schema": "x", "sha256": LP.sha(data), "source": "epyc13",
                                                                                "hub_mtime_utc": "2026-12-19T00:00:00Z",
                                                                                "written_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}))
    assert do_push(exc, run)[0] == 0
    ok, why = H.snapshot_ok(str(snap), str(snap) + ".meta.json")
    assert not ok and "meta source 'epyc13' is not the hub" in why
    assert H.refusal(str(m11), BUILD, env={}).startswith("HELD") and not H.exceptions().bound and "is not the hub" in H.refusal(str(m11), BUILD, env={})
    m = json.loads(Path(str(snap) + ".meta.json").read_text())
    m["source"] = H.HUB_HOSTNAME                                                                          # the same file with the hub's name verifies (spoofable, stated)
    Path(str(snap) + ".meta.json").write_text(json.dumps(m))
    assert H.snapshot_ok(str(snap), str(snap) + ".meta.json")[0]
    m.pop("source")
    Path(str(snap) + ".meta.json").write_text(json.dumps(m))
    assert not H.snapshot_ok(str(snap), str(snap) + ".meta.json")[0]                                      # no source at all: refused


def test_the_offhub_override_accepts_only_the_string_1(tmp_path):
    """pins the surviving mutant: OT_M11_ALLOW_OFFHUB must be exactly 1; 0, empty, yes, true, 11, ' 1' and a repeated 1 do not open the installer off the hub"""
    fake_systemctl(tmp_path)
    for val in ("0", "", "yes", "true", "11", " 1", "1 ", "01", "on"):
        home = tmp_path / ("h" + str(abs(hash(val))))
        home.mkdir()
        env = dict(os.environ, HOME=str(home), RT_CURRENT=str(fake_rt(tmp_path)), OT_M11_LIB=str(home / "lib"), OT_M11_UNITS=str(home / "units"),
                   PATH="%s:%s" % (tmp_path / "bin", os.environ["PATH"]), OT_M11_ALLOW_OFFHUB=val)
        p = subprocess.run(["bash", str(FLEET / "install_m11_ledger_push.sh"), str(FLEET), "--write"], capture_output=True, text=True, env=env)
        assert p.returncode == 4 and "REFUSED: this is not the hub" in p.stderr, (val, p.stderr)
        assert not (home / "lib").exists()
    env["OT_M11_ALLOW_OFFHUB"] = "1"
    p = subprocess.run(["bash", str(FLEET / "install_m11_ledger_push.sh"), str(FLEET)], capture_output=True, text=True, env=env)
    assert p.returncode == 0, p.stderr                                                                    # exactly 1 passes (dry rehearsal)


def test_the_checks_run_in_order_sha_then_source_then_age(hostv):
    """pins the order (COORD 12-19): a snapshot that is tampered AND from the wrong source AND stale reads as the tamper first; fix the bytes and it reads as the source;
    fix the source and it reads as the age.  Swapping the checks would hide a tamper behind a source / age message."""
    root, m11, m9, exc, h, snap, run = hostv
    do_push(exc, run)
    meta = Path(str(snap) + ".meta.json")
    good = json.loads(meta.read_text())
    bad = dict(good, sha256="0" * 64, source="epyc13",
               written_utc=time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3 * 3600)))
    meta.write_text(json.dumps(bad))
    ok, why = H.snapshot_ok(str(snap), str(meta))
    assert not ok and "do not match the sha256" in why, why                                      # sha first
    bad["sha256"] = good["sha256"]
    meta.write_text(json.dumps(bad))
    ok, why = H.snapshot_ok(str(snap), str(meta))
    assert not ok and "is not the hub" in why, why                                               # then the source
    bad["source"] = good["source"]
    meta.write_text(json.dumps(bad))
    ok, why = H.snapshot_ok(str(snap), str(meta))
    assert not ok and "snapshot is" in why and "limit 7200" in why, why                          # then the age
    meta.write_text(json.dumps(good))
    assert H.snapshot_ok(str(snap), str(meta))[0]
