"""SDC provenance waiver ledger: the guarded appender (waiver_append.py).  All tests run on temp copies; the live hub ledger is never opened."""
import fcntl
import hashlib
import os
import subprocess
import sys
import threading
import time

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "die_plan"))
import waiver_append as W  # noqa: E402

OLD = [
    "sle_cland_w457_e_s9\t" + "a" * 64 + "\t/x/old.sdc\t" + "b" * 64 + "\t-40\t0\t1.04\t179fbf508c2e2780\towner 12-12 03:45 UTC: 3. yes\t2026-12-12",
    "sle_cland_w517_n_s10_2\t" + "c" * 64 + "\t/x/old2.sdc\t" + "d" * 64 + "\t-40\t0\t1.19\t6bd72e07570ad345\tquote\t2026-12-12",
]
TOP = "# SDC provenance waiver: rows written by COORD only.\n" + W.HEADER + "\n"


@pytest.fixture
def env(tmp_path):
    sdc = tmp_path / "kit" / "constraint.sdc"
    sdc.parent.mkdir()
    sdc.write_text("create_clock x\n")
    truth = tmp_path / "truth"
    truth.mkdir()
    (truth / "c7bf8d82ad6c204e.json").write_text("{}")
    led = tmp_path / "lanes" / "SDC-PROVENANCE-WAIVER.tsv"
    led.parent.mkdir()
    led.write_bytes((TOP + "\n".join(OLD) + "\n").encode())

    class E:
        pass
    e = E()
    e.tmp, e.sdc, e.truth, e.led = tmp_path, sdc, truth, led
    e.sha = hashlib.sha256(sdc.read_bytes()).hexdigest()
    return e


def row(e, **kw):
    f = dict(unit="sle_cland_w457_e_s9", odb_sha256="e" * 64, sdc_path=str(e.sdc), sdc_sha256=e.sha, overlay_in_min_ps="-40",
             overlay_out_min_ps="0", control_delta_ps="0.00", drc_truth_sha256="c7bf8d82ad6c204e", owner_quote="COORD 12-18 ruling", date="2026-12-18")
    f.update(kw)
    return "\t".join(f[c] for c in W.COLS)


def refused(e, rows, **kw):
    before = e.led.read_bytes()
    with pytest.raises(W.Refused) as x:
        W.append(e.led, rows, [str(e.truth)], out=lambda *_: None, **kw)
    assert e.led.read_bytes() == before                      # a refusal writes nothing
    assert not list(e.led.parent.glob("*.bak*"))
    return str(x.value)


def put(e, rows, **kw):
    return W.append(e.led, rows, [str(e.truth)], out=lambda *_: None, **kw)


def test_dry_run_prints_diff_writes_nothing(env):
    before = env.led.read_bytes()
    out = []
    d = W.append(env.led, [row(env)], [str(env.truth)], out=out.append)
    assert env.led.read_bytes() == before and not list(env.led.parent.glob("*.bak*")) and not (env.led.parent / (env.led.name + ".lock")).exists()
    assert d == out[0] and "+sle_cland_w457_e_s9\t" + "e" * 64 in d and d.startswith("--- a/SDC-PROVENANCE-WAIVER.tsv")
    assert [l for l in d.splitlines() if l.startswith("-") and not l.startswith("---")] == []


def test_write_appends_only_and_verifies(env):
    before = env.led.read_bytes()
    r = row(env)
    dry = put(env, [r])
    put(env, [r], write=True)
    live = env.led.read_bytes()
    assert live == before + (r + "\n").encode()                # header and old rows byte-identical, new bytes exactly the row
    bak = list(env.led.parent.glob("*.bak-waiver-*"))
    assert len(bak) == 1 and bak[0].read_bytes() == before
    d = subprocess.run(["diff", "-u", str(bak[0]), str(env.led)], capture_output=True, text=True).stdout
    assert d.splitlines()[2:] == dry.splitlines()[2:]          # `diff .bak live` equals the dry-run diff (labels apart)
    import signoff as SO
    got = [x for x in SO.sdc_waiver_rows(env.led) if x["odb_sha256"] == "e" * 64]
    assert len(got) == 1 and got[0]["sdc_sha256"] == env.sha and got[0]["date"] == "2026-12-18"       # the sign-off reader sees it


