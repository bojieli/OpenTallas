#!/usr/bin/env python3
"""portfix178/sources.json must describe the files beside it: each entry's sha256 is the hash of its assembly_path file,
and every .sv in the directory has one entry. A source event that edits a copy updates its entry in the same change."""
import hashlib
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
D = Path(__file__).resolve().parent / 'source_modules' / 'portfix178'


def entries():
    return json.loads((D / 'sources.json').read_text())['sources']


class SourcesHashes(unittest.TestCase):
    def test_sha256_matches_file(self):
        bad = []
        for e in entries():
            f = ROOT / e['assembly_path']
            have = hashlib.sha256(f.read_bytes()).hexdigest() if f.is_file() else 'missing'
            if have != e['sha256']:
                bad.append(f"{e['assembly_path']}: listed {e['sha256'][:12]} file {have[:12]}")
        self.assertEqual(bad, [], f'{len(bad)} entries disagree with their file')

    def test_every_sv_listed_once(self):
        listed = sorted(e['assembly_path'] for e in entries())
        self.assertEqual(listed, sorted(f.relative_to(ROOT).as_posix() for f in D.glob('*.sv')))


if __name__ == '__main__':
    unittest.main()
