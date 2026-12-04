"""NETPIPE kit hook (stdlib, no OpenROAD: fake netpipe_run.sh / openroad / make)."""
import ast
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import netpipe_kit as N  # noqa: E402

GEN_PHYS = HERE.parent / "die_plan" / "gen_phys.py"

FAKE_TOOL = r"""#!/bin/bash
# KITDIR MODE OUTDIR
K=$1; MODE=$2; O=$3
if [ -f $K/tool_selfcheck ]; then     # the tool's own check failed: report written, DB renamed, rc 1
  mkdir -p $O; echo bad > $O/netpipe.BADCLOCK.odb
  echo '{"clock_check":{"bad_flops":2}}' > $O/netpipe_report.json; echo '{"bad":1}' > $O/netpipe_lag.json
  echo '{"bad":1}' > $O/netpipe_state.json; echo x >> $K/tool_calls; exit 1
fi
echo "$MODE NP_DB=$(basename $NP_DB) NP_REPORT=${NP_REPORT:+$(basename $NP_REPORT)} NP_REQUEST=${NP_REQUEST:+set}" >> $K/tool_calls
[ -f $K/tool_fail ] && exit 1
[ -f $K/tool_noop ] && exit 0
mkdir -p $O
{ cat $NP_DB; echo "$MODE $(wc -l < $K/tool_calls)"; } > $O/netpipe.odb
echo '{"schema":"netpipe.lag.v1","stages":1}' > $O/netpipe_lag.json
echo "{\"equivalence\":\"PENDING\",\"lane\":\"NETPIPE\",\"changes\":[{\"kind\":\"stage\",\"where\":\"$MODE\",\"cycles\":1}]}" > $O/EQUIVALENCE_PENDING.json
echo '{}' > $O/netpipe_report.json
echo '{}' > $O/netpipe_residue.json
"""

FAKE_OPENROAD = r"""#!/bin/bash
# measure: wns / tns from KIT/wns_<db stem>, KIT/tns_<db stem>; by default netpipe.odb (the candidate) has the better TNS
K=${ODB%/run/results/*}
S=$(basename $ODB .odb)
W=$(cat $K/wns_$S 2>/dev/null || echo 0)
case $S in
  3_place) T=$(cat $K/tns_$S 2>/dev/null || echo -1000) ;;
  3_place.np_candidate) T=$(cat $K/tns_$S 2>/dev/null || echo -10) ;;
  *) T=$(( ${W%.*} * 10 )) ;;
esac
echo "OT_TT_SETUP_REPAIR measure TT setup wns $W tns $T"
n=$(cat $K/nfail 2>/dev/null || echo 3)
for i in $(seq 1 $n); do printf 'E\tp%s\t%s\n' $i $W; done > $OT_TT_PATH_DUMP
"""


# the runner's shape the patch needs, and its make-like behaviour (existing stage files are not remade)
FAKE_RUNNER = r"""#!/bin/bash
K=$(cd "$1" && pwd); GOAL=${2:-route}; MEM=${3:-16}; CPUS=${4:-8}
B=$K/run/results/asap7/d/base
echo "$GOAL inner=${OT_NETPIPE_INNER:-0} resume=$(sed -n 's/.*"start": "\([a-z]*\)".*/\1/p' $K/resume.json 2>/dev/null)" >> $K/runs
[ -f $B/2_floorplan.odb ] || { echo fp > $B/2_floorplan.odb; echo sdc > $B/2_floorplan.sdc; }
[ $GOAL = floorplan ] || [ -f $B/3_place.odb ] || { cat $B/2_floorplan.odb > $B/3_place.odb; echo placed >> $B/3_place.odb; cp $B/2_floorplan.sdc $B/3_place.sdc; }
rc=0
if [ $GOAL = grt ] || [ $GOAL = route ]; then
  [ $GOAL = route ] && ! grep -q '"start": "route"' $K/resume.json 2>/dev/null && echo "route-without-review-pass" >> $K/odd
  echo $GOAL >> $K/passes
fi
if { [ $GOAL = grt ] || [ $GOAL = route ]; } && ! grep -q '"start": "route"' $K/resume.json 2>/dev/null; then
  n=$(wc -l < $K/passes)
  echo "pass $n" > $B/4_cts.odb; echo "pass $n" > $B/5_1_grt.odb
  cp $K/wns_pass$n $K/wns_5_1_grt 2>/dev/null
  [ -f $K/gates_pass ] || { echo "FAIL_POSTCTS pass $n" > $K/FAIL_POSTCTS; rc=6; }
fi
exit $rc
"""


