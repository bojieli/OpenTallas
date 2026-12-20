"""STAGE2-RESULT / STAGE2-SO0 12-17 (t12le on epyc8: 64 restarts 12-12 .. 12-17, 61 of them JSONDecodeError on the 0-byte RESULT.json the
12-14 i2_clock step left; every restart re-ran the first sign-off: 68 runs in s2close/so0).  The driver's run() on a fixture kit with
the sign-off and the ECO runner faked (counted), as test_stage2_close.py does for its run() tests."""
import argparse
import hashlib
import json
import shutil
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as HR  # noqa: E402
import stage2_close as S2  # noqa: E402

FF_HDR = "endpoint\tstartpoint\tstart_kind\tend_kind\tff_hold_slack_ps\n"
TT_HDR = "endpoint\ttt_setup_slack_ps\n"
MANIFEST = "S2_SO0_INPUTS.json"            # stage2_close.SO0_MANIFEST (spelled out: the tests must run, and fail, on a driver without it)


def fixture(tmp_path, hold_fail=True):
    kit = tmp_path / "kit"
    base = kit / "run" / "results" / "asap7" / "dp_x" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"routed database bytes")
    (kit / "constraint.sdc").write_text("create_clock -period 0.833 [get_ports clk]\n")
    (kit / "config.mk").write_text("export ADDITIONAL_LIBS = /work/macros/m_tt.lib\n")
    (kit / "macros").mkdir()
    (kit / "macros" / "m_tt.lib").write_text("library (m) {}\n")
    return kit, base, hold_fail


def args(kit, base, out, steps="pads"):
    return argparse.Namespace(kit=str(kit), base=str(base), name="dp_x", out=str(out), first_signoff=None, max_iter=2, threads=1, amax=300.0,
                              target=8.0, steps=steps, sign_image="openroad/orfs:test", no_docker_check=True, no_reroute=True, clock_first=False,
                              hold_guard_ps=0.0, accept_sum_better=False, setup_target_ps=None, kitless=None)


class Fake:
    """S2.sh: the first sign-off writes a trusted record of the routed database + tables (one internal hold violator when HOLD_FAIL);
    the ECO runner leaves its out dir as the t12le one was: RESULT.json at 0 bytes, and refuses (rc 1: 'exists and is not empty')"""

    def __init__(self, base, hold_fail):
        self.base, self.hold_fail, self.signoffs, self.ecos = base, hold_fail, 0, 0

    def __call__(self, cmd, log, **kw):
        cmd = [str(c) for c in cmd]
        if cmd[0] == "signoff-fake":
            self.signoffs += 1
            so = Path(cmd[1])
            (so / "tt").mkdir(parents=True, exist_ok=True)
            (so / "ff").mkdir(parents=True, exist_ok=True)
            (so / "tt" / "ep_tt.tsv").write_text(TT_HDR + "u_a/r_reg/D\t300.0\nu_b/q_reg/D\t250.0\n")
            (so / "ff" / "ep_ff.tsv").write_text(FF_HDR + ("u_b/q_reg/D\tu_a/r_reg/CLK\treg\treg\t-6.0\n" if self.hold_fail else ""))
            sha = hashlib.sha256((self.base / "6_final.odb").read_bytes()).hexdigest()
            (so / "signoff.json").write_text(json.dumps({"inputs": {"odb_sha256": sha}, "internal_hold": {"complete": True},
                                                         "verdict": "NOT SIGNED"}))
            return 0
        if any(c.endswith("hold_eco_internal_run.py") for c in cmd):
            self.ecos += 1
            out = Path(cmd[cmd.index("--out") + 1])
            out.mkdir(parents=True, exist_ok=True)
            (out / "RESULT.json").write_bytes(b"")             # the 12-14 i2_clock state: written at 0 bytes, never completed
            return 1                                            # the runner's refusal: "exists and is not empty (never overwrite a previous ECO)"
        return 0


@pytest.fixture
def fake(tmp_path, monkeypatch):
    kit, base, hold_fail = fixture(tmp_path)
    f = Fake(base, hold_fail)
    monkeypatch.setattr(S2, "sh", f)
    monkeypatch.setattr(S2, "stage_nomcap", lambda k: 0)
    monkeypatch.setattr(S2, "wait_for_memory", lambda *a, **k: 0)
    monkeypatch.setattr(S2, "image_id", lambda image: "sha256:" + hashlib.sha256(str(image).encode()).hexdigest(), raising=False)   # absent on origin/main
    monkeypatch.setattr(HR, "signoff_cmd", lambda rt, base, kit, name, out, image: ["signoff-fake", str(out)])
    return kit, base, f


