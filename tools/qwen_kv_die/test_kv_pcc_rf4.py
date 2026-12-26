"""PCC-RF4 12-25: controller lead, exclusive controller time in the frame, embedding read calendar, core generator."""
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

R = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(R), str(R / 'tools'), str(R / 'tools/qwen_kv_die')]
from tools.qwen_static_schedule import mu_calendar as MC  # noqa: E402
from tools.qwen_static_schedule import mu_opcal as O  # noqa: E402
import kvjc3_pc_chain as C3  # noqa: E402


def programme(**env):
    """kv_static_programme loaded under its own environment (its switches are read at import)"""
    old = {k: os.environ.pop(k) for k in list(os.environ) if k.startswith('OT_KV_')}
    os.environ.update(env)
    try:
        s = importlib.util.spec_from_file_location('kvsp_' + '_'.join(env.values() or ['off']), R / 'tools/qwen_kv_die/kv_static_programme.py')
        m = importlib.util.module_from_spec(s)
        s.loader.exec_module(m)
        return m
    finally:
        for k in env:
            os.environ.pop(k, None)
        os.environ.update(old)


ON = dict(OT_KV_PCC_RF4='1', OT_KV_CONTROLLER_CORE='1')
ROW = dict(ctrl_go=11, kgo=251, vgo=1392, attention_issue=631, attention_run=635, writer_start=584, link_start=3,
           expected_quiet=2677, stage_end=8012)
ROWS = [dict(ROW, **{k: ROW[k] + 1627 for k in ROW if k != 'link_start'})] + [dict(ROW) for _ in range(35)]
USER = 36 * 8012 + 1627


def frame(second_go, fetch=None, busy=2436, **kw):
    """user 0 back to back, one token of user 1 whose first calendar starts second_go edges after a calendar of user 0"""
    P = programme(**ON)
    s1 = second_go + ROWS[0]['ctrl_go'] + 8012 - ROWS[0]['ctrl_go']        # behind layer 2 of user 0
    return P.controller_frame_check(ROWS, [[0] * 36, [0] * 36], {0: [0], 1: [s1]}, 2 * USER, busy, fetch=fetch, **kw)


class Lead(unittest.TestCase):
    def test_switch(self):
        self.assertEqual(programme().CTRL_LEAD, 0)
        self.assertEqual(programme().ES_CFG_CTRL_LAT, 92)
        P = programme(**ON)
        self.assertEqual((P.CTRL_LEAD, P.ES_CFG_CTRL_LAT, P.ES_SCALE_GAP), (240, 535, 8))

    def test_refusals(self):
        for env, text in ((dict(OT_KV_CTRL_LEAD='240', OT_KV_CONTROLLER_CORE='1'), 'needs OT_KV_PCC_RF4'),
                          (dict(ON, OT_KV_CTRL_LEAD='192'), 'can cover the first K read'),
                          (dict(OT_KV_PCC_RF4='1'), 'common clock controller')):
            with self.assertRaisesRegex(ValueError, text):
                programme(**env)