def test_ledger_without_final_newline_refused(env):
    env.led.write_bytes(env.led.read_bytes().rstrip(b"\n"))
    assert "newline" in refused(env, [row(env)], write=True)


def test_crlf_ledger_refused(env):
    env.led.write_bytes(env.led.read_bytes().replace(b"\n", b"\r\n"))
    assert "CR" in refused(env, [row(env)])


def test_missing_and_non_utf8_ledger_are_clean_errors(env):
    env.led.write_bytes(b"\xff\xfe\n")
    assert "UTF-8" in refused(env, [row(env)])
    env.led.unlink()
    with pytest.raises(W.Refused, match="unreadable"):
        put(env, [row(env)])
    with pytest.raises(W.Refused, match="unreadable"):
        W.read_rows(env.tmp / "nope.tsv")


def test_crlf_rows_file_refused(env):
    f = env.tmp / "r.tsv"
    f.write_bytes((row(env) + "\r\n").encode())
    with pytest.raises(W.Refused, match="CR"):
        W.read_rows(f)


@pytest.mark.parametrize("mut", [lambda r: r + "\textra", lambda r: r.rsplit("\t", 1)[0]])
def test_column_count(env, mut):
    assert "columns" in refused(env, [mut(row(env))])


def test_ledger_header_must_be_the_schema(env):
    env.led.write_text(TOP.replace("date", "day") + "\n".join(OLD) + "\n")
    assert "header" in refused(env, [row(env)])


@pytest.mark.parametrize("col,val", [
    ("odb_sha256", "e" * 63), ("odb_sha256", "E" * 64), ("odb_sha256", "g" * 64),
    ("sdc_sha256", "e" * 64 + "0"), ("sdc_sha256", "Z" * 64),
])
def test_sha_must_be_64_lowercase_hex(env, col, val):
    assert col in refused(env, [row(env, **{col: val})])


def test_sdc_path_sha_mismatch_refused(env):
    other = env.tmp / "kit" / "other.sdc"
    other.write_text("create_clock y\n")
    assert "does not equal sdc_sha256" in refused(env, [row(env, sdc_path=str(other))])


@pytest.mark.parametrize("p", ["relative/constraint.sdc", "/nonexistent/constraint.sdc"])
def test_sdc_path_must_be_an_absolute_existing_file(env, p):
    assert "sdc_path" in refused(env, [row(env, sdc_path=p)])


@pytest.mark.parametrize("v,ok", [("5.0", True), ("-5.0", True), ("0", True), ("5.01", False), ("-5.01", False), ("12.0", False),
                                  ("nan", False), ("inf", False), ("x", False), ("0_5", False), ("\u0663", False), ("1e0", False)])
def test_control_delta_threshold(env, v, ok):
    r = row(env, control_delta_ps=v)
    if ok:
        put(env, [r], write=True)
        assert env.led.read_text().endswith(r + "\n")
    else:
        assert "control_delta_ps" in refused(env, [r])


@pytest.mark.parametrize("col", ["overlay_in_min_ps", "overlay_out_min_ps"])
@pytest.mark.parametrize("v", ["abc", "nan", "1,5", "0_5", "1e1", "+3", "\u0663", "1.", ".5"])
def test_overlay_columns_must_be_numbers(env, col, v):
    assert col in refused(env, [row(env, **{col: v})])


def test_duplicate_against_ledger_refused(env):
    assert "already in the ledger" in refused(env, [row(env, odb_sha256="a" * 64)])


def test_duplicate_inside_batch_refused(env):
    assert "twice in the batch" in refused(env, [row(env), row(env, owner_quote="again")])


