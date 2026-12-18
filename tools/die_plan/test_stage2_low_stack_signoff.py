"""LAYER-DEFAULT 12-17, COORD ruling: a stage-2 sign-off fork of an ALREADY ROUTED unit that sits below M9 is admitted with an auto-recorded reason (an owner-exception
class created by COORD for sign-off), visibly (one line in lanes/LOW-STACK-SIGNOFF.tsv per fork); a fresh route of the same kit, a fork whose source has no routed
database and a fork command that does not come from the stage2 launcher are held.
    python3 -m pytest -q tools/die_plan/test_stage2_low_stack_signoff.py"""
import json
import os
import re
import stat
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "fleet"))
sys.path.insert(0, str(HERE.parent / "autopilot"))
import low_stack_signoff as LSS  # noqa: E402
import ot_m12_hold as H  # noqa: E402
import stage1_resume as S1  # noqa: E402
import stage2_close as S2  # noqa: E402

M8 = "export MAX_ROUTING_LAYER = M8\n"
M9 = "export MAX_ROUTING_LAYER = M9\n"
LOW = ("OT_ALLOW_LOW_STACK", "OT_ALLOW_LOW_STACK_REASON")


@pytest.fixture(autouse=True)
def _env(monkeypatch, tmp_path):
    for k in LOW + ("OT_LAYER_PROBE",):
        monkeypatch.delenv(k, raising=False)
    monkeypatch.setattr(H, "EXCEPTIONS", "/nonexistent")
    coord = tmp_path / "coord"
    (coord / "lanes").mkdir(parents=True)
    (coord / "bin").mkdir()
    (coord / "bin" / "post.sh").write_text("#!/bin/bash\nexit 0\n")
    monkeypatch.setenv("COORD_DIR", str(coord))
    return coord


def source(tmp_path, cfg=M8, routed=True, db="6_final.odb", size=1 << 17, stage1=True, name="unit_a", age=100):
    k = tmp_path / "gen" / name
    base = k / "run" / "results" / "asap7" / "top" / "base"
    base.mkdir(parents=True)
    (k / "config.mk").write_text(cfg)
    (k / "stack_ceiling.json").write_text(json.dumps({"effective_signal_max": "M8"}))
    (base / "4_cts.odb").write_text("x")
    if stage1:
        (k / "stage1_a").mkdir()
        (k / "stage1_a" / "signoff.json").write_text(json.dumps({"tier": "ROUTED"}))
    if routed:
        f = base / db
        f.write_bytes(b"x" * size)
        t = os.stat(k / "config.mk").st_mtime + age
        os.utime(f, (t, t))                                              # the route came after the kit was generated
    (tmp_path / "gen" / "run_kit.sh").write_text("#!/bin/bash\n")
    return k, base


class FakePopen:
    """captures the launcher's `setsid stage1_resume ...` start only; every other process (post.sh, ssh) is real"""
    calls = []
    real = subprocess.Popen

    def __new__(cls, argv, **kw):
        if argv and argv[0] == "setsid":
            cls.calls.append((argv, kw))
            return object.__new__(cls)
        return cls.real(argv, **kw)


@pytest.fixture
def popen(monkeypatch):
    FakePopen.calls = []
    monkeypatch.setattr(S2.subprocess, "Popen", FakePopen)
    return FakePopen


def ledger(coord):
    f = coord / "lanes" / "LOW-STACK-SIGNOFF.tsv"
    return [ln.split("\t") for ln in f.read_text().splitlines()] if f.exists() else []


def job_of(fork_kit, **kw):
    _, c = S1.plan(fork_kit, **dict(dict(stage=2, mode="cts"), **kw))
    return c[c.index("--") + 1:]


def test_a_stage2_fork_of_a_routed_m8_kit_is_admitted_with_the_reason_and_one_ledger_line(tmp_path, popen, _env):
    k, base = source(tmp_path)
    out = S2.affinity_fork(k, base, launch=True)
    reason = "stage2 sign-off of counted routed unit unit_a (source %s)" % k
    assert out["low_stack_signoff"] == reason and out["low_stack_signoff_recorded"] == "local"
    argv, kw = popen.calls[0]
    assert kw["env"]["OT_ALLOW_LOW_STACK"] == "1" and kw["env"]["OT_ALLOW_LOW_STACK_REASON"] == reason          # the launcher's environment
    fork = Path(out["fork"])
    assert json.loads((fork / "stack_ceiling.json").read_text())["low_stack_reason"] == reason                # the fork's own receipt
    assert "low_stack_reason" not in json.loads((k / "stack_ceiling.json").read_text())                      # the hard-linked source file is untouched
    rows = ledger(_env)
    assert rows[0] == list(LSS.COLS) and len(rows) == 2
    t, unit, kit, forkcol, host, why = rows[1]
    assert (unit, kit, forkcol, why) == ("unit_a", str(k), out["fork"], reason) and host and t
    # the real job the launcher queues is admitted by the hold with that environment ...
    assert H.refusal(out["fork"], job_of(out["fork"]), env=dict(kw["env"])) == ""


