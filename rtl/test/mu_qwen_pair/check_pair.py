#!/usr/bin/env python3
"""KV-COSIM-P checker: for every KV attention op (user, token, layer) of a tb_mu_pair log, is it served on the compute
die?  Compiled windows: the attention command of (user, stage) decoded from the record's compute ROMs
(mu_kv_link_check.decode_calendar); layer start S = that edge - the attention command's segment offset (607).  Served =
exactly at the offsets calibrated on user 0 (token 0, L0 and L1): the face's 32-beat q_slot run, 4 kv_word_slots,
visibility_slot, complete_slot AND a D2D sequencer cal_start of the layer.  Each face event can serve one op (user 0
claims first).  KV ops = attention_issue pulses of the KV control DUT, paired with the compiled op by (user, stage) in
time order.    check_pair.py --log RUN.log [--calib NOMINAL.json] [--out OUT.json] [--frames 2]"""
import argparse, hashlib, json, sys
from collections import Counter, defaultdict
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
from qwen_static_schedule import mu_kv_link_check as L   # noqa: E402
REC = ROOT / 'results/rtl/kv_img_mu833_1203_f5link'
H, T = 1467195, 293439


def set_record(rec):
    """run mode rec: record directory and its frame (link_check.json) instead of the 2026-12-03 constants"""
    global REC, H, T
    REC = Path(rec).resolve()
    j = json.loads((REC / 'link_check.json').read_text())
    H, T = j['H'], j['T']


def audit(man):
    """-> list of override findings of a rec-mode manifest; empty = nothing overrides the bound constants"""
    sys.path.insert(0, str(ROOT / 'tools/mem_compiler'))
    import kv_dcal_profile
    import rom_gen
    from qwen_static_schedule.xdie_period_check import parse_image

    out = list(man.get('overrides', []))
    if man.get('mode') != 'rec': out.append('not a rec-mode run')
    for x in man['inputs'] + man['sources']:
        p = ROOT / x['path']
        if not x['committed']: out.append('input not a committed, clean repository file: ' + x['path'])
        elif hashlib.sha256(p.read_bytes()).hexdigest() != x['sha256']: out.append('input changed since the run: ' + x['path'])
    image = (ROOT / man['record'] / 'd2d_cal_image.svh').read_text()
    if parse_image((ROOT / man['compute_include']['path']).read_text()) != parse_image(image):
        out.append('compute sequencer constants differ from the pair record')
    # Check the ROM actually passed to Verilator, including every START word.
    # The adjacent profile JSON describes an intended personalisation.
    expected = kv_dcal_profile.pack_profile(kv_dcal_profile.extract_sv(image))
    rows = [int(word, 16) for word in (ROOT / man['kv_rom']['path']).read_text().split()]
    spec = rom_gen.RomSpec(kv_dcal_profile.NAME, 64, 32, 2)
    if len(rows) != spec.rows or any(row < 0 or row.bit_length() > spec.cols for row in rows):
        out.append('KV profile via map has invalid dimensions')
    else:
        actual = rom_gen.read_back(spec, rows)
        changed = [i for i, (a, b) in enumerate(zip(actual, expected)) if a != b]
        if changed:
            out.append(f'KV profile ROM words differ from the pair record at addresses {changed}')

    params = parse_image(image)
    tx, rx = (params['D2D_CAL_K_' + side + '_IMG'] for side in ('TX', 'RX'))
    words = [(bits >> (32 * i)) & 0xffffffff for i in range(32) for bits in (tx, rx)]
    words.extend(params['D2D_CAL_K_' + side + '_SEG2'] for side in ('TX', 'RX'))
    target = ROOT / man['kv_record'] / 'target11.hex'
    if [int(word, 16) for word in target.read_text().split()] != words:
        out.append('KV target 11 boot words differ from the compute pair record')
    if man['verilator_G'] != dict(NU=4, OPSEG=1): out.append('verilator -G beyond NU 4 OPSEG 1')
    if man['defines'] != ['+define+MU_PAIR_KBOUND', '+define+MU_PAIR_LINK']:
        out.append('unexpected define set (rec mode needs the linked vehicle)')
    if any(not p.startswith('+T11=') for p in man['plusargs']): out.append('extra plusarg: ' + ' '.join(man['plusargs']))
    if man['face_T_end'] is not None and man['face_T_end'] != man['compute_include']['D2D_TOKEN_PERIOD']:
        out.append('face T END differs from the committed include period')
    return out