def test_ta_an_empty_step_result_json_is_a_failed_step_not_a_crash(tmp_path, fake):
    """T-a: the pads step's ECO dir holds a 0-byte RESULT.json.  origin/main: run() dies in json.loads (JSONDecodeError) -> the outer loop
    restarts it.  Fixed: the step is FAILED with its reason, the file is kept as RESULT.json.bad.<epoch>, the driver finishes (exit 3)."""
    kit, base, f = fake
    out = tmp_path / "out"
    rc = S2.run(args(kit, base, out))                       # must return, never raise
    assert rc == 3
    rec = json.loads((out / "S2CLOSE.json").read_text())
    step = [s for s in rec["steps"] if s["step"] == "pads"][0]
    assert "step RESULT.json empty (0 bytes" in step["eco_why"] and step["eco_rc"] == 3
    assert "pads: step failed: step RESULT.json empty" in rec["verdict"]
    eco = out / "i0_pads" / "eco"
    assert not (eco / "RESULT.json").exists() and len(list(eco.glob("RESULT.json.bad.*"))) == 1
    assert f.ecos == 1


def test_ta_unparsable_and_non_object_result_json_are_failed_steps(tmp_path):
    for body, kind in ((b"{\"why\": \"cut", "unparsable"), (b"[1, 2]", "unparsable"), (b"", "empty")):
        d = tmp_path / kind / str(len(body))
        d.mkdir(parents=True)
        (d / "RESULT.json").write_bytes(body)
        rc, res = S2.read_step_result(d, 0)
        assert rc == 3 and res["why"].startswith("step RESULT.json %s" % kind) and not (d / "RESULT.json").exists()
    good = tmp_path / "good"
    good.mkdir()
    (good / "RESULT.json").write_text(json.dumps({"why": "x", "final_routed_db": "/a"}))
    assert S2.read_step_result(good, 1) == (1, {"why": "x", "final_routed_db": "/a"})
    assert S2.read_step_result(tmp_path / "none", 4) == (4, {})


def test_tb_a_matching_so0_is_reused_and_never_signed_again(tmp_path, fake):
    """T-b: a second start of the driver on the same kit finds OUT/so0 with S2_SO0_INPUTS.json whose shas all match: 0 sign-offs.
    origin/main: matching_signoff never looks in OUT/so0, so every start signs again (t12le: 68 runs)."""
    kit, base, f = fake
    out = tmp_path / "out"
    S2.run(args(kit, base, out, steps="register"))
    assert f.signoffs == 1
    S2.run(args(kit, base, out, steps="register"))
    assert f.signoffs == 1                                   # reused: no second sign-off (origin/main: 2, so0 signed on every start)
    man = json.loads((out / "so0" / MANIFEST).read_text())
    assert man["sha256"]["routed_db"] == hashlib.sha256((base / "6_final.odb").read_bytes()).hexdigest()
    assert man["sha256"]["sdc"] and man["sha256"]["lib:macros/m_tt.lib"] and man["sign_image_id"].startswith("sha256:")
    assert man["sha256"]["tool:signoff.py"] and man["sha256"]["tool:route_bind.py"] and man["sha256"]["tool:clock_family.tcl"]   # the whole bundle
    rec = json.loads((out / "S2CLOSE.json").read_text())
    assert rec["first_signoff"].startswith("reused ") and MANIFEST in rec["first_signoff"]


