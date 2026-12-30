"""P-LAUNCH-SETUP-FAIL: deep preflight (interpreter, syntax, imports) and the dry --check mode."""
import json
import subprocess
import sys
from importlib.machinery import SourceFileLoader
from pathlib import Path

M = SourceFileLoader("ot_run_deep_pf", str(Path(__file__).with_name("ot-run"))).load_module()


def run_local(tmp, cmd, d=None):
    """the remote snippet, run here instead of over ssh"""
    r = subprocess.run([sys.executable, "-I", "-c", M.DEEP_PREFLIGHT_PY], input=json.dumps({"d": d, "cmd": cmd}), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return M.deep_rows(r.stdout)


def test_clean_script_passes(tmp_path):
    (tmp_path / "a.py").write_text("import os, json\nprint(1)\n")
    assert run_local(tmp_path, ["python3", "-I", "a.py"], str(tmp_path)) == []


def test_syntax_error_and_missing_script_refuse(tmp_path):
    (tmp_path / "bad.py").write_text("def f(:\n")
    r = run_local(tmp_path, ["python3", "bad.py"], str(tmp_path))
    assert r and r[0][0] == "refuse" and "syntax error" in r[0][1]
    r = run_local(tmp_path, ["python3", "nope.py"], str(tmp_path))
    assert r and r[0][0] == "refuse" and "missing" in r[0][1]


def test_missing_interpreter_refuses(tmp_path):
    r = run_local(tmp_path, ["no-such-interp-xyz", "a.sh"], str(tmp_path))
    assert r[0][0] == "refuse" and "127" in r[0][1]


def test_unresolved_import_warns_sibling_import_does_not(tmp_path):
    (tmp_path / "sib.py").write_text("X = 1\n")
    (tmp_path / "m.py").write_text("import sib\nimport l0r_not_a_module_zz\n")
    r = run_local(tmp_path, ["python3", "m.py"], str(tmp_path))
    assert len(r) == 1 and r[0][0] == "warn" and "l0r_not_a_module_zz" in r[0][1] and "sib" not in r[0][1]


def test_missing_dir_skips_script_checks(tmp_path):
    assert run_local(tmp_path, ["python3", "a.py"], str(tmp_path / "later")) == []


def test_report_splits_refusals_and_warnings():
    fake = lambda host, d, cmd: [("refuse", "script x missing"), ("warn", "imports q")]
    M_setup = M.setup_preflight
    M.setup_preflight = lambda *a, **k: None
    try:
        ref, warn = M.preflight_report(["h1", "h2"], "/d", [], ["python3", "x.py"], deep=fake)
    finally:
        M.setup_preflight = M_setup
    assert ref == ["h1: script x missing"] and warn == ["h1: imports q"]


def test_unreachable_host_proves_nothing():
    def boom(*a, **k):
        raise OSError("ssh down")
    assert M.deep_preflight("h", "/d", ["python3", "x.py"], run=boom) == []
    assert M.deep_rows("garbage") == []


def test_abs_missing_shell_script_refuses(tmp_path):
    r = run_local(tmp_path, ["bash", str(tmp_path / "nope.sh")], str(tmp_path))
    assert r and r[0][0] == "refuse" and "NOT-RUN SETUP missing script" in r[0][1]
    r = run_local(tmp_path, ["bash", "-lc", "cd /x; bash /srv/zz_no_such/run.sh a"], str(tmp_path))
    assert r and "missing script /srv/zz_no_such/run.sh" in r[0][1]
    r = run_local(tmp_path, ["python3", str(tmp_path / "nope.txt")], str(tmp_path))
    assert r and "missing script" in r[0][1]


def test_abs_script_false_positives_stay_quiet(tmp_path):
    (tmp_path / "ok.sh").write_text("true\n")
    assert run_local(tmp_path, ["bash", str(tmp_path / "ok.sh")], str(tmp_path)) == []
    assert run_local(tmp_path, ["bash", "/etc/zz_not_under_dir.sh"], str(tmp_path)) == []
    assert run_local(tmp_path, ["bash", "rel.sh"], str(tmp_path)) == []
    f = str(tmp_path / "gen.sh")
    assert run_local(tmp_path, ["bash", "-c", "echo hi > %s; bash %s" % (f, f)], str(tmp_path)) == []
    assert run_local(tmp_path, ["bash", "-c", "cp /srv/a/b.sh %s && bash %s" % (f, f)], str(tmp_path)) == []


R2 = "/srv/opentallas-scratch2/claude"
needs_r2 = __import__("pytest").mark.skipif(not Path(R2).is_dir(), reason="no scratch2 on this host")


def run_skip(tmp, cmd, d=None, skip=()):
    r = subprocess.run([sys.executable, "-I", "-c", M.DEEP_PREFLIGHT_PY], input=json.dumps({"d": d, "cmd": cmd, "skip": list(skip)}), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return M.deep_rows(r.stdout)


@needs_r2
def test_missing_input_arg_and_flag_value_refuse(tmp_path):
    miss = R2 + "/zz_pf_x/input.json"
    r = run_local(tmp_path, ["python3", "-c", "pass", "--in", miss], str(tmp_path))
    assert r and r[0][0] == "refuse" and r[0][1] == "NOT-RUN SETUP missing input " + miss
    r = run_local(tmp_path, ["python3", "-c", "pass", "--cfg=" + miss], str(tmp_path))
    assert r and "missing input " + miss in r[0][1]
    r = run_local(tmp_path, ["bash", "-c", "cd /tmp && python3 x.py --in %s --n 3" % miss], str(tmp_path))
    assert r and "missing input " + miss in r[0][1]
    r = run_local(tmp_path, ["python3", "-c", "pass", R2 + "/zz_pf_missing_file.json"], str(tmp_path))
    assert r and "missing input" in r[0][1]          # parent exists, file does not


@needs_r2
def test_inputs_false_positives_stay_quiet(tmp_path):
    (tmp_path / "x.py").write_text("pass\n")
    miss = R2 + "/zz_pf_x/input.json"
    here = str(tmp_path)
    q = lambda cmd: run_local(tmp_path, cmd, here)
    assert q(["python3", "-c", "pass", "--out", miss]) == []
    assert q(["python3", "-c", "pass", "--output=" + miss]) == []
    assert q(["python3", "-c", "pass", "--log", miss, "-o", miss]) == []
    assert q(["python3", "-c", "pass", "--out-dir", miss]) == []
    assert q(["bash", "-c", "echo hi > %s" % miss]) == []
    assert q(["bash", "-c", "echo hi >> %s; cat >> %s" % (miss, miss)]) == []
    assert q(["bash", "-c", "mkdir -p %s && cp a %s/f && python3 x.py --in %s/f" % (R2 + "/zz_pf_x", R2 + "/zz_pf_x", R2 + "/zz_pf_x")]) == []
    assert q(["bash", "-c", "tee %s < /dev/null; python3 x.py --in %s" % (miss, miss)]) == []
    assert q(["python3", "-c", "pass", R2 + "/zz_*/glob.json", "$HOME/x", "~/x", "https://h/srv/opentallas-scratch2/a"]) == []
    assert q(["python3", "-c", "pass", "/tmp/not_scratch/x.json"]) == []
    assert q(["python3", "-c", "pass", R2]) == []


@needs_r2
def test_missing_parent_under_dir_or_stage_skipped(tmp_path):
    under = str(tmp_path / "zz" / "in.json")
    # a path under --dir whose parent is missing (the job creates it) is quiet, and --dir absent here means spill / autostage copies it
    d2 = R2 + "/zz_pf_lane"
    assert run_local(tmp_path, ["python3", "-c", "pass", d2 + "/a/b.json"], d2) == []
    assert run_skip(tmp_path, ["python3", "-c", "pass", "--in", R2 + "/zz_pf_stage/in.json"], str(tmp_path), skip=[R2 + "/zz_pf_stage"]) == []
    r = run_skip(tmp_path, ["python3", "-c", "pass", "--in", R2 + "/zz_pf_stage/in.json"], str(tmp_path))
    assert r and "missing input" in r[0][1]            # parent missing and outside --dir: reported


def test_helpers_hint_and_skip_paths():
    assert M.abs_input_hint(["python3", "x.py", "--in", "/srv/opentallas-scratch2/a"])
    assert M.abs_input_hint(["bash", "-c", "cat /srv/opentallas-scratch/a"])
    assert not M.abs_input_hint(["python3", "x.py", "/tmp/a"])
    assert M.stage_skip_paths(["/srv/a", "h:/srv/b"], ["/srv/c"]) == ["/srv/a", "/srv/b", "/srv/c"]


@needs_r2
def test_validated_copy_endpoints_are_not_generic_inputs(tmp_path):
    src = R2 + "/zz_pf_copy_remote_source.json"
    dst = R2 + "/zz_pf_copy_new_destination.json"
    extra = R2 + "/zz_pf_copy_unrelated_input.json"
    cmd = ["python3", "-c", "pass", src, dst, extra]
    skip = M.stage_skip_paths([], [], cmd, copy_job={"src": src, "dst": dst})
    assert run_skip(tmp_path, cmd, str(tmp_path), skip=skip) == [
        ("refuse", "NOT-RUN SETUP missing input " + extra)
    ]


def test_rel_input_missing_refuses_and_negatives_stay_quiet(tmp_path):
    here = str(tmp_path)
    q = lambda line: run_local(tmp_path, ["bash", "-c", line], here)
    r = q("grep foo census.tsv | head -3")
    assert r and r[0][0] == "refuse" and r[0][1] == "NOT-RUN SETUP missing input census.tsv (under %s)" % here
    assert "missing input rows/a.json" in q("cat rows/a.json")[0][1]
    assert "missing input in.txt" in q("sort < in.txt")[0][1]
    assert "missing input run.sh" in q("bash run.sh a b")[0][1]
    r = run_local(tmp_path, ["grep", "-n", "pat", "gone.log"], here)
    assert r and "missing input gone.log" in r[0][1]
    (tmp_path / "there.tsv").write_text("x\n")
    (tmp_path / "t.py").write_text("pass\n")
    assert "missing input cfg.json" in q("python3 t.py --cfg cfg.json")[0][1]
    assert q("grep foo there.tsv; head -n 5 there.tsv; sed -n 's/a/b/p' there.tsv") == []
    assert q("echo hi > made.txt; cat made.txt") == []
    assert q("touch a.tsv && cat a.tsv; cp there.tsv b.tsv && head b.tsv; mkdir -p sub; cat sub/x.json") == []
    assert q("python3 t.py --out o.json; cat o.json; tee z.txt < /dev/null; cat z.txt") == []
    assert q("[ -f maybe.env ] && cat maybe.env") == []
    assert q("cd /tmp && cat there.tsv") != [] and q("cd /tmp; true") == []     # cd moves the base
    assert q("docker ps; git status; grep -r foo src; python3 t.py start; cat -") == []                  # subcommand / bare words
    assert q("cat <<EOF\nnope.txt\nEOF") == []
    assert q("cat $HOME/x.txt ~/y.txt *.log https://h/z.txt") == []
    assert run_skip(tmp_path, ["bash", "-c", "cat staged.json"], here, skip=[here + "/staged.json"]) == []
    assert run_skip(tmp_path, ["bash", "-c", "cat staged.json"], here, skip=["staged.json"]) == []
    assert run_local(tmp_path, ["bash", "-c", "cat staged.json"], str(tmp_path / "later")) == []          # --dir not here: spill copies it


def test_source_missing_and_no_file(tmp_path):
    here = str(tmp_path)
    q = lambda line: run_local(tmp_path, ["bash", "-c", line], here)
    r = q(". ./env.sh; echo go")
    assert r and r[0][1] == "NOT-RUN SETUP missing sourced file ./env.sh (under %s)" % here
    assert "missing sourced file envx.sh" in q("source envx.sh && true")[0][1]
    assert "missing sourced file /srv/zz_no_such/env.sh" in q(". /srv/zz_no_such/env.sh")[0][1]
    for line in (". ; echo hi", "source", "true && . && echo x", ". ./a.sh; . "):
        assert any(x[1] == "NOT-RUN SETUP source with no file" for x in q(line)), line
    (tmp_path / "env.sh").write_text("X=1\n")
    assert q(". ./env.sh; source env.sh; . %s/env.sh" % here) == []
    assert q("echo X=1 > new.env; . ./new.env") == []
    assert q(". $ENVF; source $HOME/e.sh; . ~/e.sh") == []
    assert q("[ -f opt.env ] && . opt.env") == []


def test_empty_variable_root_path(tmp_path):
    here = str(tmp_path)
    q = lambda line: run_local(tmp_path, ["bash", "-c", line], here)
    r = q("mkdir -p /kv_a5t9_x.building && cp a /kv_a5t9_x.building/f")
    assert r and "NOT-RUN SETUP path /kv_a5t9_x.building looks like an empty variable" in r[0][1]
    r = run_local(tmp_path, ["python3", "-c", "pass", "--out", "/zz_pf_empty/out.json"], here)
    assert r and "path /zz_pf_empty/out.json looks like an empty variable" in r[0][1]
    ok = ["/srv/zz_pf_new/x", "/tmp/zz_pf", "/home/u/x", "/var/tmp/x", "/usr/bin/env", "/opt/x", "/etc/hosts", "/work/zz", "/dev/null", "/proc/self", "/mnt/x",
          "/run/x", "/root/x", "/bin/sh", "/lib/x", "/sbin/x", "/boot/x", "/media/x", "/sys/x"]
    assert q("ls " + " ".join(ok)) == []
    (tmp_path / "there.txt").write_text("x\n")
    assert q("sed -n '/foo/p' there.txt; grep /foo/bar there.txt; awk '/x/ {print}' there.txt") == []
    assert q("mkdir -p /zz_pf_made; cp a /zz_pf_made/f") != []                  # the mkdir target itself is the empty-variable symptom
    assert run_local(tmp_path, ["python3", "-c", "pass", "$X/a", "/"], here) == []


def test_docker_volume_spec_checks_only_the_host_side(tmp_path):
    """HEAD-INT-R3 12:xx: -v /srv/.../HEAD-INT-R3:/r:ro was reported as missing input '<path>:/r:ro'; only the host side is an input path"""
    r = run_local(tmp_path, ["docker", "run", "--rm", "-v", "/srv/opentallas-scratch2/claude/zz-missing-r5/x:/r:ro", "img", "ls", "/r"], str(tmp_path))
    msgs = [x[1] for x in r]
    assert any("missing input /srv/opentallas-scratch2/claude/zz-missing-r5/x" in m for m in msgs)
    assert not any(":/r:ro" in m for m in msgs)
    assert run_local(tmp_path, ["docker", "run", "--rm", "-v", str(tmp_path) + ":/r:ro", "img", "ls", "/r"], str(tmp_path)) == []


@needs_r2
def test_shell_assignment_path_is_not_an_input(tmp_path):
    # kit_wave type_overlay: `if ...; then overlay_receipt=<out>; fi; tool ${overlay_receipt:+--prepared-receipt "$overlay_receipt"}`
    miss = R2 + "/zz_pf_x/type_overlay_prepared.json"
    here = str(tmp_path)
    q = lambda cmd: run_local(tmp_path, cmd, here)
    assert q(["bash", "-c", "cd /tmp && { r=; if true; then r=%s; fi; python3 -c pass ${r:+--x \"$r\"}; }" % miss]) == []
    assert q(["bash", "-c", "R=%s python3 -c pass" % miss]) == []
    assert q(["bash", "-c", "export R=%s; python3 -c pass" % miss]) == []
    # a real command argument after a keyword is still checked
    r = q(["bash", "-c", "if true; then python3 x.py --in %s; fi" % miss])
    assert r and "missing input " + miss in r[0][1]
    r = q(["bash", "-c", "python3 x.py cfg=%s" % miss])
    assert r and "missing input " + miss in r[0][1]


@needs_r2
def test_out_named_assignment_still_marks_its_path_made(tmp_path):
    # kit_wave kit_rtl: `python3 bind.py kit-rtl ... --kit <W>/rtl && TYPE=t OUT=<W>/rtl PLAN=p bash -c <post.d step>` (b38b3 regression)
    w = R2 + "/zz_pf_x"
    here = str(tmp_path)
    (tmp_path / "x.py").write_text("pass\n")
    q = lambda cmd: run_local(tmp_path, cmd, here)
    assert q(["bash", "-c", "cd %s && python3 x.py kit-rtl p --kit %s/rtl && TYPE=t OUT=%s/rtl PLAN=p bash -c true step" % (here, w, w)]) == []
    assert q(["bash", "-c", "export LOG_DIR=%s/logs; python3 x.py --in %s/logs/a.json" % (w, w)]) == []
    # a non-out assignment does not hide a real missing input
    r = q(["bash", "-c", "R=%s/rtl python3 x.py --kit %s/rtl" % (w, w)])
    assert r and "missing input " + w + "/rtl" in r[0][1]


def test_fetch_inputs_action_paths_are_not_setup_errors():
    """TOOL-CAS acceptance 4: an ot_action --fetch-inputs action fetches its declared inputs, so their absence is no SETUP refusal"""
    cmd = ["bash", "-c", "cd /srv/o && python3 -I /srv/t/ot_action.py run --stage g --work /srv/o --declared --sealed /srv/src "
           "--immutable /srv/rt/abc --input /srv/g/in --fetch-inputs -- python3 /srv/rt/abc/x.py --src /srv/src"]
    assert M.fetch_input_paths(cmd) == ["/srv/g/in", "/srv/rt/abc", "/srv/src"]
    assert M.fetch_input_paths(["bash", "-c", "python3 -I /srv/t/ot_action.py run --input /srv/g/in -- true"]) == []
    assert "/srv/src" in M.stage_skip_paths([], [], cmd)
    tree = "/srv/opentallas-scratch2/x-missing-tree"
    rows = M.deep_rows(subprocess.run([sys.executable, "-I", "-c", M.DEEP_PREFLIGHT_PY], capture_output=True, text=True,
                                      input=json.dumps({"d": "/tmp", "cmd": ["python3", "-I", "/srv/t/ot_action.py", "run", "--input",
                                                                             tree, "--fetch-inputs", "--", "cat", tree],
                                                        "skip": M.stage_skip_paths([], [], ["python3 /srv/t/ot_action.py --input " + tree
                                                                                            + " --fetch-inputs"])}) + "\\n").stdout)
    assert not any(t.startswith("NOT-RUN SETUP missing input " + tree) for _s, t in rows)


def test_composed_rt_launch_tree_is_not_a_missing_input(tmp_path):
    tree = "/srv/opentallas-scratch2/zz_qc_r5_absent/rt_tools_launch/ev@abc+pin"
    line = "[ -f %s/.rt_launch_ok ] || { bash \"$R\"/tools/autopilot/rt_launch_tree.sh; }; cd %s && ls" % (tree, str(tmp_path))
    assert [r for r in run_local(tmp_path, ["bash", "-c", line], str(tmp_path)) if r[0] == "refuse"] == []
    # control: a plain input under the same absent tree is still refused
    r = run_local(tmp_path, ["bash", "-c", "cat %s/tools/x.json" % tree], str(tmp_path))
    assert r and r[0][0] == "refuse" and "missing input" in r[0][1]


def test_outputs_named_by_format_flag_or_last_argument_do_not_refuse(tmp_path):
    """TABLE-HYGIENE 12-05: the two false rc 78 refusals of 08:23-08:25 (abut_g0.py --tsv col_pairs.tsv; netjson.sh KIT .../net/v2.json)"""
    (tmp_path / "abut.py").write_text("print(1)\n")
    (tmp_path / "plan.json").write_text("{}\n")
    r = run_local(tmp_path, ["python3", "-I", "abut.py", "plan", "plan.json", "--out", "col_pairs.json", "--tsv", "col_pairs.tsv"], str(tmp_path))
    assert [x for x in r if x[0] == "refuse"] == []
    root = "/srv/opentallas-scratch2/zz_no_such_lane"
    r = run_local(tmp_path, ["python3", "abut.py", "--tsv", root + "/p.tsv"], str(tmp_path))
    assert [x for x in r if x[0] == "refuse"] == []
    # the trailing-output rule needs an existing parent under a scratch root; a missing input flag still refuses
    r = run_local(tmp_path, ["python3", "abut.py", "--plan", "absent_plan.json"], str(tmp_path))
    assert [x for x in r if x[0] == "refuse"]


def test_trailing_output_rule_text():
    """the rule is host-path based (scratch roots), so it is exercised here with the roots pointed at an existing directory"""
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        d = str(Path(d).resolve())
        code = M.DEEP_PREFLIGHT_PY.replace('_ROOTS = ("/srv/opentallas-scratch2/", "/srv/opentallas-scratch/")', '_ROOTS = (%r,)' % (d + "/"))
        for f in ("netjson.sh", "kit"):
            (Path(d) / f).write_text("true\n")
        (Path(d) / "net").mkdir()

        def q(cmd):
            r = subprocess.run([sys.executable, "-I", "-c", code], input=json.dumps({"d": d, "cmd": cmd}), capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
            return M.deep_rows(r.stdout)

        r = q(["bash", d + "/netjson.sh", d + "/kit", d + "/net/v2.json"])
        assert [x[0] for x in r] == ["warn"] and "taken as the output" in r[0][1]
        r = q(["bash", d + "/netjson.sh", d + "/absent_kit", d + "/net/v2.json"])
        assert [x for x in r if x[0] == "refuse" and "absent_kit" in x[1]]


# ---- FLEET-FIX 12-21 (gate_t1.launch.log): `sg ubuntu -c "OT_TOOLSTALE_RT=<rt> python3 -I <rt>/tools/... --local"` was ONE token, split at its first "=" into one "path" with spaces
@needs_r2
def test_an_sg_c_payload_with_a_var_prefix_is_a_shell_line_not_one_input_path(tmp_path):
    payload = "OT_TOOLSTALE_RT=%s python3 -I -c pass --die s81 --src %s --out %s/zz_out_dir/gate_t1 --local" % (R2, R2, R2)
    assert run_local(tmp_path, ["sg", "ubuntu", "-c", payload], str(tmp_path)) == []                      # the repro: refused with 'missing input <rt> python3 -I ...' before


@needs_r2
def test_a_real_missing_input_inside_an_sg_c_payload_still_refuses_and_names_its_argument(tmp_path):
    miss = R2 + "/zz_pf_x/input.json"
    r = run_local(tmp_path, ["sg", "ubuntu", "-c", "OT_X=1 python3 -I -c pass --in %s" % miss], str(tmp_path))
    assert r and r[0][0] == "refuse" and r[0][1] == "NOT-RUN SETUP missing input " + miss
    r = run_local(tmp_path, ["sg", "ubuntu", "-c", "python3 -c pass --cfg=%s" % miss], str(tmp_path))
    assert r and r[0][0] == "refuse" and r[0][1].startswith("NOT-RUN SETUP missing input " + miss) and "from argument '--cfg=%s'" % miss in r[0][1]
    r = run_local(tmp_path, ["sg", "ubuntu", "--command", "cat " + miss], str(tmp_path))
    assert r and r[0][1] == "NOT-RUN SETUP missing input " + miss


@needs_r2
def test_the_refusal_names_the_argument_it_took_the_path_from(tmp_path):
    miss = R2 + "/zz_pf_x/input.json"
    r = run_local(tmp_path, ["python3", "-c", "pass", "--cfg=" + miss], str(tmp_path))
    assert "from argument '--cfg=%s'" % miss in r[0][1] and "does not exist here" in r[0][1]
    r = run_local(tmp_path, ["python3", "-c", "pass", "--in", miss], str(tmp_path))
    assert r[0][1] == "NOT-RUN SETUP missing input " + miss                                    # the token IS the path: nothing to add
    r = run_local(tmp_path, ["docker", "run", "-v", miss + ":/r:ro", "img"], str(tmp_path))
    assert ":/r:ro" not in r[0][1]                                                             # a docker volume spec is not echoed


@needs_r2
def test_a_word_with_white_space_is_never_one_input_path(tmp_path):
    msg = R2 + "/zz_pf_x/input.json is the file to read"
    assert run_local(tmp_path, ["python3", "-c", "pass", "--msg=" + msg], str(tmp_path)) == []
    assert run_local(tmp_path, ["python3", "-c", "pass", msg], str(tmp_path)) == []


@needs_r2
def test_an_assignment_prefix_inside_the_payload_is_not_an_input(tmp_path):
    miss = R2 + "/zz_pf_x/never"
    assert run_local(tmp_path, ["sg", "ubuntu", "-c", "FOO=%s python3 -c pass" % miss], str(tmp_path)) == []
    assert run_local(tmp_path, ["sg", "ubuntu", "python3", "-c", "pass"], str(tmp_path)) == []   # not the -c form: unchanged


@needs_r2
def test_sg_without_dash_c_keeps_its_arguments_as_they_were(tmp_path):
    miss = R2 + "/zz_pf_x/input.json"
    r = run_local(tmp_path, ["sg", "ubuntu", "cat", miss], str(tmp_path))
    assert r and r[0][1] == "NOT-RUN SETUP missing input " + miss


@needs_r2
def test_a_very_long_argument_is_shortened_in_the_refusal(tmp_path):
    miss = R2 + "/zz_pf_x/" + "a" * 400
    r = run_local(tmp_path, ["python3", "-c", "pass", "--cfg=" + miss], str(tmp_path))
    assert "..." in r[0][1] and len(r[0][1]) < len(miss) * 2 + 120 and r[0][1].count("a" * 400) == 1


@needs_r2
def test_absent_file_test_operand_is_not_a_missing_input(tmp_path):
    gone = R2 + "/zz_pf_x/stack13_kit.json"
    line = "if [ -f %s ]; then echo run; elif [ ! -e %s ] || test -s %s; then echo none; fi" % (gone, gone, gone)
    assert run_skip(tmp_path, ["bash", "-c", line]) == []
    # the same absent path read outside the test is still refused
    used = run_skip(tmp_path, ["bash", "-c", "[ -f %s ]; cat %s" % (gone, gone)])
    assert [s for s, t in used if "missing input" in t] == ["refuse"]
