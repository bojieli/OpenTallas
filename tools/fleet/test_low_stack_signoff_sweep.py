"""The sweep of fork-side LOW-STACK-SIGNOFF rows (epyc14 / intel3 cannot reach the hub) into the hub list.
    python3 -m pytest -q tools/fleet/test_low_stack_signoff_sweep.py"""
import os
import subprocess
import sys
import threading
import time

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import low_stack_signoff as LSS  # noqa: E402
import low_stack_signoff_sweep as SW  # noqa: E402

HEAD = "\t".join(LSS.COLS)


def row(unit, host="epyc14", t="2026-12-17 10:00:00"):
    return "\t".join((t, unit, "/srv/k/" + unit, "/srv/k__s2aff/" + unit, host, "stage2 sign-off of counted routed unit %s (source /srv/k/%s)" % (unit, unit)))


@pytest.fixture
def hub(tmp_path):
    c = tmp_path / "coord"
    (c / "lanes").mkdir(parents=True)
    (c / "bin").mkdir()
    (c / "bin" / "post.sh").write_text("#!/bin/bash\nexit 0\n")
    return c


def ledger(c):
    f = c / "lanes" / "LOW-STACK-SIGNOFF.tsv"
    return f.read_text().splitlines() if f.exists() else []


def fake(files, posts=None, calls=None):
    """files: host -> text (str) or None (host unreadable)"""
    def run(argv, **kw):
        if argv[0] == "ssh":
            host = [a for a in argv if a in files][0]
            if calls is not None:
                calls.append(argv)
            if files[host] is None:
                raise subprocess.SubprocessError("down")
            return subprocess.CompletedProcess(argv, 0, files[host], "")
        if posts is not None:
            posts.append(argv)
        return subprocess.CompletedProcess(argv, 0, "", "")
    return run


def test_rows_from_both_hosts_reach_the_hub_list_once(hub):
    posts = []
    files = {"epyc14": HEAD + "\n" + row("u1") + "\n" + row("u2") + "\n", "intel3": HEAD + "\n" + row("u3", "intel3") + "\n"}
    r = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fake(files, posts))
    assert ledger(hub) == [HEAD, row("u1"), row("u2"), row("u3", "intel3")] and len(r["appended"]) == 3 and r["hosts"] == {"epyc14": 2, "intel3": 1}
    assert len(posts) == 1 and posts[0][:3] == ["bash", str(hub / "bin" / "post.sh"), "LOW-STACK-SIGNOFF"] and "3 row(s)" in posts[0][3] and posts[0][-1] == "lanes/LOW-STACK-SIGNOFF.tsv"


def test_a_second_sweep_appends_nothing_and_posts_nothing(hub):
    files = {"epyc14": HEAD + "\n" + row("u1") + "\n"}
    SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake(files))
    posts = []
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake(files, posts))
    assert r["appended"] == [] and ledger(hub) == [HEAD, row("u1")] and posts == []


def test_a_row_the_hub_already_has_is_not_duplicated_and_new_rows_still_come(hub):
    (hub / "lanes" / "LOW-STACK-SIGNOFF.tsv").write_text(HEAD + "\n" + row("u1") + "\n")
    files = {"epyc14": HEAD + "\n" + row("u1") + "\n" + row("u2") + "\n"}
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake(files))
    assert r["appended"] == [row("u2")] and ledger(hub) == [HEAD, row("u1"), row("u2")]


def test_the_same_row_on_two_hosts_or_twice_in_one_file_is_one_row(hub):
    files = {"epyc14": row("u1") + "\n" + row("u1") + "\n", "intel3": row("u1") + "\n"}
    SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fake(files))
    assert ledger(hub) == [HEAD, row("u1")]


def test_headers_blank_and_malformed_lines_are_not_rows(hub):
    files = {"epyc14": HEAD + "\n\n" + "only\ttwo\n" + row("u1") + "\textra\n" + "garbage line\n" + HEAD + "\n" + row("u2") + "\n"}
    SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake(files))
    assert ledger(hub) == [HEAD, row("u2")]


def test_an_unreadable_host_is_reported_and_does_not_stop_the_others(hub):
    files = {"epyc14": None, "intel3": row("u3", "intel3") + "\n"}
    r = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fake(files))
    assert r["hosts"] == {"epyc14": None, "intel3": 1} and ledger(hub) == [HEAD, row("u3", "intel3")]


def test_a_failing_ssh_exit_code_is_unreadable_not_empty(hub):
    def run(argv, **kw):
        return subprocess.CompletedProcess(argv, 255, "", "refused") if argv[0] == "ssh" else subprocess.CompletedProcess(argv, 0, "", "")
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=run)
    assert r["hosts"] == {"epyc14": None} and ledger(hub) == []


