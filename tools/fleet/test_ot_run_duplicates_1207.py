import importlib.util
import json
import os
from importlib.machinery import SourceFileLoader

HERE = os.path.dirname(os.path.abspath(__file__))
_l = SourceFileLoader("otrun_dup", os.path.join(HERE, "ot-run"))
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("otrun_dup", _l))
_l.exec_module(R)
ROOT = "/srv/opentallas-scratch2/claude/ot-jobs"


def cl(tmp_path, kits, cmd="bash run"):
    out = {}
    for i, k in enumerate(kits):
        spec = tmp_path / ("s%d.json" % i)
        spec.write_text(json.dumps({"work": {"at": k}, "root": ROOT}))
        out[100 + i] = (["--job", str(spec), "--dir", ROOT, "--", *cmd.split()], ROOT)
    return out


def test_sealed_jobs_sharing_the_root_are_not_duplicates(tmp_path):
    c = cl(tmp_path, ["/srv/a/kit1", "/srv/a/kit2", "/srv/a/kit3"])
    assert R.duplicates_report(c) == {}
    c.update({200: (["--dir", ROOT, "--", "x"], ROOT), 201: (["--dir", ROOT, "--", "x"], ROOT)})
    assert R.duplicates_report(c) == {}


def test_same_kit_and_command_is_a_duplicate(tmp_path):
    c = cl(tmp_path, ["/srv/a/kit1", "/srv/a/kit1"])
    assert list(R.duplicates_report(c).values()) == [[100, 101]]


def test_cancel_of_the_shared_root_is_refused(capsys):
    assert R.cancel(ROOT, True) == 2 and "REFUSED" in capsys.readouterr().out


def test_pid_cancel_never_stops_by_a_dir_another_client_holds():
    cl = {1: (["--dir", "/srv/k", "--", "a"], "/srv/k"), 2: (["--dir", "/srv/k", "--", "a"], "/srv/k"), 3: (["--dir", "/srv/j", "--", "a"], "/srv/j")}
    assert R.own_dirs({2: cl[2]}, set(), cl) == []
    assert R.own_dirs({3: cl[3]}, set(), cl) == ["/srv/j"]
    assert R.own_dirs({9: (["--dir", ROOT, "--", "a"], ROOT)}, set(), cl) == []
