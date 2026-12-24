"""harvest.py: keyed by unit + sha, real-0 rows harvested, latest = row order, push before record, per-sha layout."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import harvest as H  # noqa: E402

A = "a" * 64
B = "b" * 64


def row(u, sha, real, host="h1"):
    return "\t".join([u, sha, "OK", str(real), "100", "2026-12-18T00:00:00", "1", "64", "final", "", host])


class Host:
    """fake sweep host: the CURRENT result.json of each unit dir (a re-staged unit dir holds only the newest database)"""
    def __init__(self, results):
        self.results = results

    def fetch(self, host, unit, dest):
        r = self.results.get(unit)
        if r is None:
            return False
        Path(dest, "result.json").write_text(json.dumps(r))
        Path(dest, "run.log").write_text("log\n")
        return True


class Hub:
    """records what push() would put where: markers/<unit>/<sha12>/ always, markers/<unit>/ when unit_level"""
    def __init__(self, fail=False):
        self.files = {}
        self.fail = fail

    def push(self, unit, sha, src, unit_level):
        if self.fail:
            return False
        body = json.loads(Path(src, "result.json").read_text())
        self.files[f"{unit}/{sha[:12]}/result.json"] = body
        if unit_level:
            self.files[f"{unit}/result.json"] = body
        return True


def write(tmp, *rows):
    (tmp / "results.tsv").write_text("".join(r + "\n" for r in rows))


def test_repaired_unit_that_sweeps_clean_is_harvested(tmp_path):
    """the review's replay [A real 8, B real 0]: B (real 0) is what credit needs: per-sha file + unit file"""
    hub, host = Hub(), Host({"u": {"odb_sha256": A, "real_first": [{"rule": "x"}]}})
    write(tmp_path, row("u", A, 8))
    assert H.harvest_once(str(tmp_path), fetch=host.fetch, push=hub.push)[0] == [("u", A)]
    host.results["u"] = {"odb_sha256": B, "real_first": []}
    write(tmp_path, row("u", A, 8), row("u", B, 0))
    assert H.harvest_once(str(tmp_path), fetch=host.fetch, push=hub.push)[0] == [("u", B)]
    assert hub.files[f"u/{B[:12]}/result.json"]["odb_sha256"] == B
    assert hub.files["u/result.json"]["odb_sha256"] == B, "the unit file must move to the repaired database"
    assert hub.files[f"u/{A[:12]}/result.json"]["odb_sha256"] == A
    assert json.loads((tmp_path / "res" / "u" / "result.json").read_text())["odb_sha256"] == B


def test_latest_is_row_order_not_processing_order(tmp_path):
    """rows A, B, A: the unit file must end on A (the last OK row), whatever order the pairs were harvested in"""
    hub = Hub()
    results = {"u": {"odb_sha256": B}}
    host = Host(results)
    write(tmp_path, row("u", A, 3), row("u", B, 1))
    H.harvest_once(str(tmp_path), fetch=lambda h, u, d: False, push=hub.push)          # nothing fetchable yet
    # B harvested first (it is what the host holds), then A is re-swept and becomes the last row
    write(tmp_path, row("u", A, 3), row("u", B, 1))
    assert H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": B}}).fetch, push=hub.push)[0] == [("u", B)]
    assert hub.files["u/result.json"]["odb_sha256"] == B
    write(tmp_path, row("u", A, 3), row("u", B, 1), row("u", A, 2))
    assert H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=hub.push)[0] == [("u", A)]
    assert hub.files["u/result.json"]["odb_sha256"] == A, "A's last row (index 2) is after B's (index 1)"
    assert results  # keep flake8 quiet about the helper


def test_an_older_pair_harvested_late_does_not_take_the_unit_file(tmp_path):
    hub = Hub()
    write(tmp_path, row("u", A, 3), row("u", B, 0))
    assert H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": B}}).fetch, push=hub.push)[0] == [("u", B)]
    # A (an older row) becomes fetchable later: it gets its per-sha file but must not replace the unit file
    assert H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=hub.push)[0] == [("u", A)]
    assert hub.files[f"u/{A[:12]}/result.json"]["odb_sha256"] == A
    assert hub.files["u/result.json"]["odb_sha256"] == B


