"""Archived view recovery keeps each prior manifest and the visible latest view."""
import json
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).parent))
import design_export as exporter


def test_archive_publish_preserves_existing_history(tmp_path):
    def write_json(path, data):
        path.write_text(json.dumps(data))

    layout = SimpleNamespace(write_json=write_json)
    history = ['view-' + str(i) for i in range(exporter.HISTORY)]
    old = {'element': 's81.t.example', 'job': history[0], 'made': 'old', 'contents': 'original'}
    for job in history:
        write_json(tmp_path / (job + '.json'), dict(old, job=job))
    write_json(tmp_path / 'index.json', dict(latest=history[0], history=history, updated='old'))
    before = {p: p.read_bytes() for p in tmp_path.glob('view-*.json')}
    recovered = dict(old, job='archive-exact', made='new')
    exporter.write_view_manifest(layout, tmp_path, recovered, preserve_existing=True)
    index_path = tmp_path / 'index.json'
    index = json.loads(index_path.read_text())
    assert index['latest'] == history[0]
    assert index['updated'] == 'old'
    assert index['history'] == [history[0], 'archive-exact', *history[1:]]
    assert {p: p.read_bytes() for p in before} == before
    p = tmp_path / 'archive-exact.json'
    exact = p.read_bytes()
    exporter.write_view_manifest(layout, tmp_path, dict(recovered, contents='retry'), preserve_existing=True)
    assert p.read_bytes() == exact