@pytest.mark.parametrize("change", ["sdc", "lib", "db", "image", "image_id", "no_manifest", "bundle"])
def test_tb_a_mismatched_so0_is_signed_again(tmp_path, fake, change, monkeypatch):
    """T-b variant: any input changed by sha (SDC, a kit liberty, the routed database, the sign image) or a so0 without the manifest
    (a driver older than this check, or a cut-short sign-off): the first sign-off IS run again, and the reason is recorded"""
    kit, base, f = fake
    out = tmp_path / "out"
    a = args(kit, base, out, steps="register")
    if change == "bundle":                  # #197 review B1: the sign-off tool is its whole bundle, here a private copy of it
        import signoff as SO
        src = tmp_path / "tools"
        src.mkdir()
        for n, path in SO.signoff_bundle_sources(running=True).items():
            shutil.copy2(path, src / n)
        monkeypatch.setattr(S2, "SIGNOFF_SOURCE", src, raising=False)
    S2.run(a)
    assert f.signoffs == 1 and (out / "so0" / MANIFEST).is_file()     # origin/main writes no manifest: nothing records the inputs
    if change == "sdc":
        (kit / "constraint.sdc").write_text("create_clock -period 0.900 [get_ports clk]\n")
    elif change == "lib":
        (kit / "macros" / "m_tt.lib").write_text("library (m) { /* re-characterised */ }\n")
    elif change == "db":
        (base / "6_final.odb").write_bytes(b"another routed database")
    elif change == "image":
        a.sign_image = "openroad/orfs:other"
    elif change == "image_id":              # #197 review B2: the same tag resolving to another local id (another host): signed again, by design
        monkeypatch.setattr(S2, "image_id", lambda image: "sha256:another-host", raising=False)
    elif change == "bundle":                # a bundle file that is NOT signoff.py (route_bind.py) changes; signoff.py stays byte-identical
        rb = tmp_path / "tools" / "route_bind.py"
        rb.write_text(rb.read_text() + "\n# a later route_bind.py\n")
    else:
        (out / "so0" / MANIFEST).unlink()
    S2.run(a)
    assert f.signoffs == 2
    rec = json.loads((out / "S2CLOSE.json").read_text())
    assert "signed again" in rec["first_signoff_redo"]
    assert (out / "so0" / MANIFEST).is_file()         # the new sign-off records its own inputs


@pytest.mark.parametrize("rc", [1, 137])
def test_failed_resign_cannot_relabel_old_tables(tmp_path, fake, monkeypatch, rc):
    kit, base, f = fake
    out = tmp_path / "out"
    a = args(kit, base, out, steps="register")
    S2.run(a)
    (kit / "constraint.sdc").write_text("# changed\n")

    def stopped(cmd, log, **kwargs):
        Path(log).write_text("Error: failed sign-off\n" if rc == 1 else "")
        return rc

    monkeypatch.setattr(S2, "sh", stopped)
    assert S2.run(a) == 3
    assert not (out / "so0" / MANIFEST).exists()
    assert len(list(out.glob("so0.previous.*/signoff.json"))) == 1
    monkeypatch.setattr(S2, "sh", f)
    S2.run(a)
    assert f.signoffs == 2


@pytest.mark.parametrize("name", ["core_latency.json", "grt_post.tcl", "child", "tt", "ff"])
def test_extra_inputs_and_outputs(tmp_path, fake, name):
    kit, base, f = fake
    out = tmp_path / "out"
    a = args(kit, base, out, steps="register")
    child = kit / "macros" / "signoff.json"
    if name == "child":
        (kit / "core_latency.json").write_text(json.dumps({"rows": [{"inst": "u", "lib": str(child.parent / "m_tt.lib")}]}))
        child.write_text('{"verdict":"SIGNED"}')
    S2.run(a)
    if name == "child":
        child.write_text('{"verdict":"SIGNED","different":true}')
    elif name in ("tt", "ff"):
        (out / "so0" / name / ("ep_%s.tsv" % name)).write_text("other\t2\n")
    else:
        (kit / name).write_text("{}")
    S2.run(a)
    assert f.signoffs == 2


@pytest.mark.parametrize("case", ["spef", "reg", "badbytes", "wrongdb", "noff", "sdc_lint.json", "ft_ports.json"])
def test_timing_inputs_and_missing_evidence(tmp_path, fake, monkeypatch, case):
    kit, base, f = fake
    out = tmp_path / "out"
    so = out / "so0"
    a = args(kit, base, out, steps="register")
    f.hold_fail = False

    def sign(cmd, log, **kwargs):
        rc = f(cmd, log, **kwargs)
        if cmd[0] == "signoff-fake":
            if case == "reg":
                (so / "ff/ep_ff_reg.tsv").write_text(FF_HDR + "u_b/q_reg/D\tu_a/r_reg/CLK\treg\treg\t-6.0\n")
            if case == "wrongdb":
                record = json.loads((so / "signoff.json").read_text())
                record["inputs"]["odb_sha256"] = "other"
                (so / "signoff.json").write_text(json.dumps(record))
            if case == "noff":
                (so / "ff/ep_ff.tsv").unlink()
        return rc

    monkeypatch.setattr(S2, "sh", sign)
    rc = S2.run(a)
    if case in ("wrongdb", "noff"):
        assert rc == 3 and not (so / MANIFEST).exists()
        return
    if case == "spef":
        (base / "6_final.spef").write_text("SPEF")
    elif case == "reg":
        (so / "ff/ep_ff_reg.tsv").unlink()
    elif case == "badbytes":
        (so / "tt/ep_tt.tsv").write_bytes(b"\xff")
    else:
        (kit / case).write_text("{}")
    S2.run(a)
    assert f.signoffs == 2


