"""plain_seam_split asks for a receiver type's window shift once, not once per plain bus (12-01: each ask re-ran the type's tap grid and
column kit generation passed the publish gate's per-type timeout)."""
import sys
from pathlib import Path
from types import SimpleNamespace

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_phys as G  # noqa: E402
import landing_contract as LC  # noqa: E402


def test_window_shift_once_per_receiver(monkeypatch):
    calls = []
    monkeypatch.setattr(G, 'tap_window_io_shift', lambda P, tn=None: calls.append(tn) or (-30.0, 20.0))
    monkeypatch.setattr(G, 'ft_hop_in_share', lambda P: 0.5)
    monkeypatch.setattr(LC, 'ring_input_ports', lambda P, tn: [])
    slots = [{'name': f'p{i}'} for i in range(3)]
    ports = {f'c{i}': dict(src=dict(part='s', bus=f'p{i}_o'), dst=dict(part=r, bus=f'p{i}_i')) for i in range(3) for r in ('a',)}
    ports.update({f'd{i}': dict(src=dict(part='s', bus=f'p{i}_o'), dst=dict(part='b', bus=f'p{i}_i')) for i in range(3)})
    P = SimpleNamespace(clock={'plain_seam_split': {'rx_in_max_ps': 100}}, die={'period_ps': 833},
                        types={t: dict(ft_slots=slots) for t in 'sab'}, ports=ports, parts={p: dict(type=p) for p in 'sab'})
    got = G.plain_seam_split(P)
    assert sorted(calls) == ['a', 'b']
    assert got['in'] == {t: {f'p{i}_i': 130.0 for i in range(3)} for t in 'ab'}
    assert got['out'] == {'s': {f'p{i}_o': 703.0 for i in range(3)}}