def test_a_host_that_is_not_the_hub_sweeps_nothing(tmp_path):
    stray = tmp_path / "stray"
    (stray / "lanes").mkdir(parents=True)                                            # lanes/ without bin/post.sh
    calls = []
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(stray), run=fake({"epyc14": row("u1") + "\n"}, calls=calls))
    assert "not the hub" in r["error"] and calls == [] and not (stray / "lanes" / "LOW-STACK-SIGNOFF.tsv").exists()


def test_the_remote_command_only_reads(hub):
    calls = []
    SW.sweep(["epyc14"], ["/srv/a", "/srv/b c"], coord=str(hub), run=fake({"epyc14": ""}, calls=calls))
    cmd = calls[0][-1]
    stripped = cmd.replace("2>/dev/null", "")                                       # the only redirection allowed: stderr to /dev/null
    assert calls[0][0] == "ssh" and "-n" in calls[0] and "BatchMode=yes" in calls[0]
    assert "find" in cmd and "cat" in cmd and "'/srv/b c'" in cmd and "-maxdepth" in cmd and "__s2aff" in cmd
    for forbidden in (">", "rm ", "mv ", "tee", "truncate", "sed -i", "dd ", "chmod", "ln "):
        assert forbidden not in stripped, forbidden


def test_dry_run_reads_but_writes_and_posts_nothing(hub):
    posts = []
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake({"epyc14": row("u1") + "\n"}, posts), dry_run=True)
    assert r["appended"] == [row("u1")] and ledger(hub) == [] and posts == []


def test_an_unwritable_hub_list_is_reported_and_appends_nothing(hub):
    f = hub / "lanes" / "LOW-STACK-SIGNOFF.tsv"
    f.write_text(HEAD + "\n")
    f.chmod(0o444)
    try:
        if os.access(f, os.W_OK):
            pytest.skip("running as a user that ignores file modes")
        r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fake({"epyc14": row("u1") + "\n"}))
        assert "could not write" in r["error"] and r["appended"] == []
    finally:
        f.chmod(0o644)


def test_the_launcher_fallback_file_is_what_the_sweep_reads(tmp_path):
    """the file stage2_close writes beside the fork is parsed as rows by the sweep (same columns, same row text)"""
    line = LSS._row("unit_a", "/srv/k/unit_a", "/srv/k__s2aff/unit_a", "epyc14", "stage2 sign-off of counted routed unit unit_a (source /srv/k/unit_a)", 0)
    assert SW.parse_rows(line + "\n") == [line]


# ---- round 2 of the review of #164
def fakeb(files, on_ssh=None, calls=None):
    """like fake(), but stdout is BYTES (the sweep reads bytes); on_ssh(host) runs when a host is read (a concurrent writer)"""
    def run(argv, **kw):
        if argv[0] == "ssh":
            host = [a for a in argv if a in files][0]
            if calls is not None:
                calls.append((argv, kw))
            if on_ssh:
                on_ssh(host)
            v = files[host]
            if v is None:
                raise subprocess.TimeoutExpired(argv, kw.get("timeout", 0))
            return subprocess.CompletedProcess(argv, 0, v if isinstance(v, bytes) else v.encode(), b"")
        return subprocess.CompletedProcess(argv, 0, "", "")
    return run


def test_a_non_utf8_byte_costs_that_character_not_the_hosts_rows(hub):
    bad = (row("u1") + "\n").encode().replace(b"u1", b"u\xff1") + (row("u2") + "\n").encode()
    files = {"epyc14": bad, "intel3": (row("u3", "intel3") + "\n").encode()}
    r = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fakeb(files))
    assert r["hosts"] == {"epyc14": 2, "intel3": 1} and len(r["appended"]) == 3 and row("u2") in ledger(hub) and row("u3", "intel3") in ledger(hub)
    assert any("u\ufffd1" in ln for ln in ledger(hub))
    again = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fakeb(files))                  # the replaced row is stable: idempotent
    assert again["appended"] == []


def test_a_non_utf8_byte_in_the_hub_list_does_not_stop_the_sweep(hub):
    orig = (HEAD + "\n").encode() + row("old").encode().replace(b"old", b"o\xfeld") + b"\n"
    (hub / "lanes" / "LOW-STACK-SIGNOFF.tsv").write_bytes(orig)
    r = SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fakeb({"epyc14": row("u1") + "\n"}))
    assert r["appended"] == [row("u1")] and r["error"] == ""
    assert (hub / "lanes" / "LOW-STACK-SIGNOFF.tsv").read_bytes().startswith(orig)                                # the old bytes are untouched


