"""shannon_late.py: same function as the input on random generic netlists, and the late input ends one mux from every split flop."""
import copy, importlib.util, itertools, random
from pathlib import Path


def load(n):
    s = importlib.util.spec_from_file_location(n, Path(__file__).with_name(f'{n}.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


S = load('shannon_late'); D = S.D
TYPES = ['$_AND_', '$_OR_', '$_XOR_', '$_XNOR_', '$_NOT_', '$_MUX_', '$_NAND_', '$_NOR_', '$_ANDNOT_', '$_ORNOT_']
F = {'$_AND_': lambda a, b: a & b, '$_OR_': lambda a, b: a | b, '$_XOR_': lambda a, b: a ^ b, '$_XNOR_': lambda a, b: 1 ^ a ^ b,
     '$_NAND_': lambda a, b: 1 ^ (a & b), '$_NOR_': lambda a, b: 1 ^ (a | b), '$_ANDNOT_': lambda a, b: a & (1 ^ b),
     '$_ORNOT_': lambda a, b: a | (1 ^ b)}
LATE = 3


def cell(t, y, **pins):
    return {'type': t, 'connections': {**{k: [v] for k, v in pins.items()}, 'Y': [y]},
            'port_directions': {**{k: 'input' for k in pins}, 'Y': 'output'}}


def rand_module(rng, n_in=7, n_gate=50):
    ins = list(range(2, 2 + n_in)); bits = list(ins); cells = {}
    for k in range(n_gate):
        y = 100 + k; t = rng.choice(TYPES)
        pick = lambda: rng.choice(bits[-4:] if rng.random() < 0.7 else bits)
        if t == '$_NOT_': cells[f'g{k}'] = cell(t, y, A=pick())
        elif t == '$_MUX_': cells[f'g{k}'] = cell(t, y, A=pick(), B=pick(), S=pick())
        else: cells[f'g{k}'] = cell(t, y, A=pick(), B=pick())
        bits.append(y)
    outs = bits[-4:]
    for j, o in enumerate(outs):
        cells[f'ff{j}'] = {'type': '$_DFF_P_', 'connections': {'C': [2], 'D': [o], 'Q': [500 + j]},
                           'port_directions': {'C': 'input', 'D': 'input', 'Q': 'output'}}
    return {'ports': {'i': {'direction': 'input', 'bits': ins}, 'o': {'direction': 'output', 'bits': [500 + j for j in range(4)]}},
            'cells': cells, 'netnames': {}}, ins


def d_values(m, vec, ins):
    val = dict(zip(ins, vec)); drv = {c['connections']['Y'][0]: c for c in m['cells'].values() if not D.is_ff(c)}

    def v(b):
        if b in ('0', '1'): return int(b)
        if b not in val:
            c = drv[b]; x = c['connections']; t = c['type']
            if t == '$_NOT_': val[b] = 1 ^ v(x['A'][0])
            elif t == '$_MUX_': val[b] = v(x['B'][0]) if v(x['S'][0]) else v(x['A'][0])
            else: val[b] = F[t](v(x['A'][0]), v(x['B'][0]))
        return val[b]
    return [v(c['connections']['D'][0]) for c in m['cells'].values() if D.is_ff(c)]


def test_split_keeps_function():
    rng = random.Random(11); split = 0
    for _ in range(60):
        m, ins = rand_module(rng); ref = copy.deepcopy(m)
        split += S.shannon(m, {LATE}, min_depth=1)
        for vec in itertools.product((0, 1), repeat=7):
            assert d_values(ref, vec, ins) == d_values(m, vec, ins)
    assert split > 20


def test_late_input_is_one_mux_from_every_split_flop():
    rng = random.Random(3)
    for _ in range(30):
        m, ins = rand_module(rng)
        S.shannon(m, {LATE}, min_depth=1)
        net = D.Net(m)
        for c in m['cells'].values():
            if D.is_ff(c) and isinstance(c['connections']['D'][0], int):
                d = c['connections']['D'][0]; n = net.drv.get(d)
                if n and net.cells[n]['type'] == '$_MUX_' and n.startswith('shannon_'):
                    assert net.cells[n]['connections']['S'] == [LATE]
