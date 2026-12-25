"""FLEET-FIX 12-25 (COORD): ot-heavy puts a CHECK at oom_score_adj 400 and a KIT at 600 by the program really run, not by a word anywhere in the command line
(a kit whose path or arguments name signoff stayed at 400 and died later than other kits); and OT_MEM_GUARD_ADVISORY=1 only prints what the MEM-GUARD would lower
--mem to.  Each piece of ot-heavy is cut out of the source and run in bash, so the test reads the shipped lines, not a copy."""
import os
import subprocess
import tempfile
from pathlib import Path

SRC = (Path(__file__).parent / "ot-heavy").read_text()
FN = SRC[SRC.index("_oh_prog() {"):SRC.index("# MEM-GUARD 12-22 (COORD): the same class guard")]
ADJ = SRC[SRC.index("_adj=${KIT_OOM_ADJ"):SRC.index('export OT_HEAVY_OOM_ADJ="$_adj"')]
ADJ = "\n".join(ln for ln in ADJ.splitlines() if "/proc/self/oom_score_adj" not in ln)
GUARD = SRC[SRC.index('_MG="${OT_MEM_GUARD_PY'):SRC.index("HEADROOM_GB=32")]


def adj(*cmd, **env):
    r = subprocess.run(["bash", "-c", FN + ADJ + '\necho "$_adj"', "x"] + list(cmd), capture_output=True, text=True, env=dict(os.environ, **env))
    assert r.returncode == 0, r.stderr
    return int(r.stdout.strip())


def prog(*cmd):
    r = subprocess.run(["bash", "-c", "set -u\n" + FN + '\n_oh_prog "$@"', "x"] + list(cmd), capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    return r.stdout.strip()


def test_checks_by_program_stay_at_400():
    for c in ("route_bind.py", "tools/die_plan/signoff.py", "drc_truth.py", "drc_truth_geo.py", "drc_passes.sh", "drc_passes_seeded.sh"):
        assert adj("python3", "-I", "/x/rt/tools/die_plan/" + c, "check") == 400, c
    assert adj("env", "A=1", "nice", "-n", "5", "python3", "/a/b/route_bind.py", "check") == 400
    assert adj("timeout", "3600", "bash", "/a/drc_passes.sh") == 400
    assert adj("/a/b/signoff.py", "run") == 400


def test_a_kit_whose_path_or_arguments_name_a_check_stays_a_kit():
    assert adj("bash", "run_kit.sh", "stage", "/srv/claude/SIGN-QC-SLE/signoff_kit/gen") == 600
    assert adj("python3", "/srv/claude/signoff_runs/kit.py", "--out", "/x/route_bind_dir") == 600
    assert adj("run_kit.sh", "drc_truth_pool") == 600
    assert adj("python3", "kit.py", "signoff.py") == 600                         # a word, not the program
    assert adj("bash", "-c", "cd /x && python3 signoff.py run") == 600          # a chain is not parsed: it stays a kit
    assert adj("python3", "-m", "signoff") == 600


def test_the_other_rules_are_unchanged():
    assert adj("kit.sh") == 600
    assert adj("python3", "signoff.py", KIT_OOM_ADJ="300") == 300
    assert adj("kit.sh", OT_HEAVY_CPU="crit") == 0 and adj("python3", "signoff.py", OT_HEAVY_CPU="crit") == 0


def test_program_reader():
    assert prog("python3", "-I", "/a/route_bind.py", "check") == "route_bind.py"
    assert prog("FOO=1", "nohup", "bash", "/a/b/run_kit.sh") == "run_kit.sh"
    assert prog("bash", "-c", "x") == "" and prog("python3", "-m", "m") == "" and prog() == ""


def guard(mem, advisory=None, conf=None, lowered="20"):
    with tempfile.TemporaryDirectory() as d:
        g = Path(d, "guard.py")
        g.write_text(f'import sys\nprint({lowered})\nsys.stderr.write("MEM-LOWER fake\\n")\n')
        c = Path(d, "ot-heavy.conf")
        c.write_text(conf or "")
        env = {k: v for k, v in os.environ.items() if not k.startswith("OT_MEM_GUARD") and k != "OT_HEAVY_CONF"}
        env.update(OT_MEM_GUARD_PY=str(g), OT_HEAVY_CONF=str(c))
        if advisory is not None:
            env["OT_MEM_GUARD_ADVISORY"] = advisory
        r = subprocess.run(["bash", "-c", f'set -u\nMEM={mem}\n' + GUARD + '\necho "MEM=$MEM"', "x", "python3", "/a/route_bind.py", "check"],
                           capture_output=True, text=True, env=env)
        assert r.returncode == 0, r.stderr
        return r.stdout.strip(), r.stderr


def test_guard_default_lowers_as_before():
    out, err = guard(48)
    assert out == "MEM=20" and "advisory" not in err


def test_guard_advisory_prints_and_keeps_mem_env_and_conf():
    for kw in (dict(advisory="1"), dict(conf="OT_MEM_GUARD_ADVISORY=1\n")):
        out, err = guard(48, **kw)
        assert out == "MEM=48", (kw, out)
        assert "ot-heavy: MEM-GUARD advisory: would lower --mem 48 to 20; NOT applied" in err, err
    out, err = guard(48, advisory="1", lowered="48")          # nothing to lower: no advisory line
    assert out == "MEM=48" and "advisory" not in err
    out, err = guard(48, advisory="0", conf="OT_MEM_GUARD_ADVISORY=1\n")      # the env wins over the conf
    assert out == "MEM=20"