def test_same_unit_new_database_is_a_new_row(env):
    put(env, [row(env)], write=True)
    put(env, [row(env, odb_sha256="f" * 64)], write=True)
    assert env.led.read_text().count("sle_cland_w457_e_s9\t") == 3


def test_one_bad_row_refuses_the_whole_batch(env):
    assert "row 2" in refused(env, [row(env), row(env, odb_sha256="bad")])


def test_drc_truth_must_exist_as_a_file(env):
    assert "names no file" in refused(env, [row(env, drc_truth_sha256="0123456789abcdef")])
    with pytest.raises(W.Refused):
        W.append(env.led, [row(env)], [], out=lambda *_: None)             # no truth dir given: refused
    assert "16" in refused(env, [row(env, drc_truth_sha256="c7bf")])


def test_drc_truth_found_by_content_sha_prefix(env):
    f = env.truth / "result.json"
    f.write_text('{"real": 0}')
    s = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
    put(env, [row(env, drc_truth_sha256=s)], write=True)
    assert s in env.led.read_text()


def test_drc_truth_directory_does_not_count(env):
    (env.truth / "0123456789abcdef").mkdir()
    assert "names no file" in refused(env, [row(env, drc_truth_sha256="0123456789abcdef")])


@pytest.mark.parametrize("d", ["2026-13-01", "12-18-2026", "2026-12-1", "", "\u0662026-12-18"])
def test_date_must_be_iso(env, d):
    assert "date" in refused(env, [row(env, date=d)])


@pytest.mark.parametrize("col", ["unit", "owner_quote"])
def test_empty_or_padded_cells_refused(env, col):
    assert col in refused(env, [row(env, **{col: ""})])
    assert col in refused(env, [row(env, **{col: " x"})])


def test_verify_branches(env):
    b = b"hdr\nrow\n"
    add = b"new\n"
    live = b + add
    rows = [row(env)]
    dry = W.unified(b, live, "l")
    with pytest.raises(W.Refused, match=".bak is not"):
        W.verify(b, live, add, b"other\n", dry, "l", rows)
    with pytest.raises(W.Refused, match="old ledger bytes"):
        W.verify(b, b"HDR\nrow\nnew\n", add, b, dry, "l", rows)
    with pytest.raises(W.Refused, match="exactly the rows"):
        W.verify(b, live + b"x\n", add, b, dry, "l", rows)
    with pytest.raises(W.Refused, match="dry-run diff"):
        W.verify(b, live, add, b, "different", "l", rows)
    b2 = (W.HEADER + "\n").encode()
    live2 = b2 + add
    with pytest.raises(W.Refused, match="not readable"):
        W.verify(b2, live2, add, b2, W.unified(b2, live2, "l"), "l", rows)          # header fine, the rows are not in the file


def test_failed_verification_restores_the_ledger(env, monkeypatch):
    before = env.led.read_bytes()

    def boom(*a):
        raise W.Refused("verify: forced")
    monkeypatch.setattr(W, "verify", boom)
    with pytest.raises(W.Refused):
        put(env, [row(env)], write=True)
    assert env.led.read_bytes() == before