@pytest.mark.parametrize("corner", ["tt", "ff"])
def test_eco_inherited_pair_target(tmp_path, fake, corner):
    import signoff as SO
    kit, base, runner = fake
    eco = kit / "eco_test" / "i1"
    eco.mkdir(parents=True)
    (eco / "config_eco.mk").write_text(
        (kit / "config.mk").read_text() + "export OT_CORE_LAT = /work/core_latency.txt\n")
    (eco / "constraint.sdc").write_text("clock")
    a = args(eco, base, tmp_path / "out", steps="register")
    S2.run(a)
    path = kit / ("core_latency_ff.txt" if corner == "ff" else "core_latency.txt")
    path.write_text(SO.PAIR_TARGET_HEADER + "\n")
    assert SO.pair_target_file({"kit": str(eco)}, corner) == path
    S2.run(a)
    assert runner.signoffs == 2


def test_retry_keeps_interrupted_eco_and_uses_new_step_dir(tmp_path, fake):
    kit, base, f = fake
    out = tmp_path / "out"
    stale = out / "i0_pads" / "eco"
    stale.mkdir(parents=True)
    (stale / "RESULT.json").write_bytes(b"")
    (stale.parent / "eco.log").write_text("previous interruption")
    (out / "i0_pads_retry1").symlink_to(tmp_path / "absent")
    (out / "i0_pads_retry2.log").write_text("prior log")
    assert S2.run(args(kit, base, out)) == 3
    rec = json.loads((out / "S2CLOSE.json").read_text())
    fresh = out / "i0_pads_retry3"
    assert rec["steps"][0]["step_dir"] == str(fresh)
    assert f.ecos == 1 and len(list((fresh / "eco").glob("RESULT.json.bad.*"))) == 1
    assert (stale / "RESULT.json").read_bytes() == b""
    assert (stale.parent / "eco.log").read_text() == "previous interruption"
    assert (out / "i0_pads_retry2.log").read_text() == "prior log"
    assert not (tmp_path / "absent").exists()


# ---- #197 review (PR-REVIEW-191-197-1217): the reviewer's B1 cases and the surviving mutants M5 / M6 / M8 -----------------------------

@pytest.mark.parametrize("how", ["error_line", "rc137"])
def test_b1_failed_or_killed_resign_is_never_reused_on_the_next_start(tmp_path, fake, monkeypatch, how):
    """reviewer test_a1 / test_a9: sign-off 1 ok; the SDC changes; the re-sign errors (an `Error:` line) or is killed (rc 137, no line);
    the NEXT start must sign again (3 sign-offs in all), never reuse the first run's tables under the new inputs"""
    kit, base, f = fake
    out = tmp_path / "out"
    a = args(kit, base, out, steps="register")
    S2.run(a)
    assert f.signoffs == 1
    (kit / "constraint.sdc").write_text("create_clock -period 0.900 [get_ports clk]\n")

    def broken(cmd, log, **kw):
        if [str(c) for c in cmd][0] == "signoff-fake":
            f.signoffs += 1
            Path(log).write_text("Error: sta failed\n" if how == "error_line" else "")
            return 1 if how == "error_line" else 137
        return f(cmd, log, **kw)

    monkeypatch.setattr(S2, "sh", broken)
    assert S2.run(a) == 3
    assert not (out / "so0" / MANIFEST).exists()
    monkeypatch.setattr(S2, "sh", f)
    S2.run(a)
    assert f.signoffs == (3 if how == "error_line" else 5)      # rc 137: the first start retries 3 times, then the next start signs again
    rec = json.loads((out / "S2CLOSE.json").read_text())
    assert "signed again" in rec["first_signoff_redo"] or "run id" in rec["first_signoff_redo"]