def first_fault(ev):
    """earliest fault edge over face / ctlm calendar / ctlm op / KV-end tile, with the raw log fields"""
    c = []
    for x in ev['FF']:
        if set(x[1]) != {'0'}: c.append((x[0], 'face fault bits (boot prog cal emb prov rp head_tx head_mux armed go mu_hc obs cs face)', x[1])); break
    for x in ev['CALF'][:1]: c.append((x[0], 'ctlm u_cal fault_code', x[1]))
    for x in ev['OPF']:
        if x[1] != '0' or x[2] != '0000': c.append((x[0], 'ctlm op_fault / leaf l_fcode', x[1] + ' ' + x[2])); break
    for x in ev['KSEQF'][:1]: c.append((x[0], 'KV-end sequencer fault', ''))
    for x in ev['LF']: c.append((x[0], ('compute' if x[1] == 'C' else 'KV') + ' D2D master fault', ' '.join(x[2:])))
    for x in ev['LTAG'][:1]: c.append((x[0], 'D2D consumer: frame differs from the receiver compiled port / kind / beat', x[1]))
    return sorted(c)


CAL_REF_RECORD = ROOT / 'results/rtl/kv_img_mu833_1203_f5link'   # record the committed reference offsets were taken on


def adjust_calib(cal):
    """Move the expected slots only when the committed record says they moved."""
    from qwen_split.qc_prog_roms import l_pattern

    def slots(record):
        pair = json.loads((record / 'link/pair_calendar.json').read_text())
        starts = {'L0': (1, pair['program']['layers'][0]['start']), 'L': (0, 0)}
        kvw = {}
        for name, (segment, start) in starts.items():
            pattern = l_pattern(pair['messages'], segment, start, pair['die_stages'], 8)
            words = sorted((cycle, arg & 3) for cycle, kind, arg in pattern if kind == 3)
            if not words or words != [(words[0][0] + bit, bit) for bit in range(4)]:
                raise ValueError(f'{name}: malformed compiled KVSLOT group: {words}')
            kvw[name] = words[0][0]
        visible = json.loads((record / 'link_check.json').read_text())['result_visible']
        return kvw, visible

    old_kvw, old_visible = slots(CAL_REF_RECORD)
    new_kvw, visible = slots(REC)
    dvis = visible - old_visible
    adjusted = {}
    for kind, offsets in cal.items():
        if offsets['kvw'] != old_kvw[kind]:
            raise ValueError(f'{kind}: baseline calibration disagrees with the committed KVSLOT')
        adjusted[kind] = dict(offsets, kvw=new_kvw[kind], vis=offsets['vis'] + dvis, cpl=offsets['cpl'] + dvis)
    return adjusted, dvis


def link_result(man, ev, tokens=10):
    """the die-to-die link verdict: no master fault, no consumer mismatch, every launched frame received and checked (bar the
    frames in flight at the end), and at least `tokens` complete token runs of the compute record's calendar carried"""
    if not man.get('link'): return dict(present=False, ok=False, why=['no D2D link in the vehicle'])
    if not ev['LSUM']: return dict(present=True, ok=False, why=['no link summary in the log'])
    s = ev['LSUM'][0]
    n = dict(zip('c_sent k_sent c_got k_got c_chk k_chk c_bad k_bad c_inflight k_inflight k_status epb'.split(), map(int, s[1:13])))
    cal = json.loads((REC / 'link/pair_calendar.json').read_text())
    per = {d: sum((35 if m.get('seg', 0) == 0 else 1) for m in cal['messages'] if m['src'] == d and m.get('seg', 0) in (0, 1))
           for d in 'CK'}
    why = []
    if ev['LF']: why.append('D2D master fault')
    if n['c_bad'] or n['k_bad']: why.append('consumer mismatch')
    if n['c_sent'] - n['k_got'] > n['c_inflight'] or n['k_got'] > n['c_sent']: why.append('compute frames lost')
    if n['k_sent'] - n['c_got'] > n['k_inflight'] or n['c_got'] > n['k_sent']: why.append('KV frames lost')
    if n['c_chk'] != n['c_got']: why.append('compute RX frames not all checked')
    if n['k_chk'] + n['k_status'] != n['k_got']: why.append('KV RX frames not all checked')
    if n['k_got'] < tokens * per['C'] or n['c_got'] < tokens * per['K']: why.append(f'fewer than {tokens} token runs of frames')
    mc = [c for c, d in ev['MCS'] if d == 'C']; mk = [c for c, d in ev['MCS'] if d == 'K']
    anchor = sorted(Counter(k - c for c, k in zip(mc, mk)).items())
    return dict(present=True, ok=not why, why=why, **n, frames_per_token=per, txdp_c=s[13], txdp_k=s[14],
                kv_minus_compute_master_cal_start=anchor, master_faults=ev['LF'][:2], first_mismatch=ev['LTAG'][:1])