def test_repeated_pair_keeps_its_last_row(tmp_path):
    write(tmp_path, row("u", A, 7), row("u", A, 2))
    H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=Hub().push)
    marks = [ln.split("\t") for ln in (tmp_path / "results_markers.tsv").read_text().splitlines()]
    assert [(m[0], m[2]) for m in marks] == [("u", "2")], "the last row of a repeated (unit, sha) is the result"


def test_failed_push_is_not_recorded_and_is_retried(tmp_path):
    write(tmp_path, row("u", A, 0))
    host = Host({"u": {"odb_sha256": A}})
    got, failed = H.harvest_once(str(tmp_path), fetch=host.fetch, push=Hub(fail=True).push, log=lambda *a: None)
    assert got == [] and failed == [("u", A)]
    assert not (tmp_path / "results_markers.tsv").exists(), "a failed push must not be recorded as harvested"
    hub = Hub()
    assert H.harvest_once(str(tmp_path), fetch=host.fetch, push=hub.push)[0] == [("u", A)]
    assert hub.files["u/result.json"]["odb_sha256"] == A


def test_a_stale_host_result_is_never_filed_under_the_new_sha(tmp_path):
    write(tmp_path, row("u", B, 0))
    logs, hub = [], Hub()
    got, failed = H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=hub.push, log=logs.append)
    assert got == [] and failed == [("u", B)] and "SHA MISMATCH" in logs[0] and hub.files == {}


def test_cut_rows_are_not_harvested(tmp_path):
    (tmp_path / "results.tsv").write_text(row("u", A, 0))         # its newline never landed
    assert H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=Hub().push)[0] == []


def test_harvested_pairs_are_not_fetched_twice(tmp_path):
    write(tmp_path, row("u", A, 2))
    calls = []
    host = Host({"u": {"odb_sha256": A}})

    def fetch(h, u, d):
        calls.append(u)
        return host.fetch(h, u, d)
    H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push)
    H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push)
    assert calls == ["u"]


def test_push_scp_layout_and_return_codes(monkeypatch, tmp_path):
    """the real push: markers/<unit>/<sha12>/ first, markers/<unit>/ when unit_level; any non-zero rc -> False"""
    calls = []
    monkeypatch.setattr(H.subprocess, "call", lambda argv: calls.append(argv) or 0)
    assert H.push_scp("u", A, str(tmp_path), True)
    dests = [c[-1] for c in calls if c[0] == "scp"]
    assert dests == [f"intel2:{H.HUB}/markers/u/{A[:12]}/", f"intel2:{H.HUB}/markers/u/"]
    calls.clear()
    assert H.push_scp("u", A, str(tmp_path), False)
    assert [c[-1] for c in calls if c[0] == "scp"] == [f"intel2:{H.HUB}/markers/u/{A[:12]}/"]
    monkeypatch.setattr(H.subprocess, "call", lambda argv: 1 if argv[0] == "scp" else 0)
    assert H.push_scp("u", A, str(tmp_path), True) is False


# ---- #359 review follow-ups -----------------------------------------------------------------------------------------------
def test_push_scp_fails_on_mkdir_rc(monkeypatch, tmp_path):
    calls = []
    monkeypatch.setattr(H.subprocess, "call", lambda argv: calls.append(argv[0]) or (1 if argv[0] == "ssh" else 0))
    assert H.push_scp("u", A, str(tmp_path), True) is False
    assert "scp" not in calls, "nothing is copied into a directory that could not be made"