def exe(path, text):
    path.write_text(text)
    path.chmod(0o755)
    return path


@pytest.fixture
def src(tmp_path):
    d = tmp_path / "src" / "netpipe"
    d.mkdir(parents=True)
    exe(d / "netpipe_run.sh", FAKE_TOOL)
    for f in ("netpipe_kit.py", "netpipe_kit_hook.sh"):
        (d / f).write_text((HERE / f).read_text())
    return str(d)


@pytest.fixture
def kit(tmp_path, src, monkeypatch):
    k = tmp_path / "gen" / "typ"
    base = k / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (k / "tt_setup_repair.tcl").write_text("# fake OT_TT_PATH_DUMP\n")
    bindir = tmp_path / "bin"
    bindir.mkdir()
    exe(bindir / "openroad", FAKE_OPENROAD)
    monkeypatch.setenv("PATH", "%s:%s" % (bindir, os.environ["PATH"]))
    exe(k.parent / "fake_runner.sh", FAKE_RUNNER)
    review = tmp_path / "GEOM-REVIEW.md"
    review.write_text("")
    monkeypatch.setenv("NP_REVIEW_FILE", str(review))
    monkeypatch.setenv("NP_LOCAL", "1")
    for v in ("OT_NETPIPE", "NP_TARGET_PS", "NP_MAXITER", "NP_GUARD_PS", "OT_NETPIPE_PRIOR_FAIL", "OT_NETPIPE_INNER", "OT_ORFS_IMAGE", "NP_ROUTE_GOAL"):
        monkeypatch.delenv(v, raising=False)
    return k


def base(k):
    return k / "run" / "results" / "asap7" / "d" / "base"


def setup(k, src, goal="route", **conf):
    N.install(str(k), dict(N.DEFAULTS, **conf), src)
    N.host_setup(str(k), goal, 16, 8)


def pre(k, goal="route"):
    return N.pre_run(str(k), goal, 16, 8, str(k.parent / "fake_runner.sh"))


def runs(k):
    return (k / "runs").read_text().split("\n")[:-1]


def calls(k):
    return (k / "tool_calls").read_text().split("\n")[:-1] if (k / "tool_calls").exists() else []