def _partial(f, so_of, what):
    """a sign-off that completes (rc 1: NOT SIGNED) but leaves WHAT broken: 'record' = signoff.json truncated, 'tt' = no TT table"""
    def sign(cmd, log, **kw):
        rc = f(cmd, log, **kw)
        if [str(c) for c in cmd][0] == "signoff-fake":
            so = Path(cmd[1])
            if what == "record":
                (so / "signoff.json").write_text('{"inputs": {"odb_sha')
            else:
                (so / "tt" / "ep_tt.tsv").unlink()
            return 1
        return rc
    return sign


def test_m6_no_manifest_without_a_trusted_record(tmp_path, fake, monkeypatch):
    """surviving mutant M6: a sign-off that wrote its tables but a truncated record gets NO manifest (and so is never reused)"""
    kit, base, f = fake
    out = tmp_path / "out"
    monkeypatch.setattr(S2, "sh", _partial(f, None, "record"))
    rc = S2.run(args(kit, base, out, steps="register"))
    assert rc == 3 and not (out / "so0" / MANIFEST).exists()
    assert f.signoffs == 3                                    # retried as a cut-short record, then given up


def test_m8_no_manifest_without_the_tt_table(tmp_path, fake, monkeypatch):
    """surviving mutant M8: a sign-off with a record and the FF table but no TT table gets NO manifest and the driver stops (exit 3)"""
    kit, base, f = fake
    out = tmp_path / "out"
    monkeypatch.setattr(S2, "sh", _partial(f, None, "tt"))
    rc = S2.run(args(kit, base, out, steps="register"))
    assert rc == 3 and not (out / "so0" / MANIFEST).exists()


def test_m9_a_record_damaged_after_the_manifest_is_not_reused(tmp_path, fake):
    """surviving mutant M9 (trusted-record check): after a complete run, the record is replaced by a non-object; the next start signs again"""
    kit, base, f = fake
    out = tmp_path / "out"
    a = args(kit, base, out, steps="register")
    S2.run(a)
    (out / "so0" / "signoff.json").write_text("[]")
    S2.run(a)
    assert f.signoffs == 2


def test_archive_keeps_small_evidence_and_the_newest_attempts_only(tmp_path):
    """disk: every re-sign archives the previous so0; the 1 GB generated view libs are not kept, and only 3 archives stay"""
    so = tmp_path / "so0"
    for k in range(5):
        so.mkdir()
        (so / "signoff.json").write_text("{}")
        (so / "big.lib").write_bytes(b"x" * (S2.SO0_ARCHIVE_MAX_BYTES + 1))
        dst = S2.archive_so0(so)
        assert dst is not None and (dst / "signoff.json").is_file() and not (dst / "big.lib").exists()
    assert not so.exists() and len(list(tmp_path.glob("so0.previous.*"))) == S2.SO0_KEEP_PREVIOUS
    link = tmp_path / "so0"
    link.symlink_to(tmp_path / "elsewhere")
    with pytest.raises(ValueError):
        S2.archive_so0(link)
    assert "symlink" in S2.so0_reuse(link, {})


def test_bad_result_json_names_never_collide(tmp_path):
    for k in range(3):
        (tmp_path / "RESULT.json").write_bytes(b"")
        S2.read_step_result(tmp_path, 0)
    assert len(list(tmp_path.glob("RESULT.json.bad.*"))) == 3


def test_so0_retention_ignores_lookalikes_links_and_files(tmp_path):
    manual = tmp_path / "so0.previous.0-manual"
    manual.mkdir()
    evidence = manual / "record"
    evidence.write_text("retain")
    link = tmp_path / "so0.previous.99999999999999999999.42"
    link.symlink_to(manual)
    regular = tmp_path / "so0.previous.99999999999999999999.43"
    regular.write_text("keep")
    archived = []
    for _ in range(S2.SO0_KEEP_PREVIOUS + 1):
        so = tmp_path / "so0"
        so.mkdir()
        archived.append(S2.archive_so0(so))
    assert not archived[0].exists()
    assert all(d.is_dir() for d in archived[1:])
    assert evidence.read_text() == "retain" and link.is_symlink()
    assert regular.read_text() == "keep"