def test_the_same_kit_as_a_fresh_route_is_held(tmp_path, popen):
    k, base = source(tmp_path)
    S2.affinity_fork(k, base, launch=True)
    fresh = [["bash", "run_kit.sh", str(k), "route"], ["bash", "run_kit.sh", str(k)], ["bash", "run_kit.sh", str(k), "finish"], job_of(str(k), stage=1, mode="eco")]
    for cmd in fresh:
        assert H.refusal(str(k), cmd, env={}).startswith("HELD (LAYER-DEFAULT"), cmd                       # the source kit has no reason of its own


def test_a_stage2_job_command_without_the_launcher_environment_is_held(tmp_path, popen):
    """a crafted job: the stage-2 command of another (unforked) kit, queued by hand -- no launcher, no environment, no receipt"""
    other, _ = source(tmp_path)
    assert H.refusal(str(other), job_of(str(other)), env={}).startswith("HELD (LAYER-DEFAULT")
    assert H.refusal(str(other), job_of(str(other)), env={"OT_ALLOW_LOW_STACK": "1"}).startswith("HELD (LAYER-DEFAULT")      # the flag alone is not a reason


def test_a_fork_whose_source_has_no_routed_database_gets_no_reason_and_is_held(tmp_path, popen, _env):
    k, base = source(tmp_path, routed=False)
    out = S2.affinity_fork(k, base, launch=True)
    assert "low_stack_signoff" not in out and "OT_ALLOW_LOW_STACK" not in popen.calls[0][1]["env"]
    assert not (Path(out["fork"]) / "stack_ceiling.json").read_text().count("low_stack_reason") and ledger(_env) == []
    assert H.refusal(out["fork"], job_of(out["fork"]), env=dict(popen.calls[0][1]["env"])).startswith("HELD (LAYER-DEFAULT")


@pytest.mark.parametrize("kw,ok", [
    (dict(), True), (dict(db="5_2_route.odb"), True),
    (dict(size=0), False), (dict(size=1000), False),                               # an empty / stub file is no route
    (dict(db="5_route.odb"), False),                                                # a lone 5_route.odb is no route
    (dict(stage1=False), False),                                                    # no stage-1 ROUTED record
    (dict(routed=False), False)])
def test_the_routed_database_check_reads_the_kits_own_result_files(tmp_path, kw, ok):
    k, _ = source(tmp_path, **kw)
    assert LSS.routed_database(k) is ok, kw


def test_a_database_older_than_the_kits_config_or_dated_1970_is_not_a_route(tmp_path):
    k, base = source(tmp_path, age=-100)                                           # older than config.mk: from a previous generation
    assert LSS.routed_database(k) is False
    k, base = source(tmp_path, name="unit_b")
    os.utime(base / "6_final.odb", (0, 0))
    assert LSS.routed_database(k) is False
    k, base = source(tmp_path, name="unit_e")                                      # a copy that reset every date to 1970: config.mk older still, database newer than it
    os.utime(k / "config.mk", (5, 5))
    os.utime(base / "6_final.odb", (10, 10))
    assert LSS.routed_database(k) is False


def test_a_symlinked_database_or_directory_is_not_a_route(tmp_path):
    other, obase = source(tmp_path, name="other_run")                              # a real routed database of ANOTHER run
    assert LSS.routed_database(other) is True
    k, base = source(tmp_path, routed=False, name="unit_c")
    (base / "6_final.odb").symlink_to(obase / "6_final.odb")
    assert LSS.routed_database(k) is False
    k2, base2 = source(tmp_path, routed=False, name="unit_d")
    import shutil
    shutil.rmtree(k2 / "run" / "results" / "asap7" / "top")
    (k2 / "run" / "results" / "asap7" / "top").symlink_to(obase.parent)             # the whole results directory is another run's
    assert LSS.routed_database(k2) is False


def test_an_os_error_while_checking_the_database_is_no_route(tmp_path, monkeypatch):
    k, _ = source(tmp_path)
    assert LSS.routed_database(k) is True
    real_lstat, real_glob = os.lstat, LSS.glob.glob

    def lstat(path, *a, **kw):
        if str(path).endswith(".odb"):
            raise OSError("io")                                                    # only the database itself is unreadable ...
        return real_lstat(path, *a, **kw)
    monkeypatch.setattr(LSS.os, "lstat", lstat)
    monkeypatch.setattr(LSS.glob, "glob", lambda pat, **kw: [str(_) for _ in (Path(k) / "run/results/asap7/top/base").glob("*.odb")] if pat.endswith(".odb") else real_glob(pat, **kw))
    assert LSS.routed_database(k) is False                                         # ... though the glob still finds it
    monkeypatch.undo()
    monkeypatch.setattr(LSS.os, "stat", lambda *a, **kw: (_ for _ in ()).throw(OSError("io")))
    assert LSS.routed_database(k) is False and LSS.grant(k, "u", 2) == {}