def tree(d):
    return {str(p.relative_to(d)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(Path(d).rglob("*")) if p.is_file()}


def run_kit_text():
    for node in ast.parse(GEN_PHYS.read_text()).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "RUN_KIT" and isinstance(node.value, ast.Constant):
            return node.value.value
    raise AssertionError("RUN_KIT literal not found")


# ---------------------------------------------------------------- OT_NETPIPE=0 identity
@pytest.mark.parametrize("env", [{}, {"OT_NETPIPE": "0"}, {"OT_NETPIPE": ""}, {"OT_NETPIPE": "off"}])
def test_off_is_byte_identical(tmp_path, src, env):
    out = tmp_path / "gen"
    (out / "typ").mkdir(parents=True)
    (out / "run_kit.sh").write_text(run_kit_text())
    (out / "typ" / "config.mk").write_text("x\n")
    before = tree(out)
    N.install_generated(out, [out / "typ"], env, src)
    assert tree(out) == before


def test_runner_literal_has_no_netpipe_and_generator_is_guarded():
    assert "netpipe" not in run_kit_text().lower()
    s = GEN_PHYS.read_text()
    assert re.search(r'if os\.environ\.get\("OT_NETPIPE", ""\)\.strip\(\) not in \("", "0"\):[^\n]*\n(\s+[^\n]*\n){0,4}\s+netpipe_kit\.install_generated\(out, kits\)', s)


def test_patch_adds_only_two_host_blocks_and_parses(tmp_path):
    plain = run_kit_text()
    p = N.patch_runner(plain)
    assert N.patch_runner(p) == p
    it = iter(p.splitlines())
    assert all(any(x == y for y in it) for x in plain.splitlines())            # nothing removed or changed
    assert len(p.splitlines()) - len(plain.splitlines()) == 4
    assert "GOAL=grt" in p and "exit 78" in p
    assert p.index("netpipe_kit_hook.sh\" pre-run") < p.index("AUTO-RESUME block") < p.index("netpipe_kit_hook.sh\" end")
    assert p.rstrip().endswith("exit $rc")
    (tmp_path / "r.sh").write_text(p)
    subprocess.run(["bash", "-n", str(tmp_path / "r.sh")], check=True)
    with pytest.raises(ValueError):
        N.patch_runner("#!/bin/bash\necho\n")


def test_generated_opt_in(tmp_path, src):
    out = tmp_path / "gen"
    (out / "typ").mkdir(parents=True)
    (out / "run_kit.sh").write_text(run_kit_text())
    N.install_generated(out, [out / "typ"], {"OT_NETPIPE": "pre"}, src)
    assert N.MARK in (out / "run_kit.sh").read_text()
    assert json.loads((out / "typ" / "netpipe.conf").read_text())["mode"] == "pre"
    assert (out / "typ" / "np_tools" / "netpipe" / "netpipe_run.sh").is_file()
    with pytest.raises(ValueError):
        N.install_generated(out, [out / "typ"], {"OT_NETPIPE": "yes"}, src)
    with pytest.raises(ValueError):
        N.install(str(out / "typ"), dict(N.DEFAULTS), str(tmp_path))          # no inserter: the opt-in fails loudly


# ---------------------------------------------------------------- pre-run
def test_post_below_target_places_swaps_and_asks_restart(kit, src):
    setup(kit, src)
    (kit / "wns_3_place").write_text("-150.0")
    assert pre(kit) == 100
    b = base(kit)
    assert runs(kit) == ["place inner=1 resume="]
    assert (b / "3_place.pre_netpipe.odb").read_text() == "fp\nplaced\n"
    assert (b / "3_place.odb").read_text() == "fp\nplaced\npost 1\n"
    assert N.applied(str(b / "3_place.sdc"), "post")
    assert json.loads((kit / "resume.json").read_text())["start"] == "cts"
    for d in (b, kit, kit / "netpipe"):
        assert json.loads((d / "EQUIVALENCE_PENDING.json").read_text())["equivalence"] == "PENDING"
        assert (d / "netpipe_lag.json").is_file() and (d / "netpipe_report.json").is_file()
    assert calls(kit) == ["post NP_DB=3_place.pre_netpipe.odb NP_REPORT= NP_REQUEST="]
    assert "-150.0" in (kit / "netpipe_iters.tsv").read_text()
    assert pre(kit) == 0 and len(calls(kit)) == 1 and len(runs(kit)) == 1


def test_post_not_entered_at_target_unless_prior_failure(kit, src):
    setup(kit, src)
    (kit / "wns_3_place").write_text("-10")
    assert pre(kit) == 0
    assert calls(kit) == [] and (base(kit) / "3_place.odb").read_text() == "fp\nplaced\n"
    assert not (kit / "EQUIVALENCE_PENDING.json").exists() and not (kit / "resume.json").exists()
    setup(kit, src, prior_fail=True)
    assert pre(kit) == 100 and len(calls(kit)) == 1


@pytest.mark.parametrize("flag", ["tool_fail", "tool_noop"])
def test_tool_failure_or_noop_keeps_db_and_flow(kit, src, flag):
    setup(kit, src, prior_fail=True)
    (kit / flag).write_text("")
    assert pre(kit) == 0
    assert (base(kit) / "3_place.odb").read_text() == "fp\nplaced\n"
    assert not (kit / "EQUIVALENCE_PENDING.json").exists()


def test_failed_place_run_returns_its_rc(kit, src):
    setup(kit, src)
    exe(kit.parent / "fake_runner.sh", "#!/bin/bash\nexit 9\n")
    assert pre(kit) == 9 and calls(kit) == []


def test_pre_mode_off_and_goals(kit, src, monkeypatch):
    setup(kit, src, mode="pre", prior_fail=True)
    assert pre(kit, "synth") == 0 and calls(kit) == []
    monkeypatch.setenv("OT_NETPIPE", "0")
    assert pre(kit) == 0 and calls(kit) == []
    monkeypatch.delenv("OT_NETPIPE")
    assert pre(kit, "finish") == 100
    assert [c.split()[0] for c in calls(kit)] == ["pre", "post"]
    assert runs(kit) == ["floorplan inner=1 resume=", "place inner=1 resume=place"]
    lag = json.loads((kit / "EQUIVALENCE_PENDING.json").read_text())
    assert [c["where"] for c in lag["changes"]] == ["pre", "post"]
    assert (kit / "netpipe_lag_pre.json").is_file()


def test_regenerated_place_db_is_a_new_original(kit, src):
    setup(kit, src, prior_fail=True)
    pre(kit)
    (base(kit) / "3_place.odb").write_text("replaced by make\n")
    (base(kit) / "3_place.sdc").write_text("sdc\n")
    pre(kit)
    assert (base(kit) / "3_place.pre_netpipe.odb").read_text() == "replaced by make\n"
    assert list(base(kit).glob("3_place.pre_netpipe.odb.old.*"))


# ---------------------------------------------------------------- whole patched runner: insertion, restarts, iteration
def drive(kit, src, wns_by_pass, nfail=None, maxiter=3, goal="route"):
    setup(kit, src, prior_fail=True, maxiter=maxiter)
    runner = kit.parent / "run_kit.sh"
    exe(runner, N.patch_runner(FAKE_RUNNER))
    for i, w in enumerate(wns_by_pass):
        (kit / ("wns_pass%d" % (i + 1))).write_text(str(w))
    if nfail is not None:
        (kit / "nfail").write_text(str(nfail))
    return subprocess.run(["bash", str(runner), str(kit), goal, "16", "8"], capture_output=True, text=True, timeout=120)


def grt_rows(kit):
    return [r for r in (ln.split("\t") for ln in (kit / "netpipe_iters.tsv").read_text().splitlines()[1:]) if r[2] == "grt"]


def test_iteration_is_bounded_and_keeps_every_pass(kit, src):
    r = drive(kit, src, [-300, -280, -260, -240, -220], maxiter=2)
    assert r.returncode == 6, r.stdout + r.stderr                    # the kit's own verdict is the last pass's
    assert [x for x in runs(kit) if "inner=0" in x] == ["grt inner=0 resume=cts"] * 3     # pass 0 + NP_MAXITER restarts
    assert [c.split()[0] for c in calls(kit)] == ["post", "iter", "iter"]
    assert all("NP_DB=3_place.pre_netpipe.odb NP_REPORT=5_1_grt.odb" in c for c in calls(kit)[1:])
    for i in (0, 1):
        assert (kit / "netpipe" / ("iter%d" % i) / "FAIL_POSTCTS").read_text() == "FAIL_POSTCTS pass %d\n" % (i + 1)
        assert (kit / "netpipe" / ("iter%d" % i) / "5_1_grt.odb").read_text() == "pass %d\n" % (i + 1)
    assert (kit / "FAIL_POSTCTS").read_text() == "FAIL_POSTCTS pass 3\n"
    j = json.loads((kit / "resume.json").read_text())
    assert j["start"] == "cts" and j["netpipe_pass"] == 2
    assert [row[3] for row in grt_rows(kit) if row[6] == "iter"] == ["-300.0", "-280.0"]
    assert grt_rows(kit)[-1][6].startswith("stop:NP_MAXITER") and grt_rows(kit)[-1][5] == "3"


def test_iteration_without_gain_restores_the_previous_db(kit, src):
    drive(kit, src, [-200, -200, -200, -200], nfail=5, maxiter=5)
    assert len(calls(kit)) == 2                                       # post, iter; no second iteration
    assert (base(kit) / "3_place.odb").read_text() == "fp\nplaced\npost 1\n"
    assert [x for x in runs(kit) if "inner=0" in x] == ["grt inner=0 resume=cts"] * 3
    text = (kit / "netpipe_iters.tsv").read_text()
    assert "iter:NO-GAIN (previous pass wns=-200.0 tns=-2000.0 nfail=5; this pass wns=-200.0" in text
    assert (kit / "netpipe_iters.tsv").read_text().splitlines()[-1].split("\t")[6].startswith("stop:NO-SHRINK")
    assert json.loads((kit / "netpipe_lag.json").read_text())["stages"] == 1


@pytest.mark.parametrize("cand_wns,cand_tns", [(-150, -1000), (-60, -1200)])
def test_post_without_gain_keeps_the_original_db(kit, src, cand_wns, cand_tns):
    setup(kit, src)                                                   # a better WNS alone is not a gain
    (kit / "wns_3_place").write_text("-150")
    (kit / "wns_3_place.np_candidate").write_text(str(cand_wns))
    (kit / "tns_3_place.np_candidate").write_text(str(cand_tns))
    assert pre(kit) == 0
    assert (base(kit) / "3_place.odb").read_text() == "fp\nplaced\n" and not N.placed_changed(str(kit))
    assert not (kit / "netpipe_lag.json").exists() and not (kit / "resume.json").exists()
    assert not list(base(kit).glob("*np_candidate*")) and (kit / "netpipe_residue.json").exists()
    row = [ln for ln in (kit / "netpipe_iters.tsv").read_text().splitlines() if "NO-GAIN" in ln][0]
    assert "before wns=-150.0 tns=-1000.0" in row and "netpipe wns=%.1f tns=%.1f" % (cand_wns, cand_tns) in row
    assert pre(kit) == 0 and len(calls(kit)) == 1                     # not tried again on the same DB
    assert N.route_held(str(kit)) is False


def test_fewer_failing_endpoints_is_a_gain():
    assert N.gain({"tns": -5, "nfail": 2}, {"tns": -5, "nfail": 3})
    assert not N.gain({"wns": -1, "tns": None, "nfail": None}, {"wns": -9, "tns": -5, "nfail": 3})


def test_iteration_stops_at_target(kit, src):
    drive(kit, src, [-100, -42])
    assert len(calls(kit)) == 2 and grt_rows(kit)[-1][6] == "stop:setup at target"


def test_records_go_into_the_signoff_record_dir(kit, src):
    setup(kit, src, prior_fail=True)
    pre(kit)
    so = kit / "signoff"
    so.mkdir()
    (so / "signoff.json").write_text(json.dumps({"checks": {"setup_tt": {"wns_ps": -5.0, "violators": 2}}}))
    assert N.end(str(kit), "route", 0, str(so)) == 0
    assert (so / "EQUIVALENCE_PENDING.json").is_file() and (so / "netpipe_lag.json").is_file()


def test_routed_setup_failure_iterates_from_signoff_numbers(kit, src):
    setup(kit, src, prior_fail=True)
    pre(kit)
    (base(kit) / "6_final.odb").write_text("routed\n")
    so = kit / "signoff"
    so.mkdir()
    (so / "signoff.json").write_text(json.dumps({"checks": {"setup_tt": {"wns_ps": -90.0, "tns_ps": -300, "violators": 7}}}))
    assert N.end(str(kit), "route", 0, str(so)) == 100
    assert calls(kit)[-1].endswith("NP_REPORT=6_final.odb NP_REQUEST=")
    assert (kit / "netpipe" / "iter0" / "signoff" / "signoff.json").is_file() and not so.exists()


@pytest.mark.parametrize("goal,rc", [("place", 0), ("synth", 0), ("route", 137)])
def test_no_iteration_for_diagnostic_goals_or_killed_runs(kit, src, goal, rc):
    setup(kit, src, prior_fail=True)
    pre(kit)
    (base(kit) / "5_1_grt.odb").write_text("x")
    (kit / "wns_5_1_grt").write_text("-500")
    assert N.end(str(kit), goal, rc, "") == 0 and len(calls(kit)) == 1


def test_enable_existing_kit_through_the_shell_hook(kit, src, tmp_path):
    runner = kit.parent / "run_kit.sh"
    runner.write_text(run_kit_text())
    req = tmp_path / "req.json"
    req.write_text("{}")
    r = subprocess.run(["bash", os.path.join(src, "netpipe_kit_hook.sh"), "enable", str(kit), str(runner), "--prior-fail",
                        "--request", str(req)], check=True, capture_output=True, text=True)
    assert r.stdout.strip() == str(kit / "run_kit_netpipe.sh")
    assert N.MARK in (kit / "run_kit_netpipe.sh").read_text() and runner.read_text() == run_kit_text()
    c = json.loads((kit / "netpipe.conf").read_text())
    assert c["prior_fail"] and c["request"] == "netpipe/cut_request.json" and (kit / ".keep_stage_odbs").exists()


# ---------------------------------------------------------------- rendered review before detailed route
def verdict_line(kit, sha, word, extra=""):
    with open(os.environ["NP_REVIEW_FILE"], "a") as f:
        f.write("- 2026-12-03 23:59 PST GEOM VERDICT [REVIEWER viewed render (3 images: a, b)] qc/typ attempt_1: %s %skit=h:%s netpipe_odb=%s\n"
                % (word, extra, kit, sha))


def passes(kit):
    return (kit / "passes").read_text().split()


def test_changed_db_never_routes_without_a_verdict_for_that_db(kit, src):
    (kit / "gates_pass").write_text("")
    r = drive(kit, src, [-10])                                      # hand-run goal=route, setup fine after GRT
    assert r.returncode == 78, r.stdout + r.stderr
    assert passes(kit) == ["grt"]                                    # CTS / GRT ran by themselves, no detailed route
    sha = N.odb_sha(str(kit))
    marker = (kit / "WAIT-VISUAL-NETPIPE").read_text()
    assert "netpipe_odb=%s\n" % sha in marker and "GEOM VERDICT" in marker
    assert json.loads((kit / "resume.json").read_text())["start"] == "route"

    def again():
        return subprocess.run(["bash", str(kit.parent / "run_kit.sh"), str(kit), "route", "16", "8"], capture_output=True, text=True,
                              timeout=120)
    verdict_line(kit, "0" * 64, "GOOD")                             # a verdict for an earlier placed DB does not carry over
    assert again().returncode == 78 and "route" not in passes(kit)
    verdict_line(kit, sha, "BAD")
    assert again().returncode == 78 and "route" not in passes(kit)
    assert "verdict BAD" in (kit / "WAIT-VISUAL-NETPIPE").read_text()
    verdict_line(kit, sha, "ISSUES-ACCEPT", "(advisory: x) ")
    r = again()
    assert r.returncode == 0, r.stdout + r.stderr
    assert passes(kit)[-1] == "route" and not (kit / "WAIT-VISUAL-NETPIPE").exists()


def test_iterations_do_not_stop_and_a_new_db_needs_a_new_verdict(kit, src):
    setup(kit, src, prior_fail=True)
    pre(kit)
    first = N.odb_sha(str(kit))
    verdict_line(kit, first, "GOOD")
    assert N.route_held(str(kit)) is False
    (kit / "gates_pass").write_text("")
    r = drive(kit, src, [-100, -20])
    assert r.returncode == 78, r.stdout + r.stderr
    assert N.odb_sha(str(kit)) != first and passes(kit) == ["route", "grt"]       # routed under its verdict; the iterated DB waits


def test_unchanged_db_routes_as_before(kit, src):
    setup(kit, src)
    exe(kit.parent / "run_kit.sh", N.patch_runner(FAKE_RUNNER))
    (kit / "gates_pass").write_text("")
    (kit / "wns_3_place").write_text("-10")
    r = subprocess.run(["bash", str(kit.parent / "run_kit.sh"), str(kit), "route", "16", "8"], capture_output=True, text=True, timeout=120)
    assert "WAIT-VISUAL" not in r.stdout and "route inner=0" in (kit / "runs").read_text()


def test_pre_run_command_fails_closed(kit, src, monkeypatch):
    setup(kit, src, prior_fail=True)
    pre(kit)
    monkeypatch.setattr(N, "review_verdict", lambda sha: 1 / 0)
    assert N.main(["pre-run", str(kit), "finish", "16", "8", str(kit.parent / "fake_runner.sh")]) == 101
    assert N.main(["pre-run", str(kit), "cts", "16", "8", str(kit.parent / "fake_runner.sh")]) == 0
    monkeypatch.setenv("OT_NETPIPE", "0")                           # switching netpipe off later does not release the DB
    assert N.main(["pre-run", str(kit), "route", "16", "8", str(kit.parent / "fake_runner.sh")]) == 101


# ---------------------------------------------------------------- the post-place setup stop
STOP_OPENROAD = r"""#!/bin/bash
K=${ODB%/run/results/*}
W=$(cat $K/wns_orig)
if grep -q '^post' $ODB; then W=$(cat $K/wns_new); fi
echo "OT_TT_SETUP_REPAIR measure TT setup wns $W tns $(( W * 10 ))"
printf 'E\tp\t%s\n' $W > $OT_TT_PATH_DUMP
"""


@pytest.mark.parametrize("new,goes_on", [(-420, True), (-500, False), (-600, False), (-200, True)])
def test_post_place_stop_enters_netpipe_first(kit, src, tmp_path, new, goes_on):
    exe(tmp_path / "bin" / "openroad", STOP_OPENROAD)
    setup(kit, src)                                                  # entered on the measurement alone
    (kit / "postplace_setup_stop.on").write_text("-300\n")
    (kit / "wns_orig").write_text("-500")
    (kit / "wns_new").write_text(str(new))
    assert pre(kit) == (100 if goes_on else 0) and len(calls(kit)) == 1
    text = (kit / "netpipe_iters.tsv").read_text()
    assert "%.1f" % new in text
    flag = float((kit / "postplace_setup_stop.on").read_text())
    if goes_on and new < -300:
        assert flag < -1e8 and "residue shrank: on to CTS" in text
    else:
        assert flag == -300                                          # at or above the stop it passes by itself; else it ends there
    assert ("residue not shrunk" in text) == (not goes_on) and ("NO-GAIN" in text) == (not goes_on)


def test_post_place_stop_unchanged_when_netpipe_off(kit, src, monkeypatch):
    setup(kit, src)
    (kit / "postplace_setup_stop.on").write_text("-300\n")
    monkeypatch.setenv("OT_NETPIPE", "0")
    assert pre(kit) == 0 and (kit / "postplace_setup_stop.on").read_text() == "-300\n" and calls(kit) == []


def test_post_place_stop_stays_when_nothing_is_inserted(kit, src):
    setup(kit, src)
    (kit / "postplace_setup_stop.on").write_text("-300\n")
    (kit / "wns_3_place").write_text("-500")
    (kit / "tool_noop").write_text("")
    assert pre(kit) == 0
    assert (kit / "postplace_setup_stop.on").read_text() == "-300\n"
    assert "residue not shrunk" in (kit / "netpipe_iters.tsv").read_text()


def test_failed_self_check_keeps_the_original_db(kit, src):
    setup(kit, src, prior_fail=True)
    (kit / "tool_selfcheck").write_text("")
    assert pre(kit) == 0
    assert (base(kit) / "3_place.odb").read_text() == "fp\nplaced\n"
    assert not N.placed_changed(str(kit)) and not (kit / "netpipe_lag.json").exists()
    assert not (kit / "netpipe" / "np" / "netpipe_state.json").exists()


def test_failed_iteration_leaves_the_earlier_records_in_force(kit, src):
    setup(kit, src, prior_fail=True)
    pre(kit)
    db, lag = (base(kit) / "3_place.odb").read_text(), (kit / "netpipe" / "np" / "netpipe_lag.json").read_text()
    (base(kit) / "5_1_grt.odb").write_text("x")
    (kit / "wns_5_1_grt").write_text("-300")
    (kit / "tool_selfcheck").write_text("")
    assert N.end(str(kit), "grt", 6, "") == 0
    assert (base(kit) / "3_place.odb").read_text() == db
    assert (kit / "netpipe" / "np" / "netpipe_lag.json").read_text() == lag
    assert json.loads((kit / "netpipe_lag.json").read_text()) == json.loads(lag)
    assert list((kit / "netpipe" / "np").glob("failed_*/netpipe_report.json"))
