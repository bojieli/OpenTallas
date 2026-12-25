"""Long routes and die jobs are the protected class; young jobs are not (S81-SVC's 13 h route was an earlyoom victim)."""
import importlib.machinery, importlib.util, os

_l = importlib.machinery.SourceFileLoader("oomrank", os.path.join(os.path.dirname(os.path.abspath(__file__)), "ot-oom-rank"))
R = importlib.util.module_from_spec(importlib.util.spec_from_loader("oomrank", _l))
_l.exec_module(R)
H = 3600


def test_protected_classes():
    assert R.protected(dict(die=True, stage=1, age_s=60), 60)
    assert R.protected(dict(die=False, stage=6, age_s=13 * H), 300)      # resumed container of a long route
    assert R.protected(dict(die=False, stage=6, age_s=2 * H), 2 * H)
    assert R.protected(None, 5 * H)


def test_young_jobs_are_not():
    assert not R.protected(dict(die=False, stage=6, age_s=H - 60), H - 60)
    assert not R.protected(dict(die=False, stage=3, age_s=3 * H), 3 * H)
    assert not R.protected(None, H)


def test_scripts_only_move_their_own_value():
    assert '-lt 500' in R.RAISE and 'echo 500' in R.RAISE
    assert '"$v" = 500' in R.LOWER


def test_young_signoff_decks_are_protected():
    assert R.protected(dict(die=False, stage=1, age_s=600, cmd="bash /srv/x/MDRC-CORES/redo_cb/cb_one.sh cbn"), 600)


def test_qc_and_head_routes_are_protected_while_young():
    assert R.protected(dict(die=False, stage=5, age_s=600, cmd="bash /srv/x/QC-SIGNFIX/cbf_q01_s2_1208/gen/run_route.sh"), 600)
    assert R.protected(dict(die=False, stage=5, age_s=3700), 3700)