class Frame(unittest.TestCase):
    def test_distance(self):
        self.assertEqual(frame(2436)['closest'], 2436)
        with self.assertRaisesRegex(MC.ScheduleError, '2435 edges apart'):
            frame(2435)
        self.assertEqual(frame(8012 - 2436)['closest'], 2436)
        with self.assertRaisesRegex(MC.ScheduleError, '2435 edges apart'):
            frame(8012 - 2435)

    def test_same_edge(self):
        with self.assertRaisesRegex(MC.ScheduleError, 'one edge'):
            frame(0)

    def test_fetch(self):
        # user 1 begins 1638 edges before its first calendar; user 0's window opens 1986 edges after its calendar
        P, at = programme(**ON), dict(fetch=(300, 980), window=1986, age=101)
        room = 3883 - 1638 + 300 - 101 - 1986
        far = 3883 - room + P.STATIC_MIN + P.EMB_SETTLE                     # the smallest distance at which the refresh order is normal again
        f = frame(far, **at)
        self.assertEqual((f['fetch_quiet'], f['fetch_room']), (P.EMB_SETTLE, 1638 + 101 - 980 - 1))     # room: up to the next calendar
        self.assertGreaterEqual(4 * P.EMB_SETTLE, 5 * P.EMB_DISTURBED)
        with self.assertRaisesRegex(MC.ScheduleError, f'user 1: embedding fetch {P.EMB_SETTLE - 1} edges after the last K/V access'):
            frame(far - 1, **at)
        with self.assertRaisesRegex(MC.ScheduleError, 'the refresh order needs'):
            frame(3883 - room, **at)                                        # just inside the write window
        with self.assertRaisesRegex(MC.ScheduleError, 'outside the write window by 1 edges'):
            frame(3883 - room - 1, fetch=(300, 980), window=1986, age=101)
        with self.assertRaisesRegex(MC.ScheduleError, 'outside the write window'):
            frame(3883, fetch=(300, 1800), window=1986, age=101)            # runs into the user's own first calendar

    def test_resource(self):
        off = O.kv_lp_windows(ROWS[0], 0, False, True)
        self.assertNotIn('kv.ctl', off)
        try:
            MC.KV_CTL = dict(busy=2436, fetch=(199, 879))
            self.assertEqual(O.kv_lp_windows(ROWS[0], 5, False, True)['kv.ctl'], [(204, 884), (1643, 4079)])
            self.assertEqual(O.kv_lp_windows(ROWS[1], 5)['kv.ctl'], [(16, 2452)])
            self.assertEqual(O.l0_front_windows({'me': [(61, 1855)]}, 1627), {'me': [(1688, 1855)]})
        finally:
            MC.KV_CTL = None
        self.assertEqual(O.l0_front_windows({'me': [(61, 1855)]}, 1627), {'me': [(61, 1855)]})


class Embedding(unittest.TestCase):
    def test_calendar(self):
        old, new = C3.emb_calendar(92, [0] * 4), C3.emb_calendar(535, [0] * 4, scale_gap=8)
        self.assertEqual(old, C3.emb_calendar(92, [0] * 4, scale_gap=None))
        a = new['pcs']['WS_0']['absolute']
        self.assertEqual(a['RET'] - a['ISS'], C3.MERGE + 535)
        self.assertEqual(a['SRET'] - a['SISS'], C3.MERGE + 535)
        for pc in C3.emb_calendar(535, [83, 25, 72, 16], return_relay=[67, 21, 77, 32], scale_gap=8)['pcs'].values():
            a = pc['absolute']                                  # the pair goes out together, the scale slot waits for the transfer
            self.assertEqual(a['SISS'], a['ISS'] + 8)
            self.assertGreaterEqual(a['SRET'], a['SISS'] + C3.MERGE + 535)
            self.assertGreater(a['SCAP'], a['TRN'])
        self.assertEqual(new['last_word'] - old['last_word'], 535 - 92)     # the latency counts once, not twice
        with self.assertRaises(AssertionError):
            C3.emb_calendar(535, [0] * 4)                                   # one read after the other: no such calendar
        with self.assertRaisesRegex(ValueError, 'scale_gap'):
            C3.emb_calendar(535, [0] * 4, scale_gap=1)


