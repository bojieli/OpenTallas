"""FLEET-FIX 12-25 (COORD): ot-heavy puts a CHECK at oom_score_adj 400 and a KIT at 600 by the BASENAME of an argument
(^(route_bind|signoff|drc_truth|drc_passes)\\w*\\.(py|sh)$), not by a word anywhere in the command line (a kit whose path names signoff stayed at 400); and OT_MEM_GUARD_ADVISORY=1 only prints what the MEM-GUARD would lower
--mem to.  Each piece of ot-heavy is cut out of the source and run in bash, so the test reads the shipped lines, not a copy."""
import os
import subprocess
import tempfile
from pathlib import Path

SRC = (Path(__file__).parent / "ot-heavy").read_text()
FN = SRC[SRC.index("_oh_is_check() {"):SRC.index("# MEM-GUARD 12-22 (COORD): the same class guard")]
ADJ = SRC[SRC.index("_adj=${KIT_OOM_ADJ"):SRC.index('export OT_HEAVY_OOM_ADJ="$_adj"')]
ADJ = "\n".join(ln for ln in ADJ.splitlines() if "/proc/self/oom_score_adj" not in ln)
GUARD = SRC[SRC.index('_MG="${OT_MEM_GUARD_PY'):SRC.index("HEADROOM_GB=32")]


def adj(*cmd, **env):
    r = subprocess.run(["bash", "-c", FN + ADJ + '\necho "$_adj"', "x"] + list(cmd), capture_output=True, text=True, env=dict(os.environ, **env))
    assert r.returncode == 0, r.stderr
    return int(r.stdout.strip())


def test_checks_by_basename_stay_at_400():
    for c in ("route_bind.py", "tools/die_plan/signoff.py", "drc_truth.py", "drc_truth_geo.py", "drc_passes.sh", "drc_passes_seeded.sh"):
        assert adj("python3", "-I", "/x/rt/tools/die_plan/" + c, "check") == 400, c
    assert adj("env", "A=1", "nice", "-n", "5", "python3", "/a/b/route_bind.py", "check") == 400
    assert adj("timeout", "3600", "bash", "/a/drc_passes.sh") == 400
    assert adj("/a/b/signoff.py", "run") == 400
    assert adj("python3", "python3", "/a/route_bind.py") == 400                 # nested interpreters


def test_the_reviewers_three_real_patterns_stay_at_400():          # PR-REVIEW-2: 160 of 647 real epyc8 admissions
    assert adj("docker", "run", "--rm", "-v", "/srv/x:/w", "img", "python3", "/w/drc_truth_geo.py", "--odb", "/w/6_final.odb") == 400
    assert adj("python3", "/srv/tools/peak.py", "python3", "-I", "/rt/tools/die_plan/drc_truth.py", "run") == 400
    assert adj("bash", "-c", "cd /x && python3 /rt/tools/die_plan/signoff.py run --kit /k") == 400
    assert adj("bash", "-c", "cd /x; \"python3\" '/rt/signoff.py' stage2") == 400
    assert adj("sh", "-c", "FOO=route_bind.py; echo ok") == 400            # an argument that names the script after =


def test_a_kit_whose_path_only_contains_the_word_stays_a_kit():
    assert adj("bash", "run_kit.sh", "stage", "/srv/claude/SIGN-QC-SLE/signoff_kit/gen") == 600
    assert adj("python3", "/srv/claude/signoff_runs/kit.py", "--out", "/x/route_bind_dir") == 600
    assert adj("run_kit.sh", "drc_truth_pool") == 600
    assert adj("bash", "/srv/claude/signoff.py_x/run_kit.sh", "stage") == 600     # a kit DIRECTORY named signoff.py_x
    assert adj("python3", "/srv/claude/signoff.py/kit.py") == 600                  # a directory named like the script; kit.py is the program
    assert adj("bash", "-c", "cd /srv/signoff_kit && make kit") == 600
    assert adj("python3", "-m", "signoff") == 600
    assert adj("python3", "/a/my_signoff.py", "run") == 600                        # the ^ anchor: a script that only ends in the name is not the check
    assert adj("python3", "/a/signoff.py.bak", "run") == 600                       # the $ anchor: nor is a file that only starts with it
    assert adj("python3", "kit.py", "signoff.py") == 400                           # PR-REVIEW-2: the one case that goes back to 400 (an argument whose basename is the script)


def test_the_other_rules_are_unchanged():
    assert adj("kit.sh") == 600
    assert adj("python3", "signoff.py", KIT_OOM_ADJ="300") == 300
    assert adj("kit.sh", OT_HEAVY_CPU="crit") == 0 and adj("python3", "signoff.py", OT_HEAVY_CPU="crit") == 0
    assert adj() == 600                                                            # no argument at all (set -u safe)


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