def test_a_failing_ceiling_reader_is_not_below_m9(tmp_path, monkeypatch):
    k, _ = source(tmp_path)
    assert LSS.below_m9(k) is True
    monkeypatch.setattr(H, "effective_ceiling", lambda text: (_ for _ in ()).throw(ValueError("x")))
    assert LSS.below_m9(k) is False and LSS.grant(k, "u", 2) == {}
    monkeypatch.undo()
    (k / "config.mk").unlink()
    assert LSS.below_m9(k) is False                                                  # an unreadable config.mk: nothing to except


def test_an_unreadable_kit_is_not_routed(tmp_path):
    assert LSS.routed_database(tmp_path / "gone") is False and LSS.grant(tmp_path / "gone", "u", 2) == {}


@pytest.mark.parametrize("stage", [1, 0, None, "x"])
def test_only_stage_2_is_granted(tmp_path, stage):
    k, _ = source(tmp_path)
    assert LSS.grant(k, "unit_a", stage) == {}
    assert LSS.grant(k, "unit_a", 2)["OT_ALLOW_LOW_STACK"] == "1"


def test_an_m9_kit_needs_no_exception_and_leaves_no_ledger_line(tmp_path, popen, _env):
    k, base = source(tmp_path, cfg=M9)
    out = S2.affinity_fork(k, base, launch=True)
    assert "low_stack_signoff" not in out and ledger(_env) == []
    assert "OT_ALLOW_LOW_STACK" not in popen.calls[0][1]["env"]


def test_a_dry_run_grants_the_fork_receipt_but_writes_no_ledger_line(tmp_path, popen, _env):
    k, base = source(tmp_path)
    out = S2.affinity_fork(k, base, launch=False)
    assert out["low_stack_signoff"] and "launched" not in out and not popen.calls and ledger(_env) == []


def test_a_ledger_that_cannot_be_written_is_kept_beside_the_fork_and_said(tmp_path, popen, monkeypatch, capsys):
    k, base = source(tmp_path)
    monkeypatch.setattr(LSS, "record", lambda *a, **kw: "")                    # the hub unreachable (record() never raises: it returns '')
    out = S2.affinity_fork(k, base, launch=True)
    assert out["low_stack_signoff_recorded"] == "" and "could not be recorded" in capsys.readouterr().out
    local = Path(out["fork"]).parent / "LOW-STACK-SIGNOFF.tsv"
    assert "stage2 sign-off of counted routed unit unit_a" in local.read_text() and popen.calls            # the sign-off still launches


def test_record_writes_a_header_once_posts_with_post_sh_and_never_raises(tmp_path, _env):
    posts = []
    post = _env / "bin" / "post.sh"
    run = lambda argv, **kw: posts.append(argv) or subprocess.CompletedProcess(argv, 0, "", "")      # noqa: E731
    assert LSS.record("u1", "/k1", "/f1", "r1", host="h1", now=0, run=run) == "local"
    assert LSS.record("u2", "/k2", "/f2", "r2", host="h2", now=0, run=run) == "local"
    rows = ledger(_env)
    assert [r[1] for r in rows] == ["unit", "u1", "u2"] and rows[1][4:] == ["h1", "r1"] and len(posts) == 2
    assert posts[0][:3] == ["bash", str(post), "LOW-STACK-SIGNOFF"] and posts[0][-1] == "lanes/LOW-STACK-SIGNOFF.tsv"
    ledger_path = _env / "lanes" / "LOW-STACK-SIGNOFF.tsv"
    ledger_path.chmod(0o444)
    try:
        if os.access(ledger_path, os.W_OK):
            pytest.skip("running as a user that ignores file modes")
        assert LSS.record("u3", "/k", "/f", "r", run=run) == ""
    finally:
        ledger_path.chmod(0o644)


def test_the_hub_is_written_over_ssh_when_this_host_has_no_coord(tmp_path, monkeypatch):
    monkeypatch.setenv("COORD_DIR", str(tmp_path / "none"))
    seen = {}

    def run(argv, **kw):
        seen.update(argv=argv, input=kw.get("input"))
        return subprocess.CompletedProcess(argv, 0, "", "")
    assert LSS.record("u1", "/k1", "/f1", "r1", host="h1", now=0, run=run) == "intel2"
    assert seen["argv"][0] == "ssh" and "LOW-STACK-SIGNOFF.tsv" in seen["argv"][-1] and seen["input"].startswith("1970") is False and "\tu1\t/k1\t/f1\th1\tr1" in seen["input"]
    assert LSS.record("u1", "/k1", "/f1", "r1", run=lambda argv, **kw: subprocess.CompletedProcess(argv, 255, "", "down")) == ""


# ---- the receipt is scoped: this fork path, a stage-2 runner command, nothing else
def forked(tmp_path, popen):
    k, base = source(tmp_path)
    out = S2.affinity_fork(k, base, launch=True)
    return out["fork"], dict(popen.calls[0][1]["env"])


