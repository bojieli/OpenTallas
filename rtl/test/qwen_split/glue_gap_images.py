"""glue_gap_images.py gen SPACING TAIL GAP_EXT MODE OUT | cmp OUT     images and check for run_glue_gap.sh
gen: token calendar with 36 layers SPACING clocks apart and TAIL clocks from the last start to the token end, plus the sequencer ROM of the same image.
MODE none | fill (repeat the level entry inside long gaps) | wrap (red control: the gap is cut to the field, as a compiler without a limit would)"""
import json, os, re, sys

R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../..')
sys.path.insert(0, R + '/tools/qwen_split')
import sys_face_image as I  # noqa: E402

if sys.argv[1] == 'gen':
    sp, tail, gx, mode, out = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5], sys.argv[6]
    s = open(R + '/rtl/qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh').read()
    iv = lambda n: int(re.search(n + r"\s*=\s*(?:32'h)?([0-9a-f]+)", s)[1], 16 if 'SEG' in n else 10)  # noqa: E731
    img = lambda n: [int(re.search(r"D2D_CAL_%s_IMG = \d+'h([0-9a-f]+)" % n, s)[1], 16) >> 32 * i & 0xffffffff for i in range(32)]  # noqa: E731
    c0, l0, emb = I.GO_OFS, 1627, 1358
    st = [0] + [l0 + sp * i for i in range(1, 36)]
    period, first = st[-1] + tail, iv('D2D_FIRST_TOKEN')
    T = sorted([(c0, 5, 128), (c0 + emb, 0, 0), (c0 + l0, 0, 65), (c0 + l0 + 2, 1, 3)] + [(c0 + st[i], 0, (i + 1) | 64) for i in range(1, 36)] +
               [(period - 40, 0, 37 | 256), (period, 1, 4)])
    if mode == 'fill':
        ev, prev = [], 0
        for e in T:
            while e[0] - prev > 16383:
                prev += 16000; ev.append((prev, 1, 3))
            ev.append(e); prev = e[0]
        T = ev
    if mode == 'wrap':
        real = I.entry
        I.entry = lambda dt, *a: real(dt & 0x3fff or 1, *a)
    try:
        ent = I.compile_cal('T', T, gx)
    except ValueError as e:
        sys.exit(f'REFUSED {e}')
    print(f'spacing {sp} tail {tail}: entries {len(ent)} of 64, period {period}, last start {st[-1]}')
    open(out + '.t.hex', 'w').write('\n'.join('%08x' % e for e in ent + [0] * (64 - len(ent))) + '\n')
    rx, tx = img('C_RX'), img('C_TX')
    g = lambda n: iv('D2D_CAL_C_' + n)  # noqa: E731
    rows = [rx[i] << 32 | tx[i] for i in range(32)] + [st[2 * k + 1] << 32 | st[2 * k] for k in range(18)]
    rows += [g('TX_SEG1') << 32 | period, g('TX_SEG2') << 32 | g('RX_SEG1'), iv('D2D_ADM_OFS') << 32 | g('RX_SEG2'), first << 32 | iv('D2D_ADM_LEN')]
    open(out + '.rom.hex', 'w').write('\n'.join('%016x' % r for r in rows + [0] * (64 - len(rows))) + '\n')
    json.dump(dict(ev=T, period=period), open(out + '.json', 'w'))
    open(out + '.args', 'w').write(f'+first={first - c0} +tokens=3 +maxc={3 * period + 5000}\n')
else:
    out = sys.argv[2]
    j, go, ev = json.load(open(out + '.json')), [], []
    for l in open(out + '.log'):
        w = l.split(); (go if w[0] == 'G' else ev).append(tuple(map(int, w[1:])))
    go = [x[0] for x in go]
    exp = [(c, p, a) for c, p, a in j['ev']]
    ok = len(go) == 4 and {b - a for a, b in zip(go, go[1:])} == {j['period']}
    lat = set()
    for t0, t1 in zip(go, go[1:]):
        got = [(c - t0, p, a) for c, p, a in ev if t0 < c <= t1]
        ok = ok and [x[1:] for x in got] == [x[1:] for x in exp]
        lat |= {x[0] - y[0] for x, y in zip(got, exp)}
    print('events', 'SAME' if ok and len(lat) == 1 else 'DIFFER', 'tokens', len(go) - 1)
    sys.exit(0 if ok and len(lat) == 1 else 1)
