import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import rows_kv_pvsrcnode as R  # noqa: E402


def _plan():
    src = [dict(name="ft39_i", node="rst_n_t250", tap=250), dict(name="ft1_i", node="rst_n_t4", tap=4)]
    tree = dict(relays=[dict(q="rst_n_t4"), dict(q="rst_n_t43")])
    return dict(partition_types=dict(a=dict(clock=dict(landing_contract=dict(collector_tree=tree, collector_local_sources=src)))))


def _side(node):
    return dict(collector=dict(types=dict(a=dict(local_sources=[dict(name="ft39_i", node=node), dict(name="ft1_i", node="rst_n_t43")]))))


def test_only_the_unmodeled_source_takes_the_bind_node():
    plan, moved = R.apply(_plan(), _side("rst_n_t43"))
    src = plan["partition_types"]["a"]["clock"]["landing_contract"]["collector_local_sources"]
    assert [(m["source"], m["was"], m["to"]) for m in moved] == [("ft39_i", "rst_n_t250", "rst_n_t43")]
    assert (src[0]["node"], src[0]["tap"], src[1]["node"]) == ("rst_n_t43", 43, "rst_n_t4")


def test_fails_when_the_bind_node_is_not_in_the_tree():
    with pytest.raises(ValueError):
        R.apply(_plan(), _side("rst_n_t9"))