def control_witness(man, ev):
    """a face-period CONTROL run: the first edge at which the face T calendar and the sequencer disagree, and the face's
    first fault edge / bits"""
    if man.get('face_T_end') is None: return None
    seq_p = man['compute_include']['D2D_TOKEN_PERIOD']; face_p = man['face_T_end']
    if face_p == seq_p: return None
    tok = [c for c, lay in ev['SCS'] if lay == '0']
    first = tok[0] + min(seq_p, face_p) if tok else None
    ff = next(((c, b) for c, b in ev['FF'] if set(b) != {'0'}), None)
    names = 'boot prog cal emb prov_q rp head_tx head_mux armed go mu_hc obs_q cs face'.split()
    mismatch = 'sequencer start with no T flag' if seq_p < face_p else 'T flag with no sequencer start'
    return dict(face_T_end=face_p, sequencer_period=seq_p, first_token_seq_start=tok[0] if tok else None,
                first_mismatch_edge=first, mismatch_is=mismatch if tok else 'first sequencer token start missing',
                sequencer_token_starts=tok[:3], face_token_starts=[c for c, in ev['TGO']][:3],
                face_fault_edge=ff[0] if ff else None, face_fault_bits=[n for n, b in zip(names, ff[1]) if b == '1'] if ff else [],
                edges_after_mismatch=(ff[0] - first) if ff and first is not None else None,
                earlier_starts_without_fault=sum(c < first for c, _ in ev['SCS']) if first is not None else 0)


def parse(p):
    ev = defaultdict(list)
    for ln in open(p):
        s = ln.split()
        ev[s[1]].append((int(s[0]),) + tuple(s[2:]))
    return ev


def compiled():
    fires, _starts, seg_off = L.decode_calendar(REC / 'link/dv', T, H)
    att = sorted((e, u, st) for e, u, st, o, off, c in fires if o == 'attention')
    emb = sorted((e, u, st) for e, u, st, o, off, c in fires if o == 'emb')
    return att, seg_off['attention'], emb, fires


def runs32(q):
    """start edges of complete 32-beat q_slot runs"""
    s = {(c, int(b)) for c, b in q}
    return sorted(c for c, b in s if b == 0 and all((c + i, i) in s for i in range(32)))