def test_unfetchable_after_bounded_retries(tmp_path, monkeypatch):
    """a re-staged host dir (sha mismatch) is retried MAX_TRIES passes, then recorded UNFETCHABLE and left alone"""
    monkeypatch.setattr(H, "MAX_TRIES", 3)
    write(tmp_path, row("u", B, 0))
    host = Host({"u": {"odb_sha256": A}})
    calls = []

    def fetch(h, u, d):
        calls.append(u)
        return host.fetch(h, u, d)
    for _ in range(2):
        got, failed = H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push, log=lambda *a: None)
        assert failed == [("u", B)] and H.harvest_once.unfetchable == []
    got, failed = H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push, log=lambda *a: None)
    assert failed == [] and H.harvest_once.unfetchable == [("u", B)]
    marks = [ln.split("\t") for ln in (tmp_path / "results_markers.tsv").read_text().splitlines()]
    assert marks[0][:3] == ["u", B, "UNFETCHABLE"] and "3 tries" in marks[0][6]
    H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push, log=lambda *a: None)
    assert len(calls) == 3, "an UNFETCHABLE pair is not fetched again"


def test_missing_host_dir_is_unfetchable_too(tmp_path, monkeypatch):
    """S81 results-file sweeps have no host dir at all: same bound, same record"""
    monkeypatch.setattr(H, "MAX_TRIES", 2)
    write(tmp_path, row("s81_unit", A, 0))
    for _ in range(2):
        H.harvest_once(str(tmp_path), fetch=lambda *a: False, push=Hub().push, log=lambda *a: None)
    assert H.harvest_once.unfetchable == [("s81_unit", A)]
    assert "no result on h1" in (tmp_path / "results_markers.tsv").read_text()


def test_latest_survives_a_compacted_results_file(tmp_path):
    """latest.json's index is re-resolved by the row text hash when results.tsv is rewritten"""
    hub = Hub()
    write(tmp_path, row("x", A, 0), row("u", B, 1))
    H.harvest_once(str(tmp_path), fetch=Host({"x": {"odb_sha256": A}, "u": {"odb_sha256": B}}).fetch, push=hub.push)
    # results.tsv compacted: x's row dropped, so B's row moves from index 1 to 0; then A of unit u is swept at index 1
    write(tmp_path, row("u", B, 1), row("u", A, 2))
    H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=hub.push)
    assert hub.files["u/result.json"]["odb_sha256"] == A, "A's row (index 1) is newer than B's re-resolved row (index 0)"


def test_once_exit_codes(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "harvest_once", lambda home: ([], [("u", A)]))
    monkeypatch.setattr(H.subprocess, "call", lambda argv: 0)
    assert H.main(["--home", str(tmp_path), "--once"]) == 1, "a failed pair makes --once exit 1"
    monkeypatch.setattr(H, "harvest_once", lambda home: ([], []))
    assert H.main(["--home", str(tmp_path), "--once"]) == 0
    monkeypatch.setattr(H.subprocess, "call", lambda argv: 1)
    assert H.main(["--home", str(tmp_path), "--once"]) == 1, "the final results.tsv push failing makes --once exit 1"


# ---- #364 review survivors ---------------------------------------------------------------------------------------------------
def test_latest_row_found_again_at_a_later_index(tmp_path):
    """the re-find loop: B's row moved to a LATER index than the stored one; an older A row must not take the unit file"""
    hub = Hub()
    write(tmp_path, row("x", A, 0), row("u", B, 1))                       # B harvested at index 1
    H.harvest_once(str(tmp_path), fetch=Host({"x": {"odb_sha256": A}, "u": {"odb_sha256": B}}).fetch, push=hub.push)
    write(tmp_path, row("y", A, 0), row("u", A, 2), row("u", B, 1))        # rewritten: A at 1, B's same row now at 2
    H.harvest_once(str(tmp_path), fetch=Host({"y": {"odb_sha256": A}, "u": {"odb_sha256": A}}).fetch, push=hub.push)
    assert hub.files[f"u/{A[:12]}/result.json"]["odb_sha256"] == A
    assert hub.files["u/result.json"]["odb_sha256"] == B, "B's re-found row (index 2) is newer than A's (index 1)"


