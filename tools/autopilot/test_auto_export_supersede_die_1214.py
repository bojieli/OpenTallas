"""WRONG-DIE-SUPERSEDE 12-14 (COORD, OPS-LANE): a SIGNED record exported under a die name that is no plan die (hint die 'QC') is superseded by the record
of the SAME database under the right die, only with the explicit `enqueue --supersede-die`.  Both rows stay, the old die is logged, and every refusal is
checked: right-die row already exists, no SIGNED wrong-die row, dies not plan dies / equal, record not SIGNED, ledger unit already present.  A plain
enqueue writes no supersede field."""
import json, os, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402

OSHA, REC, OLDREC = 'e' * 64, '60' * 32, 'e4' * 32
SIGNED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) R-MINIMAL SIGNED TT 174.2 FF 19.52'
NOTSIGNED_SRC = 'AUTO-EXPORT-1118 h1:/k/so0/signoff.json (spool, die by hint) R-MINIMAL COUNTED (record verdict NOT SIGNED) TT 1 FF 2'


def irow(die='QC', rec=OLDREC, osha=OSHA, src=SIGNED_SRC):
    return [die, 'w517', 'c', rec, '', '/rtx/%s/w517/6_final.odb' % die, '10', osha, '', 'meta', 'RTX-FULL-AGI-META', src]


def cand(die='qwen_compute', old='QC', rec=REC, verdict='SIGNED'):
    hint = dict(die=die, supersede_die=old) if old else dict(die=die)
    return dict(host='h1', odb='/k/base/6_final.odb', signoff='/k/so1/signoff.json', record=rec, verdict=verdict, hint=hint)


def ledger(**units):
    return dict(units=units)


def test_accepts_signed_wrong_die_row():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow()])
    assert why is None and sup == [OLDREC]


def test_same_record_id_is_allowed():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(rec=OLDREC), OSHA, [irow()])
    assert why is None and sup == [OLDREC]


def test_refuses_without_flag():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(old=None), OSHA, [irow()])
    assert sup is None and 'no supersede_die' in why


def test_refuses_when_right_die_row_exists():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(rec=OLDREC), OSHA, [irow(), irow(die='qwen_compute')])
    assert sup is None and 'already exists' in why


def test_right_die_row_of_another_record_does_not_block():
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(), irow(die='qwen_compute', rec='aa' * 32)])
    assert why is None


def test_refuses_without_signed_wrong_die_row():
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, [])[0] is None
    assert AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(die='s81')])[0] is None
    sup, why = AE.wrongdie_supersedes(ledger(), cand(), OSHA, [irow(src=NOTSIGNED_SRC)])
    assert sup is None and 'SIGNED row' in why


def test_refuses_non_plan_die_or_equal_die():
    assert AE.wrongdie_supersedes(ledger(), cand(die='QC', old='qc'), OSHA, [irow(die='qc')])[0] is None
    assert AE.wrongdie_supersedes(ledger(), cand(die='qwen_compute', old='qwen_compute'), OSHA, [irow(die='qwen_compute')])[0] is None


def test_refuses_when_record_not_signed():
    assert AE.wrongdie_supersedes(ledger(), cand(verdict='NOT SIGNED'), OSHA, [irow()])[0] is None


def test_refuses_when_ledger_unit_exists():
    key = AE.wrongdie_key('h1:/k/base/6_final.odb', REC, 'qwen_compute')
    assert AE.wrongdie_supersedes(ledger(**{key: dict(state='done')}), cand(), OSHA, [irow()])[0] is None


def test_key_is_distinct_from_record_key():
    base = 'h1:/k/base/6_final.odb'
    assert AE.wrongdie_key(base, REC, 'qwen_compute') != AE.supersede_key(base, REC)
    assert AE.wrongdie_key(base, REC, 'qwen_compute') != AE.wrongdie_key(base, REC, 's81')


def test_index_has_is_die_aware_only_for_wrong_die_units():
    u = dict(odb_sha=OSHA, record=OLDREC, supersedes=[OLDREC], die='qwen_compute', hint=dict(die='qwen_compute', supersede_die='QC'))
    assert AE.index_has([irow()], u) is False                         # the wrong-die row is not this unit's row
    assert AE.index_has([irow(), irow(die='qwen_compute')], u) is True
    plain = dict(odb_sha=OSHA, record=OLDREC, supersedes=[OLDREC], die='qwen_compute', hint={})
    assert AE.index_has([irow()], plain) is True                      # behaviour of the existing SUPERSEDE-RECORD rule is unchanged


def _enqueue(args, spool):
    return AE.enqueue(args[0], die=args[1], supersede_die=args[2], spool=spool)


def test_enqueue_writes_field_only_when_asked():
    so = {'verdict': 'SIGNED', 'profile': 'minimal'}
    import unittest.mock as M
    with tempfile.TemporaryDirectory() as d:
        sp = os.path.join(d, 'spool'); f = os.path.join(d, 'signoff.json'); open(f, 'w').write('{}')
        with M.patch.object(AE, 'marker_defect', return_value=False), M.patch.object(AE, 'r_minimal_pass', return_value=True):
            p1 = AE.enqueue(f, die='qwen_compute', spool=sp)
            row = json.load(open(p1)); assert 'supersede_die' not in row
            p2 = AE.enqueue(f, die='qwen_compute', spool=sp, supersede_die='QC')
            assert json.load(open(p2))['supersede_die'] == 'QC' and json.load(open(p2))['die'] == 'qwen_compute'


def test_cli_refuses_bad_dies():
    for extra in (['--die', 'QC', '--supersede-die', 'x'], ['--die', 'qwen_compute', '--supersede-die', 'qwen_compute']):
        r = subprocess.run([sys.executable, '-I', str(HERE / 'auto_export.py'), 'enqueue', '/nonexistent/signoff.json'] + extra, capture_output=True, text=True)
        assert r.returncode == 2 and 'plan die' in r.stdout