def test_the_fork_receipt_is_scoped_to_its_path_and_stage_2(tmp_path, popen):
    fork, _ = forked(tmp_path, popen)
    rec = json.loads((Path(fork) / "stack_ceiling.json").read_text())
    assert rec["low_stack_scope"] == {"scope": "stage2", "path": fork} and rec["low_stack_reason"]
    assert "stage2_signoff_exception" not in rec


def test_the_scoped_receipt_admits_only_the_stage2_runner_on_its_own_path(tmp_path, popen):
    fork, _ = forked(tmp_path, popen)
    assert H.refusal(fork, job_of(fork), env={}) == ""                                  # the stage-2 job the launcher queues: admitted by the receipt alone
    held = [["bash", "run_kit.sh", fork, "route"], ["bash", "run_kit.sh", fork, "finish"], ["bash", "run_kit.sh", fork],
            ["bash", "run_kit_stage1.sh", fork, "route"],                                # no OT_STAGE=2
            ["bash", "-c", "OT_STAGE=1 bash /g/run_kit_stage1.sh %s route 64 16" % fork],
            ["bash", "-c", "OT_STAGE=2 bash /g/run_kit.sh %s route 64 16" % fork],         # OT_STAGE=2 but not the stage-2 runner
            ["bash", "-c", "OT_STAGE=2 bash /g/run_kit_stage1.sh %s route 64 16; bash run_kit.sh %s route" % (fork, fork)],   # next to a plain route
            ["bash", "-c", "OT_STAGE=2 bash /g/run_kit_stage1.sh %s route 64 16; python3 stage1_resume.py %s --from cts" % (fork, fork)],
            job_of(fork, stage=1, mode="eco"), ["make", "-C", fork, "route"]]
    for cmd in held:
        assert H.refusal(fork, cmd, env={}).startswith("HELD (LAYER-DEFAULT"), cmd


def test_a_copy_of_the_fork_directory_is_held_with_the_same_receipt(tmp_path, popen):
    import shutil
    fork, _ = forked(tmp_path, popen)
    copy = str(tmp_path / "copy_of_fork")
    shutil.copytree(fork, copy, symlinks=True)
    assert json.loads((Path(copy) / "stack_ceiling.json").read_text())["low_stack_reason"]             # the copy carries the receipt ...
    assert H.refusal(copy, job_of(copy), env={}).startswith("HELD (LAYER-DEFAULT")                      # ... for another path: no licence
    assert H.refusal(fork, job_of(fork), env={}) == ""


def test_a_receipt_with_a_malformed_scope_is_no_licence(tmp_path, popen):
    fork, _ = forked(tmp_path, popen)
    f = Path(fork) / "stack_ceiling.json"
    rec = json.loads(f.read_text())
    for scope in ("stage2", {"scope": "stage2"}, {"scope": "stage1", "path": fork}, {"scope": "stage2", "path": 7}, {"scope": "stage2", "path": fork + "x"}, []):
        f.write_text(json.dumps(dict(rec, low_stack_scope=scope)))
        assert H.refusal(fork, job_of(fork), env={}).startswith("HELD (LAYER-DEFAULT"), scope


def test_a_stray_coord_without_post_sh_is_not_the_hub(tmp_path, monkeypatch):
    """epyc8 / 9 / 10 / 14 have a stray ~/coord/lanes and no bin/post.sh: the row goes to the hub over ssh, never into a private file nobody reads"""
    coord = tmp_path / "stray"
    (coord / "lanes").mkdir(parents=True)
    monkeypatch.setenv("COORD_DIR", str(coord))
    seen = {}

    def run(argv, **kw):
        seen.update(argv=argv, input=kw.get("input"))
        return subprocess.CompletedProcess(argv, 0, "", "")
    assert LSS.record("u1", "/k1", "/f1", "r1", host="h1", now=0, run=run) == "intel2"
    assert seen["argv"][0] == "ssh" and "\tu1\t/k1\t/f1\th1\tr1" in seen["input"]
    assert not (coord / "lanes" / "LOW-STACK-SIGNOFF.tsv").exists()
    assert LSS.record("u1", "/k1", "/f1", "r1", run=lambda argv, **kw: subprocess.CompletedProcess(argv, 255, "", "down")) == ""        # the hub unreachable


def fake_ssh(tmp_path, monkeypatch, rc):
    bindir = tmp_path / "fakebin"
    bindir.mkdir()
    ssh = bindir / "ssh"
    ssh.write_text("#!/bin/bash\ncat > %s\nexit %d\n" % (tmp_path / "ssh_stdin", rc))
    ssh.chmod(0o755)
    monkeypatch.setenv("PATH", str(bindir) + ":" + os.environ["PATH"])
    return tmp_path / "ssh_stdin"


