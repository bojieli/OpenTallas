"""The QC token path of the link calendar is an input with its released sha (kv_static_programme.link_token_path)."""
import gzip
import hashlib
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

os.environ.setdefault('OT_KV_HUB_UNBOUND', '1')
os.environ.setdefault('OT_KV_HUB_BOOT_VALUES', 'none')
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kv_static_programme as C  # noqa: E402

BODY = json.dumps(dict(total=1)).encode()


class TokenPath(unittest.TestCase):
    def setUp(self):
        clean = mock.patch.dict(os.environ, {k: v for k, v in os.environ.items() if not k.startswith('D2D_TOKEN_PATH')}, clear=True)
        clean.start()                        # the caller's own token path must not reach the tests of the default
        self.addCleanup(clean.stop)
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        self.gz, self.js = Path(td.name) / 'p.json.gz', Path(td.name) / 'p.json'
        self.gz.write_bytes(gzip.compress(BODY))
        self.js.write_bytes(BODY)

    def read(self, path=None, sha=None):
        env = {k: v for k, v in os.environ.items() if not k.startswith('D2D_TOKEN_PATH')}
        env.update({k: str(v) for k, v in (('D2D_TOKEN_PATH', path), ('D2D_TOKEN_PATH_SHA256', sha)) if v})
        with mock.patch.dict(os.environ, env, clear=True):
            return C.link_token_path()

    def test_released_file_both_forms(self):
        for f in (self.gz, self.js):
            sha = hashlib.sha256(f.read_bytes()).hexdigest()
            self.assertEqual(self.read(f, sha), (BODY, dict(path=str(f), sha256=sha, released=True)))

    def test_other_sha_stops(self):
        with self.assertRaisesRegex(ValueError, 'released is ' + 'a' * 64):
            self.read(self.gz, 'a' * 64)

    def test_one_of_the_two_stops(self):
        for kw in (dict(path=self.gz), dict(sha='a' * 64)):
            with self.assertRaisesRegex(ValueError, 'go together'):
                self.read(**kw)

    def test_default_is_the_old_estimate_and_not_released(self):
        data, rec = self.read()
        self.assertEqual((rec['path'], rec['released']), (C.LINK_TOKEN_PATH, False))
        self.assertEqual(json.loads(data)['schema'], 'opentallas.token_path.v1')

    def test_a_final_image_needs_the_released_file(self):
        with mock.patch.dict(os.environ, dict(OT_KV_FINAL_IMAGE='1', OT_KV_TOKEN_PERIOD='')):
            with self.assertRaisesRegex(ValueError, 'needs OT_KV_TOKEN_PERIOD'):
                self.read(self.gz, hashlib.sha256(self.gz.read_bytes()).hexdigest())
        with mock.patch.dict(os.environ, dict(OT_KV_FINAL_IMAGE='1', OT_KV_TOKEN_PERIOD='1')):
            with self.assertRaisesRegex(ValueError, 'final image'):
                self.read()
            self.assertTrue(self.read(self.gz, hashlib.sha256(self.gz.read_bytes()).hexdigest())[1]['released'])

    def test_other_layer_times_give_another_calendar(self):
        d = json.loads(gzip.decompress((C.ROOT / C.LINK_TOKEN_PATH).read_bytes()))
        n = next(x for x in d['nodes'] if x['id'] == 'L1.gate_up')
        n['cycles'] += 100
        for g in (x for x in d['nodes'] + d['groups'] if x['start'] >= n['start'] and x is not n):
            g['start'] += 100
            if 'end' in g:
                g['end'] += 100
        self.js.write_text(json.dumps(d))
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            ref = C.link_calendar(a)
            with mock.patch.dict(os.environ, dict(D2D_TOKEN_PATH=str(self.js), D2D_TOKEN_PATH_SHA256=hashlib.sha256(self.js.read_bytes()).hexdigest())):
                got = C.link_calendar(b)
        self.assertNotEqual([x['start'] for x in ref['program']['layers']], [x['start'] for x in got['program']['layers']])

    def test_the_link_calendar_reads_it(self):
        """same content under another name: same calendar, other record"""
        old = gzip.decompress((C.ROOT / C.LINK_TOKEN_PATH).read_bytes())
        self.js.write_bytes(old)
        sha = hashlib.sha256(old).hexdigest()
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            ref = C.link_calendar(a)
            with mock.patch.dict(os.environ, dict(D2D_TOKEN_PATH=str(self.js), D2D_TOKEN_PATH_SHA256=sha)):
                got = C.link_calendar(b)
        self.assertEqual((ref.pop('token_path_input')['released'], got.pop('token_path_input')['released']), (False, True))
        for c in (ref, got):
            c['program'].pop('source')             # the work folder's name
        self.assertEqual(ref['program'], got['program'])
        self.assertEqual(ref['messages'], got['messages'])