def test_write_takes_the_flock(env):
    r = row(env)
    rows = env.tmp / "rows.tsv"
    rows.write_text(r + "\n")
    before = env.led.read_bytes()
    lk = open(str(env.led) + ".lock", "w")
    fcntl.flock(lk, fcntl.LOCK_EX)
    p = subprocess.Popen([sys.executable, os.path.join(HERE, "waiver_append.py"), str(rows), "--ledger", str(env.led), "--truth-dir", str(env.truth), "--write", "--i-mean-it"],
                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    try:
        time.sleep(1.5)
        assert p.poll() is None and env.led.read_bytes() == before        # blocked behind the lock
    finally:
        fcntl.flock(lk, fcntl.LOCK_UN)
        lk.close()
    out, err = p.communicate(timeout=60)
    assert p.returncode == 0, err
    assert env.led.read_bytes() == before + (r + "\n").encode()


def test_concurrent_writers_do_not_lose_a_row(env):
    errs = []

    def go(i):
        try:
            put(env, [row(env, odb_sha256=("%x" % i) * 64)], write=True)
        except Exception as x:       # noqa: BLE001
            errs.append(x)
    ts = [threading.Thread(target=go, args=(i,)) for i in range(1, 5)]
    [t.start() for t in ts]
    [t.join() for t in ts]
    assert not errs and len([l for l in env.led.read_text().splitlines() if l.startswith("sle_cland_w457_e_s9")]) == 5


def fake_coord(env):
    c = env.tmp
    (c / "bin").mkdir()
    (c / "bin" / "coord-commit.sh").write_text('echo "$@" > "$(dirname "$0")/called"\necho committed\n')
    return c


def test_never_commits_unless_asked(env):
    c = fake_coord(env)
    put(env, [row(env)], write=True, coord=c)
    assert not (c / "bin" / "called").exists()


def test_commit_flag_calls_coord_commit(env):
    c = fake_coord(env)
    put(env, [row(env)], write=True, commit=True, coord=c)
    assert "lanes/SDC-PROVENANCE-WAIVER.tsv" in (c / "bin" / "called").read_text()


def test_dry_run_never_commits_even_with_commit(env):
    c = fake_coord(env)
    put(env, [row(env)], write=False, commit=True, coord=c)
    assert not (c / "bin" / "called").exists()


def run_cli(env, rows, *args):
    f = env.tmp / "rows.tsv"
    f.write_text("\n".join(rows) + "\n")
    return subprocess.run([sys.executable, os.path.join(HERE, "waiver_append.py"), str(f), "--ledger", str(env.led), "--truth-dir", str(env.truth), "--i-mean-it", *args],
                          capture_output=True, text=True)


def test_cli_dry_run_default_and_refusal_exit_code(env):
    before = env.led.read_bytes()
    r = run_cli(env, [row(env)])
    assert r.returncode == 0 and "+sle_cland_w457_e_s9" in r.stdout and env.led.read_bytes() == before
    r = run_cli(env, [row(env, control_delta_ps="9")], "--write")
    assert r.returncode == 2 and "REFUSED" in r.stderr and env.led.read_bytes() == before


def test_cli_commit_needs_write(env):
    r = run_cli(env, [row(env)], "--commit")
    assert r.returncode == 2 and "--commit needs --write" in r.stderr


def test_the_row_header_line_in_the_input_is_skipped(env):
    r = run_cli(env, [W.HEADER, row(env)], "--write")
    assert r.returncode == 0 and env.led.read_text().count(W.HEADER) == 1


def test_relative_sdc_path_refused_even_when_it_resolves(env, monkeypatch):
    monkeypatch.chdir(env.sdc.parent)
    assert "absolute" in refused(env, [row(env, sdc_path="constraint.sdc")])


def test_empty_batch_refused(env):
    assert "no rows" in refused(env, [])


# ---- crash safety: any failure after the .bak puts the old ledger back, byte for byte, and no temp file survives

def clean_after(env, before):
    assert env.led.read_bytes() == before
    assert not list(env.led.parent.glob("*.tmp.*"))


def test_enospc_while_writing_the_temp_file(env, monkeypatch):
    before = env.led.read_bytes()
    real = os.fsync

    def full(fd):
        raise OSError(28, "No space left on device")
    monkeypatch.setattr(os, "fsync", full)
    with pytest.raises(OSError):
        put(env, [row(env)], write=True)
    monkeypatch.setattr(os, "fsync", real)
    clean_after(env, before)


def test_failed_rename_leaves_the_ledger_alone(env, monkeypatch):
    before = env.led.read_bytes()
    monkeypatch.setattr(os, "replace", lambda *a: (_ for _ in ()).throw(OSError(5, "EIO")))
    with pytest.raises(OSError):
        put(env, [row(env)], write=True)
    monkeypatch.undo()
    clean_after(env, before)


def test_crash_inside_verify_restores(env, monkeypatch):
    before = env.led.read_bytes()
    monkeypatch.setattr(W, "verify", lambda *a: (_ for _ in ()).throw(RuntimeError("boom")))
    with pytest.raises(RuntimeError):
        put(env, [row(env)], write=True)
    clean_after(env, before)


def test_keyboard_interrupt_after_the_rename_restores(env, monkeypatch):
    before = env.led.read_bytes()
    monkeypatch.setattr(W, "verify", lambda *a: (_ for _ in ()).throw(KeyboardInterrupt()))
    with pytest.raises(KeyboardInterrupt):
        put(env, [row(env)], write=True)
    clean_after(env, before)


def test_verify_refusal_restores(env, monkeypatch):
    before = env.led.read_bytes()
    monkeypatch.setattr(W, "verify", lambda *a: (_ for _ in ()).throw(W.Refused("verify: forced")))
    with pytest.raises(W.Refused):
        put(env, [row(env)], write=True)
    clean_after(env, before)


def test_the_write_is_never_in_place(env, monkeypatch):
    inode = env.led.stat().st_ino
    put(env, [row(env)], write=True)
    assert env.led.stat().st_ino != inode                      # temp file renamed over, not appended to
    assert not list(env.led.parent.glob("*.tmp.*"))


def test_mode_is_kept(env):
    os.chmod(env.led, 0o640)
    put(env, [row(env)], write=True)
    assert env.led.stat().st_mode & 0o777 == 0o640


def test_path_and_sha_printed_before_the_write(env, monkeypatch):
    seen = []
    monkeypatch.setattr(W, "atomic_write", lambda *a, **k: seen.append(list(out)) or (_ for _ in ()).throw(RuntimeError("stop")))
    out = []
    with pytest.raises(RuntimeError):
        W.append(env.led, [row(env)], [str(env.truth)], write=True, out=out.append)
    assert seen and "LEDGER %s sha256 %s" % (env.led.resolve(), hashlib.sha256(env.led.read_bytes()).hexdigest()) in seen[0][0]


def test_cli_write_needs_explicit_ledger(env):
    f = env.tmp / "r.tsv"
    f.write_text(row(env) + "\n")
    r = subprocess.run([sys.executable, os.path.join(HERE, "waiver_append.py"), str(f), "--truth-dir", str(env.truth), "--write", "--i-mean-it"], capture_output=True, text=True)
    assert r.returncode == 2 and "explicit --ledger" in r.stderr


def test_cli_write_outside_coord_lanes_needs_i_mean_it(env):
    f = env.tmp / "r.tsv"
    f.write_text(row(env) + "\n")
    before = env.led.read_bytes()
    r = subprocess.run([sys.executable, os.path.join(HERE, "waiver_append.py"), str(f), "--ledger", str(env.led), "--truth-dir", str(env.truth), "--write"],
                       capture_output=True, text=True)
    assert r.returncode == 2 and "outside" in r.stderr and env.led.read_bytes() == before
    assert "LEDGER " + os.path.realpath(env.led) in subprocess.run([sys.executable, os.path.join(HERE, "waiver_append.py"), str(f), "--ledger", str(env.led),
                                                                  "--truth-dir", str(env.truth)], capture_output=True, text=True).stderr


def test_commit_failure_is_reported_honestly(env):
    c = env.tmp
    (c / "bin").mkdir()
    (c / "bin" / "coord-commit.sh").write_text("echo nope\nexit 1\n")
    r = run_cli(env, [row(env)], "--write", "--commit", "--coord", str(c))
    assert r.returncode == 3 and "APPENDED AND VERIFIED" in r.stderr and "FAILED" in r.stderr and "nothing appended" not in r.stderr
    assert row(env) in env.led.read_text()