def test_a_build_host_with_a_stray_coord_reaches_the_hub_through_the_launcher(tmp_path, popen, monkeypatch, capsys):
    stray = tmp_path / "stray"
    (stray / "lanes").mkdir(parents=True)
    monkeypatch.setenv("COORD_DIR", str(stray))
    got = fake_ssh(tmp_path, monkeypatch, 0)
    k, base = source(tmp_path)
    out = S2.affinity_fork(k, base, launch=True)
    assert out["low_stack_signoff_recorded"] == "intel2" and "unit_a" in got.read_text()
    assert not (stray / "lanes" / "LOW-STACK-SIGNOFF.tsv").exists() and "WARN" not in capsys.readouterr().out


def test_a_host_that_cannot_reach_the_hub_keeps_the_row_and_says_so(tmp_path, popen, monkeypatch, capsys):
    """epyc14 / intel3: no route to the hub at all"""
    stray = tmp_path / "stray"
    (stray / "lanes").mkdir(parents=True)
    monkeypatch.setenv("COORD_DIR", str(stray))
    fake_ssh(tmp_path, monkeypatch, 255)
    k, base = source(tmp_path)
    out = S2.affinity_fork(k, base, launch=True)
    assert out["low_stack_signoff_recorded"] == "" and "could not be recorded on the hub" in capsys.readouterr().out
    assert "unit_a" in (Path(out["fork"]).parent / "LOW-STACK-SIGNOFF.tsv").read_text() and popen.calls


def test_the_row_is_one_clean_line_even_for_a_hostile_or_non_utf8_name(tmp_path, _env):
    bad = os.fsdecode(b"/srv/k\xff\xfeit")                                              # a kit name that is not UTF-8: lone surrogates
    assert LSS.record("u\t1\n2", bad, "/f\r1", "why\tnot\nso", host="h", now=0) == "local"
    rows = ledger(_env)
    assert len(rows) == 2 and len(rows[1]) == 6 and rows[1][1] == "u 1 2" and "\\udcff" in rows[1][2] and rows[1][5] == "why not so"
    LSS._row("u", bad, "/f", "h", "r", 0).encode("utf-8")                                                  # the row is plain text any writer can encode (the fork-side fallback file)
    assert LSS._row("a\tb", "c\nd", "e", "f", "g\rh", 0).count("\t") == 5 and "\n" not in LSS._row("a\tb", "c\nd", "e", "f", "g", 0)


def test_record_never_raises(tmp_path, monkeypatch):
    monkeypatch.setattr(LSS.time, "strftime", lambda *a: (_ for _ in ()).throw(ValueError("x")))
    assert LSS.record("u", "/k", "/f", "r") == ""


def canon(tmp_path, popen):
    fork, _ = forked(tmp_path, popen)
    return fork, job_of(fork)


def test_the_canonical_launcher_command_is_admitted_with_an_empty_environment(tmp_path, popen):
    fork, job = canon(tmp_path, popen)
    assert job[:2] == ["bash", "-c"] and len(job) == 3 and job[2].startswith("OT_STAGE=2 bash ") and job[2].endswith("; rc=$?; exit $rc")
    assert H.canonical_stage2_kit(job) == fork
    assert H.refusal(fork, job, env={}) == ""
    # whitespace normalisation: runs of spaces / tabs, leading and trailing blanks, another mem / thread count
    assert H.refusal(fork, ["bash", "-c", "  " + job[2].replace(" ", "\t  ") + "\t"], env={}) == ""
    assert H.refusal(fork, ["bash", "-c", job[2].replace(" 64 16;", " 128 32;")], env={}) == ""
    # the very command stage1_resume.plan builds for the fork, byte for byte
    _, c = S1.plan(fork, stage=2, mode="cts")
    assert c[c.index("--") + 1:] == job


@pytest.mark.parametrize("run", ["{run}", "OT_STAGE=2 bash {r} {f} route 64 16"])
@pytest.mark.parametrize("before", [
    "(export OT_STAGE=2)", "export OT_STAGE=2 | cat", "export OT_STAGE=2 &", "false && export OT_STAGE=2", "echo $(export OT_STAGE=2)", "echo `export OT_STAGE=2`",
    "f() { export OT_STAGE=2; }; f", "f() { OT_STAGE=2; }", "cat <<EOF\nexport OT_STAGE=2\nEOF", "true || export OT_STAGE=2",
    "env -S '-u OT_STAGE'", "env --split-string='-i' true", "env -u OT_STAG* true", "env -u OT_STAGE$X true", "env -S '-i' true",
    "export $N=1", "printf -v $N 1", 'eval "$(echo export OT_STAGE=1)"', "eval $X", "$X", "$X;", ". /tmp/x", "source /tmp/x", "OT_STAGE+=1", "OT_STAGE[0]=1",
    "for OT_STAGE in 1; do true; done", "read OT_STAGE", "declare -x OT_STAGE=1", "typeset OT_STAGE=1", "export OT_STAGE=1", "unset OT_STAGE", "OT_STAGE=1",
    "set -a", "trap 'OT_STAGE=1' DEBUG", "alias bash='OT_STAGE=1 bash'", "shopt -s expand_aliases", "exec env -i bash -c true"])
