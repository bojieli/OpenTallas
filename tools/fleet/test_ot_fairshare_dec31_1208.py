"""OWNER 12-08: S81/KV stage-2/3 runs behind HEAD/QC sign-off and every stage-1 job"""
import ot_fairshare as F


def test_classes():
    assert F.behind_signoff("prd-s2eco-ot_s81sl_leaf__t60-1 /x/SIGN-S81/snap")
    assert F.behind_signoff("otc-1 /srv/claude/SIGN-KV/hubEi/cd.tcl")
    assert not F.behind_signoff("prd-s2eco-cbn_q00__cl1 /runs/qwen_compute/kit")          # QC sign-off
    assert not F.behind_signoff("dpkit-col_h9_r0 /runs/s81/kit-wave run_kit_stage1.sh")   # S81 stage 1
    assert not F.behind_signoff("die /srv/claude/DIE-S81-KV/asm")                         # S81 die assembly


def test_behind_job_pauses_first():
    def job(k, behind):
        return dict(key=k, threads=8, stage=3, type=k, die=False, late=True, idle=False, locked=False, running=True, age=10, behind=behind, paused_for=0, tile=False)
    run = F.plan([job("s81", True), job("qc", False)], 8, 0)
    assert "qc" in run and "s81" not in run


def test_old_stack_record_does_not_make_a_unit_done():
    head = "die\tunit\tkind\tstage1\tbasis\todb_sha256\n"
    tally = "# stamp\n" + head + "KV\told\ttype\tyes\tE\taaa\nKV\tnew\ttype\tyes\tE\tbbb\nKV\topen\ttype\tno\tE\t\n"
    assert F.done_names(tally, "# h\naaa\tKV\told\tM12\n") == ["new"]
