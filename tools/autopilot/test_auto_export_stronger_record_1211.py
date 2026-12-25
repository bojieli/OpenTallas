"""EXPORT-GATE 12-11 (COORD, S81 dsdv_svc_sx_hrow 1d90495c546d): two records of one database sha.  The archived SIGNED minimal record has no short scan; the
stage-1 ROUTED record has one bound to the database.  The stronger evidence is exported as the unit's own ROUTED record; the weaker stays and is named."""
import os, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

OSHA, WEAK, STRONG = '1d' * 32, 'b7' * 32, 'e7' * 32
HEAD = 'die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n'
SRC = 'AUTO-EXPORT-1118 epyc8:/k/signoff/signoff.json (spool, die by plan type) R-MINIMAL SIGNED TT -10.26 FF -93.68'


def rows():
    return [['s81', 'dsdv_svc_sx_hrow', 'c', WEAK, '', '/rtx/x/6_final.odb', '10', OSHA, '', 'meta', 'RTX-FULL-AGI-META', SRC]]


def ledger(**weak):
    w = dict(state='meta', odb_sha=OSHA, record=WEAK, unit='dsdv_svc_sx_hrow__ax_1d90495c54', verdict='SIGNED', short_sha=None, routed_ok=False)
    w.update(weak)
    return dict(units={'epyc8:/k/base/6_final.odb': w}, last_scan=0)


def strong(**kw):
    u = dict(host='epyc8', odb='/k/base/6_final.odb', record=STRONG, verdict='NOT SIGNED', tier='ROUTED', routed_ok=True, short_sha=OSHA)
    u.update(kw)
    return u


def test_routed_record_with_short_scan_supersedes_signed_record_without_one():
    assert AE.superseded_records(ledger(), strong(), OSHA, rows()) == [WEAK]


def test_negative_controls():
    L, R = ledger(), rows()
    assert AE.superseded_records(L, strong(short_sha=None), OSHA, R) is None             # candidate has no short scan of this database
    assert AE.superseded_records(L, strong(short_sha='f' * 64), OSHA, R) is None         # short scan of another database
    assert AE.superseded_records(L, strong(routed_ok=False), OSHA, R) is None            # not routed-eligible
    assert AE.superseded_records(L, strong(tier=None), OSHA, R) is None
    assert AE.superseded_records(ledger(short_sha=OSHA), strong(), OSHA, R) is None      # the archived record has a short scan too: one record per sha
    old = ledger()
    del old['units']['epyc8:/k/base/6_final.odb']['short_sha']
    assert AE.superseded_records(old, strong(), OSHA, R) is None                         # older ledger entry, unknown evidence: never supersedes
    assert AE.superseded_records(L, strong(), OSHA, []) is None                          # nothing archived yet
    assert AE.superseded_records(L, strong(), OSHA, [rows()[0][:3] + [STRONG] + rows()[0][4:]]) is None   # this record already has its row
    assert AE.superseded_records(ledger(state='done', equiv_records=[STRONG]), strong(), OSHA, R) is None
    assert AE.superseded_records(L, strong(record='short'), OSHA, R) is None


def test_signed_candidate_rule_is_unchanged():
    # a SIGNED candidate still needs an archived not-SIGNED row (SUPERSEDE-RECORD 12-05)
    assert AE.superseded_records(ledger(), strong(verdict='SIGNED', tier=None), OSHA, rows()) is None


def test_spool_triage_keeps_the_stronger_record_of_an_indexed_database():
    # the weaker unit sits at 'meta'; the spool file of the stronger record must not be dropped as "already exported"
    L = ledger()
    assert AE.superseded_records(L, strong(), L['units']['epyc8:/k/base/6_final.odb']['odb_sha'], rows())