def test_every_residual_shell_state_form_is_held(tmp_path, popen, before, run):
    """the non-canonical forms the reviewers found, each in front of the stage-2 runner: held with an empty environment (the grant is for the canonical command only)"""
    fork, _ = canon(tmp_path, popen)
    r = str(Path(fork).parent / "run_kit_stage1.sh")
    plain = "bash %s %s route 64 16" % (r, fork)
    cmd = ["bash", "-c", before + "; " + run.format(run=plain, r=r, f=fork)]
    assert H.refusal(fork, cmd, env={}).startswith("HELD (LAYER-DEFAULT"), cmd


@pytest.mark.parametrize("form", [
    "OT_STAGE=2 bash -c 'OT_STAGE=1 bash {r} {f} route 64 16'", "OT_STAGE=02 bash {r} {f} route 64 16", "OT_STAGE=2x bash {r} {f} route 64 16",
    "OT_STAGEX=2 bash {r} {f} route 64 16", "OT_STAGE=2 env -u OT_STAGE bash {r} {f} route 64 16", "OT_STAGE=2 env -i bash {r} {f} route 64 16",
    "OT_STAGE=2 bash -c 'export OT_STAGE=1; bash {r} {f} route 64 16'", "OT_STAGE=2 xargs bash {r} {f} route 64 16",
    # forms that ARE stage 2 for the shell, but are not the canonical launcher command: held as well
    "OT_STAGE=2 bash -c 'bash {r} {f} route 64 16'", "OT_STAGE=1 bash -c 'OT_STAGE=2 bash {r} {f} route 64 16'", "env -i OT_STAGE=2 bash {r} {f} route 64 16",
    "OT_STAGE=2 bash {r} {f} route 64 16", "OT_STAGE=2 bash {r} {f} route 64 16; rc=$?", "OT_STAGE=2 bash {r} {f} finish 64 16; rc=$?; exit $rc",
    "OT_STAGE=2 bash {r} {f} 64 16; rc=$?; exit $rc", "OT_STAGE=2 bash {r} {f} route 64; rc=$?; exit $rc", "OT_STAGE=2 bash {r} {f} route 64 16 extra; rc=$?; exit $rc",
    "OT_STAGE=2 bash {r} {f}x route 64 16; rc=$?; exit $rc", "OT_STAGE=2 bash /elsewhere/run_kit_stage1.sh {f} route 64 16; rc=$?; exit $rc",
    "OT_STAGE=2 bash {r} {f} route 64 16; rc=$?; exit $rc; bash run_kit.sh {f} route", "OT_STAGE=2 bash {r} {f} route 64 16; rc=$?; exit 0",
    "OT_STAGE=2 bash {r} {f} route 64 16; rc=$?; exit $rc # x", "OT_STAGE=2 sh {r} {f} route 64 16; rc=$?; exit $rc", "OT_STAGE=2 bash '{r}' {f} route 64 16; rc=$?; exit $rc",
    "OT_STAGE=2  OT_STAGE=2 bash {r} {f} route 64 16; rc=$?; exit $rc", "OT_STAGE=2 bash {r} $F route 64 16; rc=$?; exit $rc"])
def test_the_scoped_receipt_needs_the_canonical_command(tmp_path, popen, form):
    fork, _ = canon(tmp_path, popen)
    runner = str(Path(fork).parent / "run_kit_stage1.sh")
    assert H.refusal(fork, ["bash", "-c", form.format(r=runner, f=fork)], env={}).startswith("HELD (LAYER-DEFAULT"), form


def test_the_canonical_command_for_another_fork_or_a_copy_is_held(tmp_path, popen):
    import shutil
    fork, job = canon(tmp_path, popen)
    copy = str(tmp_path / "copy_of_fork")
    shutil.copytree(fork, copy, symlinks=True)
    other = ["bash", "-c", job[2].replace(fork, copy).replace(str(Path(fork).parent), str(tmp_path))]
    assert H.canonical_stage2_kit(other) == copy
    assert H.refusal(copy, other, env={}).startswith("HELD (LAYER-DEFAULT")               # the receipt of the copy names the fork, not the copy
    assert H.refusal(copy, job, env={}).startswith("HELD (LAYER-DEFAULT")                 # the canonical command of the fork, judged against the copy


FUZZ_TOKENS = [";", "&&", "||", "|", "&", "(", ")", "{", "}", "!", "env", "time", "nohup", "exec", "eval", "source", ".", "x", "$X", "$(true)", "`true`", "-x", "--", ">", "2>&1",
               "<", "<<<", "OT_STAGE=1", "OT_STAGE=2", "OT_STAGE=", "unset", "export", "xargs", "bash", "sh", "-c", "'", '"', "\\", "\n", "*", "$((1))", "${X}", "~"]
