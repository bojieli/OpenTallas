"""short repair / record jobs run above long speculative builds"""
import ot_fairshare as F


def test_repair_class():
    assert F.repair_job("s81disp-eco-t71 /srv/claude/S81-DISPATCH/eco_t71", 5)
    assert F.repair_job("python3 stage1_backfill.py run /srv/kit", 8)
    assert not F.repair_job("dpkit-col_h9_r1 run_kit_stage1.sh route", 16)
    assert not F.repair_job("s81disp-eco-big", 32)
    assert not F.behind_signoff("s81disp-eco-t53b /srv/claude/S81-DISPATCH")
