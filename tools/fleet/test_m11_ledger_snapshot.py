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
    assert rc == 1 and "ERROR down" in out and "ok h1" in out and snap.exists()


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
    writes = [c for c in calls if "mv -T" in c]
    assert len(writes) == 2 and writes[0].count("EXCEPTIONS.snapshot.tsv.new") and ".meta.json.new" in writes[1]
    assert all("mv -T" in c and " cat > " in c for c in writes)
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