FUZZ_OPS = [";", "&&", "||", "|", "&", "\n", "; ", " | tee x ; "]
FUZZ_CMDS = ["true", "echo x", "export OT_STAGE=2", "(export OT_STAGE=2)", "env -u OT_STAGE true", "cd /", "x=1", "unset OT_STAGE", "eval true", "source /dev/null"]


def is_the_canonical_argv(cmd):
    """independent of the code under test: exactly [bash, -c, <payload>] whose payload is the launcher's, up to runs of blanks"""
    return (isinstance(cmd, list) and len(cmd) == 3 and cmd[0] == "bash" and cmd[1] == "-c" and isinstance(cmd[2], str)
            and re.sub(r"[ \t]+", " ", cmd[2].strip(" \t")) == CANON_PAYLOAD[0])


CANON_PAYLOAD = [""]


def never_admitted(fork, cmd):
    """a command that is not the canonical one must be held (or not route-class at all: a comment, an echo)"""
    if is_the_canonical_argv(cmd):
        return True
    return (not H.is_route(cmd)) or H.refusal(fork, cmd, env={}).startswith("HELD (LAYER-DEFAULT")


def test_fuzz_any_extra_token_or_operator_around_the_canonical_command_is_held(tmp_path, popen):
    fork, job = canon(tmp_path, popen)
    canonical = job[2]
    CANON_PAYLOAD[0] = canonical
    words = canonical.split(" ")
    n = 0
    for i in range(len(words) + 1):                                   # one extra token at every word boundary
        for tok in FUZZ_TOKENS:
            payload = " ".join(words[:i] + [tok] + words[i:])
            assert never_admitted(fork, ["bash", "-c", payload]), payload
            n += 1
    for op in FUZZ_OPS:                                               # any command on either side of any operator
        for c in FUZZ_CMDS:
            for payload in (c + op + canonical, canonical + op + c, c + op + canonical + op + c, "(" + canonical + ")", "{ " + canonical + "; }", "$(" + canonical + ")"):
                assert never_admitted(fork, ["bash", "-c", payload]), payload
                n += 1
    for wrapper in ("env", "nohup", "time", "exec", "sudo", "timeout 1h", "nice -n 5", "setsid", "env -i", "env -u OT_STAGE", "stdbuf -o0"):       # any wrapper in front
        assert never_admitted(fork, ["bash", "-c", wrapper + " " + canonical]), wrapper
        assert never_admitted(fork, wrapper.split() + ["bash", "-c", canonical]), wrapper
        n += 2
    for argv in (["bash", "-c", canonical, "extra"], ["bash", "-c", canonical, "$0"], ["sh", "-c", canonical], ["bash", "-lc", canonical], ["bash", "-ec", canonical],
                 ["bash", "-c", "-x", canonical], ["bash", "--norc", "-c", canonical], ["dash", "-c", canonical], ["bash", "-c"] + [canonical] * 2, [canonical], ["bash", canonical],
                 ["python3", "-c", canonical], ["bash", "-c", canonical + "\n"], ["bash", "-c", "\n" + canonical], ["bash", "-c", canonical.replace("; ", "\n")],
                 ["bash", "-c", canonical.replace("; rc=$?; exit $rc", "")], ["bash", "-c", canonical.replace("OT_STAGE=2 ", "")]):
        assert never_admitted(fork, argv), argv
        n += 1
    assert n > 800


def test_fuzz_the_canonical_command_with_only_blank_changes_stays_admitted(tmp_path, popen):
    fork, job = canon(tmp_path, popen)
    for sep in (" ", "  ", "\t", " \t ", "   "):
        for pad in ("", " ", "\t", "  "):
            payload = pad + job[2].replace(" ", sep) + pad
            assert H.canonical_stage2_kit(["bash", "-c", payload]) == fork, repr(payload)
            assert H.refusal(fork, ["bash", "-c", payload], env={}) == "", repr(payload)


def test_the_non_regular_database_is_no_route(tmp_path, monkeypatch):
    """a directory (or any non-regular file) named 6_final.odb is no database even when its size and date pass"""
    k, base = source(tmp_path)
    assert LSS.routed_database(k) is True
    real = os.lstat

    def lstat(path, *a, **kw):
        st = real(path, *a, **kw)
        if str(path).endswith("6_final.odb"):
            t = int(st.st_mtime)
            return os.stat_result((stat.S_IFDIR | 0o755, st.st_ino, st.st_dev, 1, 0, 0, 1 << 20, t, t, t))
        return st
    monkeypatch.setattr(LSS.os, "lstat", lstat)
    assert LSS.routed_database(k) is False


@pytest.mark.parametrize("rec", [{"tier": "SIGNED"}, {"tier": "routed"}, {"tier": None}, {}, [], "ROUTED", None])
def test_only_a_routed_tier_stage1_record_counts(tmp_path, rec):
    k, _ = source(tmp_path)
    assert LSS.routed_database(k) is True
    (k / "stage1_a" / "signoff.json").write_text(json.dumps(rec))
    assert LSS.routed_database(k) is False and LSS.grant(k, "unit_a", 2) == {}
    (k / "stage1_a" / "signoff.json").write_text("{not json")
    assert LSS.routed_database(k) is False


