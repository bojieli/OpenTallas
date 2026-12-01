"""P-TERMINATED-HOST-STILL-PROBED 11-29: a queued view-pack whose odb sits on a terminated host is never launched through ot-run (it blocked 24+ min on the dead host's SSH probe)."""
import importlib.util, json, os, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import auto_export as A


def test_pending_skips_terminated_build_hosts(tmp_path):
    def job(node, host):
        return dict(node=node, host=host, odb='/x/%s.odb' % node, sha=node, label='%s:/x/%s.odb' % (host, node))
    with open(tmp_path / 'viewpack_queue.jsonl', 'w') as f:
        for j in (job('a', 'epyc12'), job('b', 'epyc11'), job('c', 'epyc13'), job('d', 'epyc8')):
            f.write(json.dumps(j) + '\n')
    assert sorted(j['node'] for j in A.view_pack_pending(str(tmp_path))) == ['c', 'd']
