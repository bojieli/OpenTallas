#!/usr/bin/env python3
"""Tests of the S81 die-level lag consumer (frame_lag_regen.py) on the real tree.  Heavy part ~1-2 min (generator trace)."""
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / 'tools/s81_dv'), str(ROOT / 'tools/autoloop'), str(ROOT / 'tools/die_plan')]
import cutreq  # noqa: E402
import frame_lag_regen as F  # noqa: E402

MANIFEST = 'physical/die_plan/s81/bind/asbuilt_b178_coll_pd7d.json'
TYPE = 'col_h9_r0_p4__t1__cl8ef405e8__pv91095415'
MEMBERS = ['u_t0.cc', 'u_t0.xa', 'u_t0.xb', 'u_t0__payload.o']
BIND_SH = 'physical/die_plan/s81/bind/bind_s81_current.sh'
BEFORE = '428c8db5d8f'            # main before the FRAME_LAG hook


def lag(path, entries=()):
    t = cutreq.empty_lag('S81')
    es = [dict(type=y, scope=s, delta_cycles=d, rate=1, access_cycles=1, request='%s/0/r%d' % (y, i), generator_args=a)
          for i, (y, s, d, a) in enumerate(entries)]
    if es:
        t, _ = cutreq.merge_lag(t, es)
    cutreq.write_json(t, str(path))
    return str(path)


COL = (TYPE, 'frame:col_h9:station:u_t0', 1, [])


class Classify(unittest.TestCase):
    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.t)

    def test_empty_writes_nothing(self):
        p = lag(self.t / 'l.json')
        self.assertEqual(F.regen(p, MANIFEST, self.t / 'out'), F.NOTHING)
        self.assertFalse((self.t / 'out').exists())

    def test_missing_record_refused(self):
        with self.assertRaises(F.Refused):
            F.classify(self.t / 'nope.json')

    def test_classes(self):
        svc = ('svc_hi_dsdv_svc_rs__t4', 'svc:all-slices:SE tap', 3, ['--asbuilt', 'x', '--define', 'OT_SVC_SETAP_D=3'])
        rd = ('svc_hi_x', 'svc:all-slices:pbuf', 0, ['--define', 'OT_S81_SVC_PBUF_RDREG'])
        c = F.classify(lag(self.t / 'l.json', [COL, svc, rd, ('dsdv_x', 'lane:foo', 1, [])]))
        self.assertEqual(c['col'], {'col_h9': ['u_t0']})
        self.assertEqual(c['svc'], {'OT_SVC_SETAP_D': 3, 'OT_S81_SVC_PBUF_RDREG': None})
        self.assertEqual([u['scope'] for u in c['unconsumed']], ['lane:foo'])

    def test_two_stages_refused(self):
        with self.assertRaisesRegex(F.Refused, 'NO-GENERATOR-KNOB'):
            F.classify(lag(self.t / 'l.json', [(TYPE, COL[1], 2, [])]))


class Column(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t = Path(tempfile.mkdtemp())
        cls.lag = lag(cls.t / 'l.json', [COL])
        assert F.regen(cls.lag, MANIFEST, cls.t / 'out') == 0
        cls.rec = str(cls.t / 'out/frame_lag.json')
        cls.r = F.load_record(cls.rec)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.t)
        shutil.rmtree(cls.r['work'], ignore_errors=True)

    def test_check_passes_and_names_every_member(self):
        res = F.check(self.rec)
        self.assertEqual(res['problems'], [])
        self.assertEqual(res['members'], {'col_h9': MEMBERS})

    def test_manifest_is_relative_and_binds_the_staged_kit(self):
        import manifest_paths
        m = Path(self.r['manifest'])
        ab = json.loads(m.read_text())
        self.assertEqual(manifest_paths.check(ab, m.parent, ROOT), [])
        kit = F.plan_kit(ab, 'col_h9')
        self.assertTrue(kit.startswith('work/frame_lag/'))
        self.assertIn('u_y_stg_t0_xa', (ROOT / kit).read_text())

    def test_stale_calendar_fails(self):
        bad = F.check(self.rec, mutate='stale')['problems']
        self.assertTrue(any('calendar is stale' in b for b in bad), bad)
        self.assertTrue(any('pair' in b for b in bad), bad)

    def test_each_member_not_shifted_fails(self):
        for mem in MEMBERS:
            bad = F.check(self.rec, mutate='drop:' + mem)['problems']
            self.assertTrue(any('member %s not shifted' % mem in b for b in bad), (mem, bad))
            self.assertFalse(any('member %s not' % o in b for b in bad for o in MEMBERS if o != mem), (mem, bad))

    def test_changed_lag_fails(self):
        other = lag(self.t / 'other.json', [COL, (TYPE, 'lane:x', 1, [])])
        self.assertTrue(any('lag record changed' in b for b in F.check(self.rec, other)['problems']))

    def sinks(self, name, delta, skip=()):
        d = {}
        for i, mem in enumerate(MEMBERS):
            d['fX.u_r0.u_s%d.i[0]' % i] = ['pin', 'fX.u_r0.%s[0]' % mem, 5 + (0 if mem in skip else delta), True]
        d['fX.u_r0.u_t0.xai[0]'] = ['pin', 'fX.u_r0.u_cf.xa[0]', 0, True]
        d['fX.u_r0.u_e0.clk[0]'] = ['clk', 'core']
        d['fY.u_r0.u_s0.i[0]'] = ['pin', 'fY.u_r0.u_t0.xa[0]', 2, True]        # another master's frame: not staged
        (self.t / name).write_text(json.dumps(d))
        return str(self.t / name)

    def test_ages(self):
        run = lambda a, b: F.ages(self.rec, a, b, None, frames={'fX'})['problems']
        ref = self.sinks('ref.json', 0)
        self.assertEqual(run(ref, self.sinks('new.json', 1)), [])
        bad = run(ref, ref)
        self.assertEqual(sum('not updated' in b for b in bad), 4, bad)
        for mem in MEMBERS:
            bad = run(ref, self.sinks('part.json', 1, skip=(mem,)))
            self.assertTrue(len(bad) == 1 and bad[0].startswith(mem + ': age_edges not updated'), (mem, bad))