def test_latest_row_gone_counts_as_minus_one(tmp_path):
    hub = Hub()
    write(tmp_path, row("x", A, 0), row("u", B, 1))                       # B at index 1
    H.harvest_once(str(tmp_path), fetch=Host({"x": {"odb_sha256": A}, "u": {"odb_sha256": B}}).fetch, push=hub.push)
    write(tmp_path, row("u", A, 2))                                       # B's row gone; A at index 0 (< the stale 1)
    H.harvest_once(str(tmp_path), fetch=Host({"u": {"odb_sha256": A}}).fetch, push=hub.push)
    assert hub.files["u/result.json"]["odb_sha256"] == A, "a vanished latest row is -1: any present row is newer"


def test_unreadable_result_goes_through_the_bounded_retry(tmp_path, monkeypatch):
    monkeypatch.setattr(H, "MAX_TRIES", 2)
    write(tmp_path, row("u", A, 0))

    def fetch(h, u, d):
        Path(d, "result.json").write_text("{not json")
        Path(d, "run.log").write_text("")
        return True
    H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push, log=lambda *a: None)
    H.harvest_once(str(tmp_path), fetch=fetch, push=Hub().push, log=lambda *a: None)
    assert H.harvest_once.unfetchable == [("u", A)]
    assert "unreadable result.json" in (tmp_path / "results_markers.tsv").read_text()


# ---- COORD 12-24: the hub copy is appended to, never overwritten (a row only on the hub must survive) -----------------------------------------
def test_push_appends_and_a_hub_only_row_survives(tmp_path):
    local, hub = tmp_path / "results.tsv", tmp_path / "hub"
    hub.mkdir()
    (hub / "results.tsv").write_text("a\nb\n")
    local.write_text("a\nb\nc\n")
    assert H.push_append_only(str(local), str(hub), "results.tsv", host=None) == 0
    assert (hub / "results.tsv").read_text() == "a\nb\nc\n" and not list(hub.glob(".results.tsv.push-*"))
    (hub / "results.tsv").write_text("a\nb\nc\nHUBONLY\n")                  # a row appended on the hub after the local master was last updated
    local.write_text("a\nb\nc\nd\n")
    assert H.push_append_only(str(local), str(hub), "results.tsv", host=None) == 3
    assert (hub / "results.tsv").read_text() == "a\nb\nc\nHUBONLY\n" and not list(hub.glob(".results.tsv.push-*"))


def test_push_refuses_a_hub_file_that_is_longer_or_different_and_says_so(tmp_path, capsys):
    local, hub = tmp_path / "r.tsv", tmp_path / "hub"
    hub.mkdir()
    (hub / "r.tsv").write_text("a\nb\nc\n")
    local.write_text("a\nb\n")                                               # the hub is longer: not a prefix
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None) == 3
    assert "NOT PUSHED r.tsv" in capsys.readouterr().out and (hub / "r.tsv").read_text() == "a\nb\nc\n"
    local.write_text("a\nX\nc\nd\n")                                         # longer but a different middle row
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None) == 3 and (hub / "r.tsv").read_text() == "a\nb\nc\n"


def test_push_creates_a_missing_hub_file_and_an_equal_file_is_ok(tmp_path):
    local, hub = tmp_path / "r.tsv", tmp_path / "hub"
    hub.mkdir()
    local.write_text("a\n")
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None) == 0 and (hub / "r.tsv").read_text() == "a\n"
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None) == 0