class FramePeriod(unittest.TestCase):
    """the multi-user frame idles up to the pair's given token period, as the link calendar does"""
    def setUp(self):
        sys.path.insert(0, str(C.ROOT))
        from tools.qwen_static_schedule import mu_calendar
        self.M = mu_calendar

    def test_without_a_period_only_the_beat_cycle(self):
        self.assertEqual((self.M.kv_token_pad(604047, 1), self.M.kv_token_pad(1000, 768)), (0, 536))

    def test_up_to_the_period(self):
        self.assertEqual((self.M.kv_token_pad(604047, 1, 604951), self.M.kv_token_pad(307767, 1, 307767)), (904, 0))

    def test_too_short_or_off_the_beat_stops(self):
        for a in ((604047, 1, 604046), (1000, 768, 1537)):
            with self.assertRaises(self.M.ScheduleError):
                self.M.kv_token_pad(*a)


class OnePeriod(unittest.TestCase):
    """one planted difference in each place must stop"""
    def setUp(self):
        sys.path.insert(0, str(C.ROOT))
        self.prog = dict(token_period=720000, layers=[dict(start=1000 + 20000 * i) for i in range(36)])
        self.frame = dict(T=720000, F=5, H=3600000)

    def image(self, period=720000, move=0):
        v = sum((x['start'] + (move if i == 7 else 0)) << (20 * i) for i, x in enumerate(self.prog['layers']) if i)    # entry 0 is 0
        return f"localparam integer D2D_TOKEN_PERIOD = {period};\nlocalparam [719:0] D2D_CAL_START = 720'h{v:x};\n"

    def test_all_equal(self):
        self.assertEqual(C.one_period(self.prog, self.frame, self.image())['multi_user_frame'], 720000)
        self.assertNotIn('multi_user_frame', C.one_period(self.prog, None, self.image()))

    def test_planted_differences(self):
        for text, a in (('multi_user_frame 719096', (dict(self.frame, T=719096, H=5 * 719096), self.image())),
                        ('multi_user_frame_H_by_F', (dict(self.frame, H=3600001), self.image())),
                        ('pair_image 719999', (self.frame, self.image(period=719999))),
                        (r'layer starts differ in 1 layers, first \[8\]', (self.frame, self.image(move=1)))):
            with self.assertRaisesRegex(ValueError, text):
                C.one_period(self.prog, *a)


class FinalCheck(unittest.TestCase):
    """the report of a compile with one step left out is not a final image"""
    def report(self, **link):
        T = 604951
        one = dict(link_calendar=T, pair_image=T, multi_user_frame=T, multi_user_frame_H_by_F=float(T), layer_starts_equal=True)
        return dict(mu_frame=dict(T=T), link=dict(dict(token_path=dict(released=True), token_period=T, one_period=one, attention_run_layer1=3445,
                                                       group_start_run=3445), **link))

    def test_good(self):
        self.assertEqual(C.final_check(self.report(), 604951), [])

    def test_left_out_steps(self):
        for text, kw in (('group starts stand on attention run 639', dict(group_start_run=639)),            # rebase left out
                         ('group starts stand on attention run 3444', dict(group_start_run=3444)),          # rebase without START_LEAD
                         ('group starts stand on attention run None', dict(group_start_run=None)),
                         ('one_period.pair_image None', dict(one_period=None)),                             # one_period not called
                         ('not the released file', dict(token_path=dict(released=False)))):
            self.assertRegex('; '.join(C.final_check(self.report(**kw), 604951)), text)
        self.assertRegex('; '.join(C.final_check(dict(self.report(), mu_frame=dict(T=604047)), 604951)), 'mu_frame.T 604047')   # frame not padded
        self.assertEqual(len(C.final_check(self.report(), 604952)), 6)
        self.assertTrue(C.final_check({}, 604951))

    def main(self, *argv, **env):
        clean = {k: v for k, v in os.environ.items() if k not in ('OT_KV_TOKEN_PERIOD', 'OT_KV_FINAL_IMAGE')}
        with mock.patch.dict(os.environ, dict(clean, **env), clear=True), mock.patch('sys.argv', ['x', *argv]), mock.patch('builtins.print'):
            C.main()

    def test_command(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'report.json'
            p.write_text(json.dumps(self.report()))
            self.main('--final-check', str(p), OT_KV_TOKEN_PERIOD='604951')
            with self.assertRaisesRegex(ValueError, 'FINAL_CHECK FAIL'):
                self.main('--final-check', str(p), OT_KV_TOKEN_PERIOD='604952')
            with self.assertRaisesRegex(ValueError, 'needs OT_KV_TOKEN_PERIOD'):
                self.main('--final-check', str(p))
            with self.assertRaises(SystemExit), mock.patch('sys.stderr'):
                self.main()                              # neither --out nor --final-check


if __name__ == '__main__':
    unittest.main()
