"""SVC-ARCH N17: price_xs4_rdq.py (static price of the x-buffer read stage) and its committed record."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("price_xs4_rdq", HERE / "price_xs4_rdq.py"); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)

DAG = dict(nodes=[dict(id='L0.attn.wq_b', cls='field', critical=True), dict(id='L0.ffn.down', cls='field', critical=True),
                  dict(id='L1.ffn.down', cls='field', critical=True), dict(id='L1.ffn.router', cls='field', critical=False),
                  dict(id='L1.ffn.combine', cls='coll', critical=True), dict(id='eng.dot', cls='field', critical=True)])
COMP = dict(clock_hz=1.2e9, workloads=dict(ar=dict(T_cycles=1000.0, tok_s=100.0, per_accepted_cycles=None)))


def test_count_takes_only_critical_field_nodes():
    c = M.count(DAG, 2)
    assert c['field_nodes'] == 4 and c['edges'] == 8 and c['per_layer_max'] == 4 and c['layers'] == 2


def test_price_scales_rate_with_the_period():
    r = M.price(2, dict(ar=DAG), COMP)['workloads']['ar']
    assert r['T_after'] == 1008.0 and abs(r['tok_s_after'] - 100.0 * 1000 / 1008) < 0.01
    assert r['sensitivity_with_wreg_edges'] == 12


def test_committed_record_is_current():
    assert M.main(['--check']) == 0
    ed = json.loads((M.OUT / 'edge_deltas_xs4_rdq.json').read_text())
    assert ed['per_stage_edges'] == 18 and ed['T_delta_edges'] == dict(ar=580, mtp=624)