class StageRelay(unittest.TestCase):
    def test_fold(self):
        d = {'f.u_r0.u_y_stg_t0_xa.i[3]': ['pin', 'f.u_r0.u_t0.xa[3]', 0, True],
             'f.u_r0.u_y_xa_1_0.i[3]': ['pin', 'f.u_r0.u_y_stg_t0_xa.o[3]', 0, True]}
        with tempfile.NamedTemporaryFile('w', suffix='.json') as t:
            json.dump(d, t)
            t.flush()
            self.assertEqual(F.column_sinks(t.name, {'f'}), {'f.u_r0.u_y_xa_1_0.i[3]': ('f.u_r0.u_t0.xa[3]', 1)})


class SvcRom(unittest.TestCase):
    def test_stale_rom(self):
        with tempfile.TemporaryDirectory() as d:
            for sub, text in (('tree', 'a = 1; // old note\n'), ('same', 'a = 1; // new note\n'), ('moved', 'a = 2;\n')):
                (Path(d) / sub).mkdir()
                (Path(d) / sub / 'r.svh').write_text(text)
            self.assertEqual(F.rom_stale(Path(d) / 'same', Path(d) / 'tree'), [])
            self.assertEqual(F.rom_stale(Path(d) / 'moved', Path(d) / 'tree'), ['r.svh'])


class AsbCompare(unittest.TestCase):
    """the as-built calendar comparison (the extraction itself is a ~32 GB yosys run: frame_lag_regen.py asb)"""

    def sched(self, x=0, go=0, link=3):
        st = {'inputs': {'xs_q0': {'paths': [{'added_edges': x}]}}, 'control': {'go': {'added_edges': go}}}
        return {'station_inputs': {'e0': st}, 'topology': {'nodes': {'n0': {'link_a': link, 'link_b': 3}}, 'root_link': 1}}

    def test_compare(self):
        base = self.sched()
        self.assertEqual(F.asb_compare(base, self.sched(1, 1), {'0': 1}), [])
        for got in (base, self.sched(1, 0), self.sched(0, 1), self.sched(1, 1, link=4)):
            self.assertTrue(F.asb_compare(base, got, {'0': 1}), got)


class Hook(unittest.TestCase):
    """bind_s81_current.sh: FRAME_LAG unset == empty record == the script before the hook (stub python: argv is logged)"""

    def run_sh(self, script, env, tag):
        t = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, t)
        (t / 'bin').mkdir()
        stub = t / 'bin/python3'
        stub.write_text('#!/bin/bash\ncase "$*" in *frame_lag_regen.py*) exec %s "$@";; esac\n' % sys.executable
                        + 'echo "$*" >> %s/argv\nexit 0\n' % t)
        stub.chmod(stub.stat().st_mode | stat.S_IXUSR)
        plan = t / 'plan.json'
        plan.write_text('{}')
        out = t / 'out'
        e = {k: v for k, v in os.environ.items() if not k.startswith(('FRAME_LAG', 'CA_', 'REUSE', 'MANIFEST'))}
        e.update(env(t), PATH='%s/bin:%s' % (t, os.environ['PATH']), PYTHONDONTWRITEBYTECODE='1')
        here = ROOT / 'physical/die_plan/s81/bind' / ('_t_%s_%d.sh' % (tag, os.getpid()))
        here.write_text(script)
        self.addCleanup(here.unlink)
        r = subprocess.run(['bash', str(here), str(plan), str(out)], env=e, capture_output=True, text=True)
        norm = lambda s: re.sub(r'\w{3} \w{3} +\d+ [\d:]+ \w+ \d{4}', 'DATE', s.replace(str(t), 'T'))
        return (r.returncode, norm(r.stdout), norm((t / 'argv').read_text() if (t / 'argv').exists() else ''),
                sorted(str(p.relative_to(out)) for p in out.rglob('*')))

    def test_default_unchanged(self):
        new = (ROOT / BIND_SH).read_text()
        old = subprocess.run(['git', '-C', str(ROOT), 'show', '%s:%s' % (BEFORE, BIND_SH)], capture_output=True, text=True)
        unset = self.run_sh(new, lambda t: {}, 'unset')
        empty = self.run_sh(new, lambda t: {'FRAME_LAG': lag(t / 'empty.json')}, 'empty')
        blank = self.run_sh(new, lambda t: {'FRAME_LAG': ''}, 'blank')
        self.assertEqual(unset, empty)
        self.assertEqual(unset, blank)
        if old.returncode == 0:
            self.assertEqual(self.run_sh(old.stdout, lambda t: {}, 'old'), unset)

    def test_missing_record_fails_the_bind(self):
        rc, out, argv, files = self.run_sh((ROOT / BIND_SH).read_text(), lambda t: {'FRAME_LAG': str(t / 'no.json')}, 'miss')
        self.assertEqual(rc, 1)
        self.assertIn('VERDICT FAIL (frame_lag)', out)


if __name__ == '__main__':
    unittest.main()