def test_the_same_directory_reached_through_a_symlink_is_the_same_path(tmp_path, popen):
    fork, _ = forked(tmp_path, popen)
    link = tmp_path / "link_to_fork"
    link.symlink_to(fork)
    assert H.refusal(str(link), job_of(fork), env={}) == ""                              # the receipt names the real path; the hold was given the symlink
    other = tmp_path / "another_dir"
    other.mkdir()
    (other / "config.mk").write_text(M8)
    (other / "stack_ceiling.json").write_text((Path(fork) / "stack_ceiling.json").read_text())
    assert H.refusal(str(other), job_of(str(other)), env={}).startswith("HELD (LAYER-DEFAULT")


@pytest.mark.parametrize("form", [
    "OT_STAGE=2 bash -c 'OT_STAGE=1 bash {r} {f} route 64 16'", "OT_STAGE=02 bash {r} {f} route 64 16", "OT_STAGE=2x bash {r} {f} route 64 16",
    "OT_STAGEX=2 bash {r} {f} route 64 16", "OT_STAGE=2 env -u OT_STAGE bash {r} {f} route 64 16", "OT_STAGE=2 env --unset=OT_STAGE bash {r} {f} route 64 16",
    "OT_STAGE=2 env -i bash {r} {f} route 64 16", "OT_STAGE=2 bash -c 'export OT_STAGE=1; bash {r} {f} route 64 16'",
    "OT_STAGE=2 bash -c 'unset OT_STAGE; bash {r} {f} route 64 16'", "OT_STAGE=2 xargs bash {r} {f} route 64 16"])
def test_the_scoped_receipt_needs_the_effective_stage_2(tmp_path, popen, form):
    fork, _ = forked(tmp_path, popen)
    runner = str(Path(fork).parent / "run_kit_stage1.sh")
    assert H.refusal(fork, ["bash", "-c", form.format(r=runner, f=fork)], env={}).startswith("HELD (LAYER-DEFAULT"), form


def test_a_relative_canonical_command_is_held_even_when_it_resolves_to_the_fork(tmp_path, popen, monkeypatch):
    fork, _ = canon(tmp_path, popen)
    monkeypatch.chdir(Path(fork).parent)
    rel = ["bash", "-c", "OT_STAGE=2 bash ./run_kit_stage1.sh ./%s route 64 16; rc=$?; exit $rc" % Path(fork).name]
    assert H.canonical_stage2_kit(rel) is None
    assert H.refusal(fork, rel, env={}).startswith("HELD (LAYER-DEFAULT")


def test_the_receipt_of_one_fork_is_not_a_licence_for_the_canonical_command_of_another_kit(tmp_path, popen):
    """--dir names the fork (scoped receipt, M8) while the canonical command names a different, M9 kit: the fork's own route is not what is queued"""
    fork, _ = canon(tmp_path, popen)
    other = tmp_path / "gen" / "other_m9"
    other.mkdir()
    (other / "config.mk").write_text(M9)
    cmd = ["bash", "-c", "OT_STAGE=2 bash %s/run_kit_stage1.sh %s route 64 16; rc=$?; exit $rc" % (other.parent, other)]
    assert H.canonical_stage2_kit(cmd) == str(other)
    assert H.refusal(str(other), cmd, env={}) == ""                                                       # the M9 kit itself needs nothing
    assert H.low_stack_reason(fork, "local", env={}, stage2=str(other)) == ""                             # ... and does not unlock the fork
    assert H.low_stack_reason(fork, "local", env={}, stage2=fork) != ""


def test_the_state_machine_is_a_tripwire_it_can_only_add_a_hold(tmp_path, popen, monkeypatch):
    fork, job = canon(tmp_path, popen)
    assert H.refusal(fork, job, env={}) == ""
    real = H.route_runs_ex
    monkeypatch.setattr(H, "route_runs_ex", lambda cmd: [(k, r, False) for k, r, _ in real(cmd)])        # the state machine reads the command as NOT stage 2
    assert H.refusal(fork, job, env={}).startswith("HELD (LAYER-DEFAULT")



@pytest.mark.parametrize("kit", ["/p/$X", "/p/$(x)", "/p/`x`", "/p/*", "/p/~", "/p/{a,b}", "/p/a;b", "/p/a'b", '/p/a"b', "/p/a\\b", "/p/a|b", "/p/a&b", "/p/a>b", "/p/a<b", "/p/a(b", "/p/a#b"])
def test_a_path_word_with_a_shell_character_is_not_canonical(kit):
    cmd = ["bash", "-c", "OT_STAGE=2 bash /p/run_kit_stage1.sh %s route 64 16; rc=$?; exit $rc" % kit]
    assert H.canonical_stage2_kit(cmd) is None
    assert H.canonical_stage2_kit(["bash", "-c", cmd[2].replace(kit, "/p/unit_a")]) == "/p/unit_a"
