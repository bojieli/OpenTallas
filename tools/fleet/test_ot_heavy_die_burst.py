"""DIE-BURST warning (STACK-TOOLS 12-12, COORD): die-class admissions skip the memory gate (owner rule 11-24, nothing is delayed), but more than 4 on one host
within 60 s write a DIE-BURST WARNING line to die-admit.log before memory falls (epyc9: 16 workers, MemAvailable 109 -> 25 GB)."""
import os
import re
import subprocess
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = open(os.path.join(HERE, "ot-heavy")).read()
FN = re.search(r"# DIE_BURST_FN BEGIN.*?# DIE_BURST_FN END", SRC, re.S).group(0)


def run(tmp_path, n, env=None, mem="14"):
    meminfo = tmp_path / "meminfo"
    meminfo.write_text("MemAvailable:   104857600 kB\n")
    e = dict(os.environ, D=str(tmp_path), OT_HEAVY_MEMINFO=str(meminfo), **(env or {}))
    script = FN + '\nflock -x 7\ndie_burst_note "$1" "$2"\n'
    def one(i):
        return subprocess.run(["bash", "-c", "exec 7>%s/lock; %s" % (tmp_path, script.replace("flock -x 7", "flock -x 7")), "x", "oth-ubuntu-%d" % i, mem],
                              env=e, capture_output=True, text=True)
    with ThreadPoolExecutor(n) as ex:
        return list(ex.map(one, range(n)))


def lines(tmp_path):
    f = tmp_path / "die-admit.log"
    return f.read_text().splitlines() if f.exists() else []


def test_four_admissions_in_the_window_do_not_warn(tmp_path):
    run(tmp_path, 4)
    assert lines(tmp_path) == []
    assert len((tmp_path / "die-bypass.log").read_text().splitlines()) == 4


def test_sixteen_simultaneous_admissions_warn_and_delay_nothing(tmp_path):
    res = run(tmp_path, 16)
    assert all(r.returncode == 0 for r in res)                     # nothing refused or failed
    w = [l for l in lines(tmp_path) if "DIE-BURST WARNING" in l]
    assert len(w) == 12                                             # admissions 5..16 each see more than 4 in the window
    assert re.search(r"16 die-class admissions .* within 60 s, 224 GB declared in total, MemAvailable 100 GB", w[-1])
    assert any("DIE-BURST WARNING" in r.stderr for r in res)


def test_window_and_threshold_are_configurable(tmp_path):
    run(tmp_path, 3, env={"DIE_BURST_N": "1"})
    assert len([l for l in lines(tmp_path) if "DIE-BURST WARNING" in l]) == 2


def test_hooked_into_the_die_admission_only():
    assert '[ "$_dieclass" = 1 ] && die_burst_note "$UNIT" "$MEM"' in SRC
    assert SRC.index("die_burst_note() {") < SRC.index('[ "$_dieclass" = 1 ] && die_burst_note')


def test_old_log_is_trimmed(tmp_path):
    (tmp_path / "die-bypass.log").write_text("".join("1 u 1\n" for _ in range(500)))
    run(tmp_path, 1)
    assert len((tmp_path / "die-bypass.log").read_text().splitlines()) <= 201