class Core(unittest.TestCase):
    def test_generated(self):
        """the committed cores are the generator's output, ports unchanged"""
        gen = R / 'physical/die_plan/qwen_kvsys/cores/harden/rf_kv4_static_window.py'
        for c in ('qkd_kvs_pcc', 'qkd_kvs_pcc_h_head_p'):
            src, ref = R / f'results/kv_host_regen_1/rtl_rf3/{c}', R / f'results/kv_host_regen_1/rtl_rf4/{c}'
            with tempfile.TemporaryDirectory() as td:
                subprocess.run([sys.executable, str(gen), str(src), td + '/o'], check=True, stdout=subprocess.DEVNULL)
                self.assertEqual(sorted(p.name for p in Path(td, 'o').iterdir()), sorted(p.name for p in ref.iterdir()))
                for p in Path(td, 'o').iterdir():
                    self.assertEqual(p.read_bytes(), (ref / p.name).read_bytes(), p.name)
            self.assertEqual((src / f'{c}.sv').read_bytes(), (ref / f'{c}.sv').read_bytes())

    def test_core_json_names_the_new_files(self):
        """a kit follows the file list of the core json: every core file lies in this core's rtl_rf4 folder (shared macros keep their path)"""
        for c in ('qkd_kvs_pcc', 'qkd_kvs_pcc_h_head_p'):
            d = f'results/kv_host_regen_1/rtl_rf4/{c}'
            files = json.loads((R / d / f'{c}_core.json').read_text())['files']
            self.assertEqual([f for f in files if not (R / f).is_file()], [])
            self.assertEqual([f for f in files if f.startswith('results/') and os.path.dirname(f) != d], [])
            names = {os.path.basename(f) for f in files}
            self.assertLessEqual({'ot_qkd_static_ctrl_pc_emb.sv', 'ot_qkd_static_kv_timing.sv', 'qkd_ctrl_pc_nc.sv'}, names)


class Bench(unittest.TestCase):
    ROW = ('new 0 0 460 150 0 REFRESH refreshes=10 due=10 longest_gap={} overdue_fault_edge=-1{} RES launches=1 kv_reads=512 returned=512 '
           'wrong_data=0 offered=0 writes=0 wrong_or_missing=0 emb_reads=0 emb_returns=0 emb_lat=0 emb_lat_min=0\n')
    CHECK = ' HBMSUM pc=0 edges=9 violations=9 | smallest edges/limit: ACT-RD=24/24 | bad by rule:'

    def rc(self, row):
        with tempfile.TemporaryDirectory() as td:
            f = Path(td, 'r.txt')
            f.write_text(row)
            r = subprocess.run([sys.executable, str(R / 'rtl/test/qwen_static_kv/kv_window/eval_kv_window.py'), str(f), '0'],
                               capture_output=True, text=True)
            return r.returncode, r.stdout + r.stderr

    def test_refresh_gap_limit(self):
        """the bench evaluation refuses a bank that goes more than twice its average refresh interval (9,216 edges)"""
        self.assertEqual(self.rc(self.ROW.format(9216, self.CHECK))[0], 0)
        self.assertEqual(self.rc(self.ROW.format(9217, self.CHECK))[0], 1)

    def test_command_rules(self):
        """a broken bank timing rule and a run without the command check are bad; reads at 833 ps are only counted (9.6 Gb/s, open condition)"""
        self.assertEqual(self.rc(self.ROW.format(1, self.CHECK + ' ACT-RD=1'))[0], 1)
        self.assertEqual(self.rc(self.ROW.format(1, ''))[0], 1)
        rc, out = self.rc(self.ROW.format(1, self.CHECK + ' COL-COL_any=448'))
        self.assertEqual(rc, 0, out)
        self.assertIn('9.6 Gb/s per pin): 448', out)

    def test_checker_self_test(self):
        """hbm_cmd_chk: every distance passes at its limit and is reported one edge below"""
        v = os.environ.get('VERILATOR') or shutil.which('verilator') or os.path.expanduser('~/.local/opentallas-tools/verilator-5.050/bin/verilator')
        if not os.path.exists(v):
            self.skipTest('no verilator')
        d = R / 'rtl/test/qwen_static_kv/kv_window'
        with tempfile.TemporaryDirectory() as td:
            b = subprocess.run([v, '--binary', '--timing', '-j', '4', '-Wno-fatal', '-Wno-lint', '-Wno-style', '--top-module', 'tb_chk', '--Mdir', td,
                                '-o', 'tb', str(d / 'tb_hbm_cmd_chk.sv'), str(d / 'hbm_cmd_chk.sv')], capture_output=True, text=True,
                               env=dict(os.environ, OBJCACHE=''))
            self.assertEqual(b.returncode, 0, b.stderr[-800:])
            o = subprocess.run([td + '/tb'], capture_output=True, text=True).stdout
        self.assertIn('PASS self test', o, o[-500:])


if __name__ == '__main__':
    unittest.main()
