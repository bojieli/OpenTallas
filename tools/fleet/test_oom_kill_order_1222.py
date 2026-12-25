"""COORD 12-22 kill order: kits start at oom_score_adj 600 and an age bound lowers it (400 after 1 h, 200 after 4 h, 100 after 12 h); the checks (route_bind, signoff,
drc_truth, drc_passes) sit one step lower; die jobs and late stages are untouched."""
import importlib.machinery
import importlib.util
import os
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
_l = importlib.machinery.SourceFileLoader("ot_oom_age_ko", str(HERE / "ot-oom-age"))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_oom_age_ko", _l))
_l.exec_module(M)
H = 3600


def test_age_bound_steps():
    assert [M.age_bound(t) for t in (0, 59 * 60, H, 4 * H - 1, 4 * H, 12 * H - 1, 12 * H, 100 * H)] == [600, 600, 400, 400, 200, 200, 100, 100]


def test_checks_are_one_step_lower_at_every_age():
    for t in (0, H, 4 * H, 12 * H):
        assert M.age_bound(t, True) < M.age_bound(t)
    assert [M.age_bound(t, True) for t in (0, H, 4 * H, 12 * H)] == [400, 200, 100, 50]


def test_victim_adj_never_exceeds_the_age_bound_and_late_stages_stay_zero():
    gp = "openroad -no_init /work/scripts/global_place.tcl"
    assert M.victim_adj(gp, 0, 30.0, comm="openroad") <= 600
    assert M.victim_adj(gp, 5 * H, 0.5, comm="openroad") <= 200            # a small old job: the curve says 300, the bound says 200
    assert M.victim_adj(gp, 13 * H, 0.5, comm="openroad") <= 100
    assert M.victim_adj("openroad /work/scripts/detail_route.tcl", 60, 30.0, comm="openroad") == 0
    assert M.victim_adj("python3 route_bind.py run", 0, 30.0, comm="python3") <= 400
    assert M.victim_adj("python3 signoff.py x", 2 * H, 30.0, comm="python3") <= 200
    assert M.victim_adj("openroad drc_truth.tcl", 5 * H, 0.5, comm="openroad") <= 100


def test_young_beats_old_whatever_the_rss():
    gp = "openroad -no_init /work/scripts/global_place.tcl"
    young = M.victim_adj(gp, 10 * 60, 20.0, comm="openroad")
    old = M.victim_adj(gp, 13 * H, 20.0, comm="openroad")
    assert young > old


def test_ot_heavy_start_values():
    src = (HERE / "ot-heavy").read_text()
    fn = src[src.index("_oh_is_check() {"):src.index("# MEM-GUARD 12-22 (COORD): the same class guard")]      # the case below reads the arguments through it (FLEET-FIX 12-25)
    blk = fn + src[src.index("_adj=${KIT_OOM_ADJ"):src.index('export OT_HEAVY_OOM_ADJ="$_adj"')]
    blk = re.sub(r'echo "\$_adj" > /proc/self/oom_score_adj[^\n]*', ":", blk)

    def adj(*cmd, **env):
        r = subprocess.run(["bash", "-c", blk + '\necho "$_adj"', "x"] + list(cmd), capture_output=True, text=True, env=dict(os.environ, **env))
        return int(r.stdout.strip())
    assert adj("kit.sh", "stage") == 600
    for c in ("route_bind.py", "tools/die_plan/signoff.py", "drc_truth.py", "drc_passes.sh"):
        assert adj("python3", c) == 400, c
    assert adj("kit.sh", OT_HEAVY_CPU="crit") == 0
    assert adj("kit.sh", KIT_OOM_ADJ="300") == 300 and adj("python3", "signoff.py", KIT_OOM_ADJ="300") == 300