def analyse(log, calib=None, frames=2):
    ev = parse(log)
    att, aofs, embf, _ = compiled()
    hs = [c for c, st in ev['H'] if st == '1']
    if not hs or not ev['END']:
        expected = Counter(user for _, user, _ in att)
        issued = Counter(int(user) for _, user, _, mask in ev['KVE'] if int(mask) & 16)
        users = {user: dict(compiled_attention_ops=frames * expected[user], kv_attention_ops=issued[user], served=0)
                 for user in range(4)}
        missing = []
        if not hs:
            missing.append('first host launch')
        if not ev['END']:
            missing.append('terminal END')
        return dict(F0_abs=hs[0] - 1627 if hs else None, end_abs=None, calib=calib, users=users,
                    faults={}, kv_done=None, trace_missing=missing), [], ev
    F0 = hs[0] - 1627
    q = runs32(ev['Q'])
    kvw = {c for c, i in ev['KVW'] if i == '0'}
    vis = {x[0] for x in ev['VIS']}; cpl = {x[0] for x in ev['CPL']}
    # link start = the face sequencer's own cal_start with its run index (cs_start, cs_layer): run 0 = token run (L0),
    # run l = layer l's start (stage l + 1).  Keys (edge, run).
    lk = {(c, int(l)) for c, l in ev['SCS'] if l != '63'}
    ops = []
    for k in range(frames):
        for e, u, st in att:
            S = k * H + e - aofs
            ops.append(dict(u=u, frame=k, stage=st, S=S))
    ops.sort(key=lambda o: (o['u'], o['S']))
    if calib is None:
        calib = {}
        for stg in (1, 2):
            S = next(o['S'] for o in ops if o['u'] == 0 and o['stage'] == stg and o['frame'] == 0)
            base = F0 + S
            nxt = lambda coll: min((c - base for c in coll if c >= base - 1700), default=None)
            nxt0 = lambda coll: min((c - base for c in coll if c >= base - 40), default=None)
            c = dict(q=nxt0(q), kvw=nxt0(kvw), vis=nxt0(vis), cpl=nxt0(cpl))
            ref = base - 1627 if stg == 1 else base
            c['cs'] = min((x - base for x, l in lk if l == stg - 1 and abs(x - ref) < 200), default=None)
            calib['L0' if stg == 1 else 'L'] = c
    used = {k: set() for k in ('q', 'kvw', 'vis', 'cpl', 'cs')}
    for o in sorted(ops, key=lambda o: (o['u'] != 0, o['S'])):
        c = calib['L0' if o['stage'] == 1 else 'L']
        base = F0 + o['S']
        sets = dict(q=set(q), kvw=kvw, vis=vis, cpl=cpl, cs=lk)
        got = {}
        for k in used:
            x = None if c[k] is None else base + c[k]
            if k == 'cs' and x is not None:
                x = (x, o['stage'] - 1)
            got[k] = x is not None and x in sets[k] and x not in used[k]
            if got[k]: used[k].add(x)
        o['face_l_run'] = all(got[k] for k in ('q', 'kvw', 'vis', 'cpl'))
        o['link_start'] = got['cs']
        o['served'] = o['face_l_run'] and o['link_start']
        o['abs_S'] = base
    last = max(c for c, *_ in ev['END'])
    # KV side
    kvbase = int(ev['END'][0][4])
    kvops = defaultdict(list)
    for c, u, st, m in ev['KVE']:
        if int(m) & 16: kvops[int(u)].append((c - kvbase, int(st)))
    kvlink = Counter(int(u) for c, u, st, m in ev['KVE'] if int(m) & 128)
    users = {}
    for u in range(4):
        mine = [o for o in ops if o['u'] == u]
        kv = sorted(kvops[u])
        offs = Counter(); unpaired = 0
        for i, o in enumerate(mine):
            if i < len(kv):
                offs[(kv[i][0] - o['S'], 'L0' if o['stage'] == 1 else 'L')] += 1
                o['kv_issue_frame'] = kv[i][0]; o['kv_stage'] = kv[i][1]
            else: unpaired += 1
        segs = sorted(c for c, uu, base in ev['SEG'] if int(uu) == u and base == '16')
        users[u] = dict(kv_attention_ops=len(kv), compiled_attention_ops=len(mine), served=sum(o['served'] for o in mine),
                        unserved=sum(not o['served'] for o in mine), face_l_run=sum(o['face_l_run'] for o in mine),
                        link_start=sum(o['link_start'] for o in mine), native_attention_cmds=len(segs),
                        served_frame0=sum(o['served'] for o in mine if o['frame'] == 0),
                        ops_frame0=sum(o['frame'] == 0 for o in mine), kv_link_start_pulses=kvlink[u],
                        kv_issue_minus_compiled_S=[[k[0], k[1], n] for k, n in sorted(offs.items(), key=lambda x: -x[1])[:6]],
                        unserved_user0_ops=[(o['frame'], o['stage']) for o in mine if u == 0 and not o['served']][:40],
                        served_filler_ops=[(o['frame'], o['stage']) for o in mine if u and o['served']][:10])
    face_totals = dict(q_runs=len(q), kv_word_runs=len(kvw), visibility=len(vis), complete=len(cpl),
                       l_go=len(ev['LGO']), q_runs_unclaimed=len(set(q) - used['q']), link_starts=len(lk), link_starts_unclaimed=len(lk - used['cs']),
                       cs_users=sorted({(a, b) for c, sg, a, b in ev['CS']}))
    d = lambda v: sorted(Counter(b - a for a, b in zip(v, v[1:])).items())
    tgo = [c for c, in ev['TGO']]
    seqtok = [c - 0 for c, lay in ev['SCS'] if lay == '0']
    kseq = [c for c, sg, lay in ev['KCS'] if lay == '0']
    kst = [c for c, u, k in ev['KST'] if u == '0']
    face_l0 = [c for c, st in ev['H'] if st == '1']
    periods = dict(face_T=dict(token_starts=tgo[:12], deltas=d(tgo)), face_L0_h_start=dict(deltas=d(face_l0)),
                   d2d_seq=dict(token_cal_starts=seqtok[:12], deltas=d(seqtok)), kv_d2d_seq=dict(token_cal_starts=kseq[:12], deltas=d(kseq)),
                   kv_programme=dict(user0_starts=kst[:12], deltas=d(kst)),
                   c_seq_token_minus_face_L0_h=[b - a for a, b in zip(face_l0, [x for x in seqtok])][:12],
                   c_first_minus_k_first=(seqtok[0] - kseq[0]) if seqtok and kseq else None)
    ff = [(c, v) for c, v in ev['FF']]
    faults = dict(face=[x for x in ff if set(x[1]) != {'0'}][:6], ctlm_cal=ev['CALF'][:4], ctlm_op=[x for x in ev['OPF'] if x[1] != '0' or x[2] != '0000'][:6],
                  kseq=ev['KSEQF'][:2])
    # embedding: compute LOCAL EMB per user, frame time, against the user's next L0 attention layer start
    emb = []
    for c, u in ev['EMB']:
        u = int(u); t = c - F0
        l0 = sorted(o['S'] for o in ops if o['u'] == u and o['stage'] == 1)
        nx = [s for s in l0 if s > t]
        emb.append(dict(user=u, frame_edge=t, next_L0_start=nx[0] if nx else None, edges_before_next_L0=(nx[0] - t) if nx else None))
    fills = [c - F0 for c, in ev['FILL']]
    return dict(F0_abs=F0, end_abs=last, calib=calib, users=users, face_totals=face_totals, periods=periods, faults=faults,
                emb_local_starts=emb, face_fill_begin_frame_edges=fills[:14], kv_done=ev['END'][0][2]), ops, ev


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--log', required=True); ap.add_argument('--calib'); ap.add_argument('--out'); ap.add_argument('--frames', type=int, default=2)
    ap.add_argument('--manifest', help='rec mode: audit for overrides, take record / frame from it, write a verdict')
    ap.add_argument('--require-pass', action='store_true', help='exit nonzero unless the audited record passes')
    a = ap.parse_args()
    if a.require_pass and not a.manifest:
        ap.error('--require-pass needs --manifest')
    man = json.loads(Path(a.manifest).read_text()) if a.manifest else None
    if man: set_record(ROOT / man['record'])
    cal = json.loads(Path(a.calib).read_text())['calib'] if a.calib else None
    dvis = None
    if man and cal: cal, dvis = adjust_calib(cal)
    r, _, ev = analyse(a.log, cal, a.frames)
    if man:
        bad = audit(man)
        u0 = r['users'][0]
        ff = first_fault(ev)
        faults = any(r['faults'].values()) or bool(ff)
        lk = link_result(man, ev, 5 * a.frames)
        r['d2d_link'] = lk
        bench_ok = not faults and u0['served'] == u0['compiled_attention_ops'] == 180 * a.frames and u0['kv_attention_ops'] == 180 * a.frames and r.get('kv_done') == '1' and lk['ok']
        ok = not bad and bench_ok
        r['rec'] = dict(overrides_or_findings=bad, user0_served=u0['served'], user0_ops=u0['compiled_attention_ops'],
                        filler_served={str(k): [r['users'][k]['served'], r['users'][k]['compiled_attention_ops']] for k in (1, 2, 3)},
                        first_faults=ff[:6], verdict='INVALID-OVERRIDE' if bad else ('PASS' if ok else 'FAIL'), bench_verdict='PASS' if bench_ok else 'FAIL',
                        scope='user 0 control plane only; fillers are reported, not part of this verdict',
                        checker_offsets=r['calib'], vis_cpl_shift_from_record_result_visible=dvis,
                        self_calibrated_offsets=analyse(a.log, None, a.frames)[0]['calib'], control=control_witness(man, ev))
    s = json.dumps(r, indent=1)
    if a.out: Path(a.out).write_text(s + '\n')
    print(s)
    if man: print('REC VERDICT', r['rec']['verdict'], 'bench', r['rec']['bench_verdict'], 'user0', r['rec']['user0_served'], '/',
                  r['rec']['user0_ops'], 'link', 'OK' if r['d2d_link']['ok'] else r['d2d_link']['why'])
    if a.require_pass and r['rec']['verdict'] != 'PASS':
        sys.exit(1)