def test_push_appends_in_place_keeping_the_inode_and_waits_for_the_lock(tmp_path, capsys):
    import subprocess
    import time
    local, hub = tmp_path / "r.tsv", tmp_path / "hub"
    hub.mkdir()
    (hub / "r.tsv").write_text("a\n")
    ino = (hub / "r.tsv").stat().st_ino
    local.write_text("a\nb\n")
    holder = subprocess.Popen(["bash", "-c", 'exec 9>>"%s"; flock 9; echo held; sleep 4' % (hub / "r.tsv.lock")], stdout=subprocess.PIPE, text=True)
    assert holder.stdout.readline().strip() == "held"                          # a second process holds the lock
    t0 = time.time()
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None, lock_wait_s=1) == 75
    assert time.time() - t0 < 3.5 and (hub / "r.tsv").read_text() == "a\n" and not list(hub.glob(".r.tsv.push-*"))
    assert "lock" in capsys.readouterr().out
    holder.wait()
    assert H.push_append_only(str(local), str(hub), "r.tsv", host=None) == 0
    assert (hub / "r.tsv").read_text() == "a\nb\n" and (hub / "r.tsv").stat().st_ino == ino


def test_a_row_appended_on_the_hub_inside_the_gap_is_kept(tmp_path, monkeypatch):
    import subprocess
    local, hub = tmp_path / "r.tsv", tmp_path / "hub"
    hub.mkdir()
    (hub / "r.tsv").write_text("a\n")
    local.write_text("a\nb\n")
    real = subprocess.call

    def call(cmd, *a, **k):                       # the hub-only row lands right before the remote step runs (the old check-then-mv gap)
        if cmd[0] == "bash":
            with open(hub / "r.tsv", "a") as f:
                f.write("HUBONLY\n")
        return real(cmd, *a, **k)
    monkeypatch.setattr(H.subprocess, "call", call)
    H.push_append_only(str(local), str(hub), "r.tsv", host=None)
    text = (hub / "r.tsv").read_text()
    assert "HUBONLY" in text and text.startswith("a\n")                      # refused (not a prefix) or kept: never replaced


def test_main_pushes_both_files_each_pass(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(H, "harvest_once", lambda home: ([], []))
    monkeypatch.setattr(H, "push_append_only", lambda src, dest, name, **k: calls.append((name, src, dest)) or 0)
    assert H.main(["--home", str(tmp_path), "--once"]) == 0
    assert sorted(c[0] for c in calls) == ["results.tsv", "results_markers.tsv"] and all(c[2] == H.HUB for c in calls)
    monkeypatch.setattr(H, "push_append_only", lambda src, dest, name, **k: 3)
    assert H.main(["--home", str(tmp_path), "--once"]) == 1                    # a refused push makes the pass fail (loud, retried)


def test_a_failed_scp_removes_the_partial_copy_on_the_hub(monkeypatch):
    seen = []

    def call(cmd, *a, **k):
        seen.append(cmd)
        return 1 if cmd[0] == "scp" else 0
    monkeypatch.setattr(H.subprocess, "call", call)
    assert H.push_append_only("/x/r.tsv", "hubdir", "r.tsv") == 1
    assert [c[0] for c in seen] == ["scp", "ssh"] and seen[1][-1].startswith("rm -f hubdir/.r.tsv.push-")


def test_sweep_sync_uses_the_one_push_and_never_copies_over_the_hub_file():
    import subprocess
    sh = Path(H.__file__).with_name("sweep_sync.sh")
    text = sh.read_text()
    assert subprocess.run(["bash", "-n", str(sh)]).returncode == 0
    assert 'harvest.py" push' in text and "cp " not in text.replace("cp -", "") and "scp" not in text and "mv " not in text


def test_push_cli_appends_and_refuses_like_the_function(tmp_path):
    import subprocess
    local, hub = tmp_path / "local.tsv", tmp_path / "hub"
    hub.mkdir()
    (hub / "results.tsv").write_text("a\n")
    local.write_text("a\nb\n")
    run = lambda: subprocess.run(["python3", "-I", H.__file__, "push", "--local", str(local), "results.tsv", str(hub)], capture_output=True, text=True)
    assert run().returncode == 0 and (hub / "results.tsv").read_text() == "a\nb\n"
    (hub / "results.tsv").write_text("a\nb\nHUBONLY\n")
    local.write_text("a\nb\nc\n")
    r = run()
    assert r.returncode == 3 and "NOT PUSHED" in r.stdout and (hub / "results.tsv").read_text() == "a\nb\nHUBONLY\n"