def test_a_row_written_between_the_read_and_the_append_is_not_appended_again(hub):
    """a concurrent writer puts u2 on the hub list while the second host is being read: the append re-reads under the lock"""
    def writer(host):
        if host == "intel3":
            with open(hub / "lanes" / "LOW-STACK-SIGNOFF.tsv", "a") as fh:
                fh.write(row("u2") + "\n")
    files = {"epyc14": row("u1") + "\n" + row("u2") + "\n", "intel3": row("u3", "intel3") + "\n"}
    (hub / "lanes" / "LOW-STACK-SIGNOFF.tsv").write_text(HEAD + "\n")
    r = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fakeb(files, on_ssh=writer))
    assert ledger(hub) == [HEAD, row("u2"), row("u1"), row("u3", "intel3")] and r["appended"] == [row("u1"), row("u3", "intel3")]


def test_the_append_waits_for_the_lock_and_two_sweeps_in_parallel_write_each_row_once(hub):
    import fcntl
    path = str(hub / "lanes" / "LOW-STACK-SIGNOFF.tsv")
    files = {"epyc14": row("u1") + "\n" + row("u2") + "\n"}
    lk = open(path + ".lock", "a")
    fcntl.flock(lk, fcntl.LOCK_EX)                                                                       # somebody else holds the list
    done = []
    t = threading.Thread(target=lambda: done.append(SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fakeb(files))))
    t.start()
    time.sleep(0.4)
    assert not done and ledger(hub) == []                                                                # blocked, nothing written without the lock
    fcntl.flock(lk, fcntl.LOCK_UN)
    lk.close()
    t.join(10)
    assert done and ledger(hub) == [HEAD, row("u1"), row("u2")]
    results = []
    ths = [threading.Thread(target=lambda: results.append(SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fakeb({"epyc14": row("u9") + "\n" + row("u8") + "\n"})))) for _ in range(6)]
    [x.start() for x in ths]
    [x.join(20) for x in ths]
    assert ledger(hub).count(row("u9")) == 1 and ledger(hub).count(row("u8")) == 1 and ledger(hub).count(HEAD) == 1
    assert sum(len(x["appended"]) for x in results) == 2


def test_a_list_without_its_final_newline_and_an_empty_list_are_handled_under_the_lock(hub):
    f = hub / "lanes" / "LOW-STACK-SIGNOFF.tsv"
    f.write_text(HEAD + "\n" + row("u0"))                                                                # no final newline
    SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fakeb({"epyc14": row("u1") + "\n"}))
    assert ledger(hub) == [HEAD, row("u0"), row("u1")]
    f.write_text("")                                                                                     # exists but empty: the header comes first
    SW.sweep(["epyc14"], ["/srv/s"], coord=str(hub), run=fakeb({"epyc14": row("u1") + "\n"}))
    assert ledger(hub) == [HEAD, row("u1")]


def test_the_scan_is_shallow_bounded_and_covers_scratch3(hub):
    calls = []
    SW.sweep(["epyc14"], None or SW.DEFAULT_ROOTS, coord=str(hub), run=fakeb({"epyc14": ""}, calls=calls), timeout=77)
    argv, kw = calls[0]
    assert "-maxdepth 5" in argv[-1] and "-maxdepth 8" not in argv[-1] and "/srv/opentallas-scratch3/claude" in argv[-1] and "/srv/opentallas-scratch2/claude" in argv[-1]
    assert "ConnectTimeout=90" in argv and kw["timeout"] == 77
    assert SW.MAX_DEPTH == 5 and "/srv/opentallas-scratch3/claude" in SW.DEFAULT_ROOTS and SW.HOST_TIMEOUT <= 300


def test_a_host_that_times_out_is_unreadable_and_the_others_still_land(hub):
    r = SW.sweep(["epyc14", "intel3"], ["/srv/s"], coord=str(hub), run=fakeb({"epyc14": None, "intel3": row("u3", "intel3") + "\n"}))
    assert r["hosts"] == {"epyc14": None, "intel3": 1} and ledger(hub) == [HEAD, row("u3", "intel3")]


def test_empty_and_nul_rows_are_not_rows():
    nul = row("u1").replace("u1", "u\x001")
    cells = row("u2").split("\t")
    no_unit, no_kit = "\t".join(cells[:1] + [""] + cells[2:]), "\t".join(cells[:2] + [" "] + cells[3:])
    assert SW.parse_rows("\t\t\t\t\t\n \t \t\t\t\t \n" + nul + "\n" + no_unit + "\n" + no_kit + "\n" + row("u2") + "\n") == [row("u2")]


def test_record_uses_the_same_locked_appender(hub):
    LSS.record("u1", "/k", "/f", "r", host="h", now=0, coord=str(hub), run=lambda argv, **kw: subprocess.CompletedProcess(argv, 0, "", ""))
    LSS.record("u1", "/k", "/f", "r", host="h", now=0, coord=str(hub), run=lambda argv, **kw: subprocess.CompletedProcess(argv, 0, "", ""))
    assert len(ledger(hub)) == 3 and ledger(hub)[0] == HEAD                                              # two identical events are two rows (no dedupe for record)
    assert (hub / "lanes" / "LOW-STACK-SIGNOFF.tsv.lock").exists()
