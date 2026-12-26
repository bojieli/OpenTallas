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


if __name__ == '__main__':
    unittest.main()
