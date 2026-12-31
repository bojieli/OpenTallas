#!/usr/bin/env python3
"""KV-P6-BOOT 10-23: the KV static BOOT IMAGE + programme on the BOUND die lane depths (plan v3.6 = v3.5 lanes, bind kv35).

    kv_boot_v36.py prep    --rs RS --model SM --groups BG --out DIR      # depth maps, relay tables, ages, boot-age words
    kv_boot_v36.py compile --ages AGES --rs RS --out DIR [--qk Q]        # kv_static_programme die compile (--no-mu)

ONE flow, run twice: on the AS-BUILT depths (rtl6 GEN die e33504a6f: relay_stages.json + static_model.json paths) and on the
BOUND depths (BINDER2 kv35 bus_groups landing members: sink leaf.port <- source leaf.port, asbuilt_stages, landed_stages).
Every bound value = as-built value + lane-depth delta of the mapped crossing (D_bound - D_asbuilt of the SAME bus_groups
members); where the as-built table value equals the bus_groups as-built full-path count the bound value is the landed depth
itself.  A path with no crossing or explicit changed INNER member is unchanged.  Every mapping is listed in depth_map.json.

Generators (unchanged, imported): kv_static_params.schedule (vport RT/DQ/W, pv RL/FIRST_INPUT_AGE, attn PV_LEAD/F_DLY,
ECTL RESPONSE_LAT), kv_bootage.image_ages (19 boot age words), kv_static_ages.derive (k_issuer / ectla / qk ages: K_RT
budget = the uniform natural round trip), kv_static_programme.compile_all (targets 0..13, writer_die, emb_fill).
Link ages the kvs13l4 source cannot express (GEN die: attention + writer + programme in hub_C, d2d end in sys_c) are
taken from the die table, same function for both variants (link_overlay).
"""
import argparse
import copy
import gzip
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
sys.path[:0] = [str(ROOT), str(ROOT / 'tools/qwen_kv_die'), str(ROOT / 'tools')]
STACKS = ('WS', 'WN', 'ES', 'EN')
KVS13L4 = ROOT / 'results/arch/qwen_kv_static_programme_1017/kvs13l4_plan_ages_source.json'


# ---------------------------------------------------------------------------------------------------------------- depths
class Groups:
    """Crossing and explicit changed INNER timing members indexed by sink leaf"""
    def __init__(self, path, splits=None, bind_dir=None):
        g = json.load(gzip.open(path)) if str(path).endswith('.gz') else json.load(open(path))
        pipes = Path(bind_dir or Path(path).parent) / 'bind_core_input_pipe.json'
        self.pipes = json.loads(pipes.read_text()) if pipes.is_file() else {}
        self.alias = split_aliases(splits)
        self.by_sink = {}
        for x in g['landing']:
            for m in x['members']:
                sl, sp = m['source'].rsplit('.', 1)
                self.by_sink.setdefault(x['sink'], []).append(dict(sink=x['sink'], sink_port=m['sink_port'], src=sl, src_port=sp,
                                                                   asb=m['asbuilt_stages'], bnd=m['landed_stages'], lane=m['lane'],
                                                    sink_bits=m.get('sink_bits')))

        self.inner = {}
        self.inner_consumed = set()
        for m in g.get('internal', []):
            if m.get('kind') != 'intra':
                raise ValueError('internal timing member must be an intra edge')
            sl, sp = m['source'].rsplit('.', 1)
            sink, sink_port = self.unsplit(m['sink'], m['sink_port'], m['id'])
            sl, sp = self.unsplit(sl, sp, m['id'])
            row = dict(sink=sink, sink_port=sink_port, src=sl, src_port=sp,
                       asb=m['asbuilt_stages'], bnd=m['landed_stages'], lane=m['lane'], inner_id=m['id'])
            if row['inner_id'] in self.inner:
                raise ValueError('duplicate internal timing edge')
            self.inner[row['inner_id']] = row
            self.by_sink.setdefault(row['sink'], []).append(row)

    def input_pipe(self, member):
        """declared sink-side core_input_pipe cycles of one landing member (the same on every one of its sink bits)"""
        got = set()
        for lo, hi in member.get('sink_bits') or []:
            got |= {self.pipes.get(f"{member['sink']}.{member['sink_port']}[{i}]", 0) for i in range(lo, hi + 1)}
        if len(got) > 1:
            raise ValueError(f"{member['sink']}.{member['sink_port']}: uneven input pipe {sorted(got)} on one landing member")
        return got.pop() if got else 0

    def unsplit(self, leaf, port, eid):
        """DIE-KV-97 11-09: a core-split half (asbuilt.core_splits: PCC keeps the leaf path, PCF is <path>_f; each split bus
        becomes <port>_c / <port>_f) -> the as-built leaf.port the relay tables and the static model name.  Both halves of one
        as-built bus then price that bus together (bound_value takes the max); nothing else is renamed."""
        a = self.alias.get(port)
        if a is None:
            return leaf, port
        base, half, sfx = a
        if half == 'pcf':
            if not leaf.endswith(sfx):
                raise ValueError(f'{eid}: core-split PCF port {port} on leaf {leaf} without the {sfx} suffix')
            leaf = leaf[:-len(sfx)]
        return leaf, base

    def find(self, sink_re, port_re, src_re, src_port_re='.*'):
        out = []
        for s, ms in self.by_sink.items():
            if re.fullmatch(sink_re, s):
                out += [m for m in ms if re.fullmatch(port_re, m['sink_port']) and re.fullmatch(src_re, m['src'])
                        and re.fullmatch(src_port_re, m['src_port'])]
        self.inner_consumed.update(m['inner_id'] for m in out if 'inner_id' in m)
        return out

    def require_inner_priced(self):
        missing = sorted(k for k, m in self.inner.items() if m['asb'] != m['bnd'] and k not in self.inner_consumed)
        if missing:
            raise ValueError(f'Unpriced changed INNER edges: {missing[:12]}')


def split_aliases(splits):
    """asbuilt.core_splits specs (or None) -> {split port: (as-built port, 'pcc'|'pcf', PCF leaf suffix)}"""
    out = {}
    for sp in splits or []:
        for port, d in (sp.get('split') or {}).items():
            for half in ('pcc', 'pcf'):
                n = d.get(f'{half}_port')
                if not n:
                    raise ValueError(f'core_splits {sp.get("from")}: split port {port} has no {half}_port')
                if n in out and out[n][0] != port:
                    raise ValueError(f'core_splits: split port {n} names two as-built ports')
                out[n] = (port, half, '_f')
    return out


def load_splits(path):
    """--core-splits FILE: a plan asbuilt (its core_splits) or a bare core_splits list"""
    if not path:
        return None
    j = json.loads(Path(path).read_text())
    return j.get('core_splits', []) if isinstance(j, dict) else j


def bound_value(asb_value, members, key):
    """as-built table value -> bound value + the mapping record"""
    if not members:
        return asb_value, dict(key=key, asbuilt=asb_value, bound=asb_value, cls='INTRA_OR_UNMAPPED', members=0)
    a = max(m['asb'] for m in members)
    b = max(m['bnd'] for m in members)
    if asb_value == a or re.fullmatch(r'(pvrq|O)_\w\w_\d', key):
        # V port request / return: the as-built count has two stages per landing cell (qkd_landsh), the as-built table one.  The bound lanes are
        # plain registers, so the landed count is the age; the old value plus the change was up to 5 short (n30: FIRST_INPUT_AGE 356 for 360).
        v, cls = b, 'LANDED'
    else:
        v, cls = asb_value + (b - a), 'DELTA'
        if v < 0:      # the as-built table counts a shorter segment than the full path: take the full landed depth
            v, cls = b, 'DELTA_NEG_TO_LANDED'
    lanes = sorted({m['lane'] for m in members})
    return v, dict(key=key, asbuilt=asb_value, bound=v, cls=cls, bg_asbuilt=a, bg_bound=b, delta=b - a,
                   bg_asbuilt_set=sorted({m['asb'] for m in members}), bg_bound_set=sorted({m['bnd'] for m in members}),
                   members=len(members), lanes=lanes[:6] + (['...'] if len(lanes) > 6 else []),
                   example=f"{members[0]['src']}.{members[0]['src_port']} -> {members[0]['sink']}.{members[0]['sink_port']}")


def path_members(G, key):
    """kv_static_params.path_keys() key -> the bus_groups members of that path"""
    m = re.fullmatch(r'krq_(\w\w)_(\d)', key)
    if m:
        return G.find(f'slg_{m[1]}_{m[2]}', 'kreq', rf'ectl_{m[1]}_\d')
    m = re.fullmatch(r'krs_(\w\w)_(\d)', key)
    if m:
        return G.find(rf'ectl_{m[1]}_\d', r'rsp_\w+', f'slg_{m[1]}_{m[2]}', 'krsp')
    m = re.fullmatch(r'pvvq_(\w\w)_(\d)_(\d)', key)
    if m:
        return G.find(f'slg_{m[1]}_{2 * int(m[2]) + int(m[3])}', 'vreq', f'vport_{m[1]}_{m[2]}', rf'vq{m[3]}_\w+')
    m = re.fullmatch(r'pvrs_(\w\w)_(\d)_(\d)', key)
    if m:
        return G.find(f'vport_{m[1]}_{m[2]}', rf'in{m[3]}_\w+', f'slg_{m[1]}_{2 * int(m[2]) + int(m[3])}', 'rsp')
    m = re.fullmatch(r'pvrq_(\w\w)_(\d)', key)
    if m:
        members = G.find(f'vport_{m[1]}_{m[2]}', r'pr_(t|valid)', r'pvw_\d__u_ctl', r'req_\w+')
        # The native port captures the tag and its valid bit on one edge.
        # Taking the max separately schedules a different request word.
        # A relay_depth stage inside the receiving partition (bind_core_input_pipe.json) is part of the arrival.
        members = [dict(member, bnd=member['bnd'] + G.input_pipe(member)) for member in members]
        landed = {member['bnd'] for member in members}
        if len(landed) > 1:
            detail = ', '.join(f"{member['sink_port']}@{member['bnd']} ({member['lane']})" for member in members)
            raise ValueError(f'{key}: split V request arrival: {detail}')
        return members
    m = re.fullmatch(r'O_(\w\w)_(\d)', key)
    if m:
        return G.find(r'pvw_\d__u_ctl', r'in_\w+', f'vport_{m[1]}_{m[2]}', r'out_\w+')
    return []          # pvst / pvp / pvfst / fin: kvs_attn, pv ctl, pvfin all in hub_C (no lane)


def bus_members(G, b):
    """relay_stages bus (src inst.port -> dst inst.port) -> bus_groups members (sink leaf = dst inst or its expansion)"""
    s, d = b['src'], b['dst']
    sink, src = re.escape(d['inst']) + r'(__\w+)?', re.escape(s['inst']) + r'(__\w+)?'
    m = G.find(sink, re.escape(d['port']), src)
    # GEN cluster port renamed by the expansion (e.g. ectl .kg -> kgo/epoch/layer): match on the source leaf port instead
    return m or G.find(sink, '.*', src, re.escape(s['port']))


def overlay_relay_stages(rs, G):
    out, rows = copy.deepcopy(rs), []
    for b in out['buses']:
        v, r = bound_value(b['stages'], bus_members(G, b), b['id'])
        if r['cls'] != 'INTRA_OR_UNMAPPED':
            rows.append(r)
        b['stages'] = v
    out['note'] = ('KV-P6-BOOT: as-built rtl6 relay_stages with every crossing bus re-valued on the BINDER2 kv35 bound depth '
                   '(landed_stages; DELTA where the as-built table counts a different path segment than bus_groups)')
    return out, rows


# ------------------------------------------------------------------------------------------------------------------ ages
def link_overlay(rs):
    """the GEN die's link ages from a relay table (same function for both variants)"""
    B = {(b['src']['inst'], b['src']['port'], b['dst']['inst'], b['dst']['port']): b['stages'] for b in rs['buses']}

    def g(*k):
        if k not in B:
            raise SystemExit(f'link_overlay: no die bus {k}')
        return B[k]
    kg = {}
    for st in STACKS:
        down = g('kvs_ctl', f'o_hroot_{st}', f'kvs_hroot_{st}', 'i_ctl')
        rows = [v for (si, sp, di, dp), v in B.items() if si == f'kvs_hroot_{st}' and sp == 'o_kg' and di.startswith(f'ectl_{st}_')]
        kg[st] = dict(o_hroot=down, o_kg_max=max(rows) if rows else None, total=down + (max(rows) if rows else 0))
    return dict(
        programme_start=dict(edges=g('dcal', 'tks', 'kvs_ctl', 'st'), cls='DIE_TABLE', bus='dcal.tks -> kvs_ctl.st (sys_c -> hub_C)'),
        programme_to_attention=dict(edges=g('kvs_ctl', 'o_attn', 'kvs_attn', 'i_ctl'), cls='DIE_TABLE',
                                    bus='kvs_ctl.o_attn -> kvs_attn.i_ctl (intra hub_C)'),
        d2d_to_attention_rx=dict(edges=g('d2d_kv', 'srx', 'kvs_attn', 'd2d__srx'), cls='DIE_TABLE',
                                 bus='d2d_kv.srx -> kvs_attn.d2d__srx (sys_c -> hub_C)'),
        d2d_to_attention_tx_slot=dict(edges=g('d2d_kv', 'att_tx_slot', 'kvs_attn', 'd2d__att_tx_slot'), cls='DIE_TABLE',
                                      bus='d2d_kv.att_tx_slot -> kvs_attn.d2d__att_tx_slot (sys_c -> hub_C)'),
        programme_to_writer=dict(edges=0, cls='COLOCATED', note='layer programme and native writer both in kvs_ctl'),
        d2d_to_writer=dict(edges=g('d2d_kv', 'skw', 'kvs_ctl', 'd2d__skw'), cls='DIE_TABLE', bus='d2d_kv.skw -> kvs_ctl.d2d__skw'),
        programme_to_groups=dict(edges=max(v['total'] for v in kg.values()), cls='DIE_TABLE', per_stack=kg,
                                 note='kvs_ctl.o_hroot_s -> hroot (+ hroot fan, compiler cal_deltas) -> o_kg -> ECTL frames; '
                                      'rows padded to the stack max (KV-P5 kg landing pads), one root for all 32 groups'))


def derive_ages(paths, rs, k_rt, qk_override=None):
    """kv_static_ages.derive on the kvs13l4 source with the die's K paths, then the schedule / link overlays"""
    os.environ['OT_KV_K_RT'] = str(k_rt)
    import importlib
    import kv_static_ages as KA
    KA = importlib.reload(KA)
    import kv_static_params as KP
    src = json.loads(KVS13L4.read_text())
    for b in src['buses']:
        if re.fullmatch(r'kr[qs]_\w\w_\d', b['bid']):
            b['stages'] = paths[b['bid']]
    a = KA.derive(src)
    a['source'] = dict(a['source'], note='KV-P6-BOOT: kvs13l4 source with the die K paths krq/krs (kv_static_params.path_keys) '
                       f'and OT_KV_K_RT={k_rt}; vport / pv from kv_static_params.schedule; link from link_overlay(die table)')
    sched = KP.schedule(paths, face_land_fin=1)
    a['vport'] = {k: dict(v, cls='DIE_TABLE') for k, v in sched['vport'].items()}
    a['pv'] = dict(sched['pv'], rule='kv_static_params.schedule: RL = 4 + W + DQ + RT, W = pvrq + O; FIRST_INPUT_AGE = RL + 1')
    ld = a['link']['return_to_landing_ld']
    a['link'] = dict(link_overlay(rs), group_internal=a['link']['group_internal'], return_to_landing_ld=ld)
    if qk_override is not None:
        a['qk']['QK_ISSUE_AGE_rule'] = a['qk']['QK_ISSUE_AGE']
        a['qk']['QK_ISSUE_AGE'] = qk_override
        for e in a['ectla'].values():
            e['QK_ISSUE_AGE'] = qk_override
    a['schedule'] = sched
    return a


def hub_boot_values(environ=None):
    """the lane values of hub_C for boot image 10, from the same file the calendar is compiled with (OT_KV_HUB_BOOT_VALUES);
    None: no file, or 'none' = a hub_C without boot-loaded lane values"""
    env = os.environ if environ is None else environ
    path = env.get('OT_KV_HUB_BOOT_VALUES', '')
    if path in ('', 'none'):
        return None
    from tools.qwen_kv_die import kv_astk_links
    kv_astk_links.table_from_env(env)                        # stops on values of another plan or another landing table
    doc = json.loads(Path(path).read_text())
    return doc.get('values', doc)


def check_hub_fields(image, values):
    """the compiled image 10 must carry exactly these hub_C fields (data[63:40]); without values the bits must be 0.  -> fields found"""
    from tools.qwen_kv_die import kv_hub_boot_fields as HB
    words = [int(w, 16) if isinstance(w, str) else w for w in (image or {}).get('program', []) + (image or {}).get('descriptors', [])][:HB.WORDS]
    if len(words) != HB.WORDS:
        raise ValueError(f'image 10 has {len(words)} data words, not {HB.WORDS}')
    want = [0] * HB.WORDS if values is None else HB.pack(values)
    bad = [i for i, (w, u) in enumerate(zip(words, want)) if w >> 40 != u]
    if bad:
        raise ValueError(f'image 10 does not carry the hub_C boot fields of the value file: words {bad[:6]}')
    return 0 if values is None else len(HB.FIELDS)


def boot_words(sched, qk):
    import kv_bootage as BA
    return BA.image_ages(sched, dict(ECTL_QK_ISSUE_AGE=qk))


def is_v_word(m):
    """an internal timing member that carries a V word: vport_<stack>_<k>.out_v_lo/hi -> a pv bank's pv2 input"""
    return bool(re.fullmatch(r'(s\d__)?pv2', m['sink_port']) and re.fullmatch(r'vport_\w+', m['src'])
                and re.fullmatch(r'out_v_(lo|hi)', m['src_port']))


def vd_h_tool():
    """r8/kv_pv_v_pads and its bind reader"""
    sys.path[:0] = [str(ROOT / 'physical/die_plan/qwen_kvsys/r8'), str(ROOT / 'tools/die_plan')]
    import kv_pv_v_pads as VP
    import regen_constants as RC
    return VP, RC


def v_word_check(bind_dir):
    """the per-bank V-D-H rule of the bound die (r8/kv_pv_v_pads.py check) -> (summary, histogram of bad members)"""
    VP, RC = vd_h_tool()
    return VP.check(RC.Bound(str(bind_dir)))


def same_bus_groups(bind_dir, groups):
    """the check reads bind_dir/bus_groups.json(.gz): refuse unless that is what the compiler was given as --groups"""
    RC = vd_h_tool()[1]
    want = RC._load(Path(bind_dir) / 'bus_groups.json')
    got = json.load(gzip.open(groups)) if str(groups).endswith('.gz') else json.loads(Path(groups).read_text())
    if want != got:
        raise ValueError(f'V-D-H check: {bind_dir} does not hold the bus groups of --groups {groups}; give the bind directory (--bind-dir)')


def price_v_words(G, bind_dir, check=None, groups=None):
    """The pair control tile checks the vport header at one age and issues the bank command from it; the bank registers pv2
    and bc on one edge (ot_qwen_tp8_pv_slice_lc_t).  So every V word (vport.out_v_lo/hi -> pv2), crossing or internal, must
    arrive with its command; that rule is checked on the bound die whenever the bind has any V member, and any verdict but
    PASS refuses the image.  A changed INTERNAL V edge adds no age of its own: it is priced by the header (pvrq + O ->
    FIRST_INPUT_AGE) and the command (hub_C boot field TRUNK_D), and is consumed here, on PASS only.
    -> record of the check, None when the bind has no V member"""
    if not any(is_v_word(m) for ms in G.by_sink.values() for m in ms):
        return None
    if groups is not None:
        same_bus_groups(bind_dir, groups)
    ids = sorted(k for k, m in G.inner.items() if m['asb'] != m['bnd'] and is_v_word(m))
    s, bad = (check or v_word_check)(bind_dir)
    if s.get('verdict') != 'PASS':
        raise ValueError(f"Unpriced V words, {len(ids)} changed INNER V-word edges: the bound die does not deliver every V word "
                         f"with its command (V-D-H check {s.get('verdict')}: {s.get('bad')} bad members {json.dumps(bad)}, banks "
                         f"{s.get('banks')}, coverage complete {(s.get('coverage') or {}).get('complete')}); re-issue the V pad "
                         f"table or fix the plan")
    G.inner_consumed.update(ids)
    return dict(rule='V = header + command (V-D-H = 0 on every bank); no independent age', edges=len(ids),
                vdh={k: s.get(k) for k in ('banks', 'members', 'v_members', 'bad', 'verdict', 'plan_sha256', 'rule_version')})


def prep(a):
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    bind_dir = Path(getattr(a, 'bind_dir', None) or Path(a.groups).parent)
    G = Groups(a.groups, load_splits(a.core_splits), bind_dir)
    rs = json.loads(Path(a.rs).read_text())
    sm = json.loads(Path(a.model).read_text())
    P_asb = sm['static_schedule']['paths']
    P_bnd, prow = {}, []
    for k, v in P_asb.items():
        P_bnd[k], r = bound_value(v, path_members(G, k), k)
        prow.append(r)
    result_calendar = None
    result_trunk_extra = result_pin_extra = 0
    if a.pv_result_calendar:
        from tools.token_pass.kv_pv_cpc_calendar import checked_calendar
        result_calendar = json.loads(Path(a.pv_result_calendar).read_text())
        result_trunk_extra, result_pin_extra = checked_calendar(result_calendar)
        if result_calendar['schema'].endswith('.v2'):
            import hashlib
            if result_calendar.get('kind') == 'BOUND_INPUT_CONTRACT_RUNTIME_PENDING':
                expected = result_calendar['input_identity']['bus_groups_sha256']
                if hashlib.sha256(Path(a.groups).read_bytes()).hexdigest() != expected:
                    raise ValueError('PV result calendar is stale for selected bind groups')
            for component in result_calendar['source_pin_components']:
                for key in ('source', 'tsv', 'proof'):
                    if hashlib.sha256(Path(component[key]).read_bytes()).hexdigest() != component[key + '_sha256']:
                        raise ValueError('PV result source identity changed: ' + key)
    if result_pin_extra:
        # A source output register is AFTER PVFIN arithmetic. Price it in
        # the actual fin path/F_DLY, never by delaying its P0/P1 inputs.
        fin = next(r for r in prow if r['key'] == 'fin')
        if fin['cls'] != 'INTRA_OR_UNMAPPED' or P_bnd['fin'] != P_asb['fin']:
            raise ValueError('PVFIN output pin cycles already priced in fin path')
        P_bnd['fin'] += result_pin_extra
        fin.update(bound=P_bnd['fin'], cls='CORE_PIN', delta=result_pin_extra,
                   source=result_calendar['source_pin_components'])
    rs_bnd, rrow = overlay_relay_stages(rs, G)
    vwords = price_v_words(G, bind_dir, groups=a.groups)
    G.require_inner_priced()
    (out / 'relay_stages_asbuilt.json').write_text(json.dumps(rs) + '\n')
    (out / 'relay_stages_bound.json').write_text(json.dumps(rs_bnd) + '\n')
    rec = dict(schema='opentallas.kv_p6_boot.depth_map.v1', inputs=dict(relay_stages=str(a.rs), static_model=str(a.model),
               bus_groups=str(a.groups)), schedule_paths=prow, relay_buses=rrow,
               summary=dict(paths=len(prow), paths_unmapped=[r['key'] for r in prow if r['cls'] == 'INTRA_OR_UNMAPPED'],
                            paths_delta=[r['key'] for r in prow if r['cls'].startswith('DELTA')],
                            relay_buses_total=len(rs['buses']), relay_buses_mapped=len(rrow),
                            relay_buses_delta=[r['key'] for r in rrow if r['cls'].startswith('DELTA')]))
    if G.inner:rec['internal_timing']=dict(changed_edges=len(G.inner), priced=sorted(G.inner_consumed))
    if vwords:rec['v_words']=vwords
    (out / 'depth_map.json').write_text(json.dumps(rec, indent=1) + '\n')
    # V port DQ bound of the hardware (15, n30: OT_KV_VPORT_DQ): a port whose DQ = RL - (4 + W + RT) exceeds it gets the rest as pad stages
    # on its W request lane (pvw ctl req_t/req_valid -> vport pr_t/pr_valid, 15 b); RL (= the longest port) is unchanged.  Not on n30.
    import kv_static_params as KP
    sch = KP.schedule(P_bnd, face_land_fin=1)
    dq_max, pads = vport_pads({k: v['DQ'] for k, v in sch['vport'].items()})
    P_pad = dict(P_bnd)
    for k, n in pads.items():
        P_pad['pvrq_' + k[len('vport_'):]] += n
    padrec = dict(rule=f'pad (DQ - {dq_max}) stages on the port W request lane pvw_<p>__u_ctl.req_t/req_valid -> vport pr_t/pr_valid '
                       f'(15 b): DQ <= {dq_max} (RTL bound of qkd_pv16_vport_b), RL unchanged',
                  dq_unpadded={k: v['DQ'] for k, v in sch['vport'].items()}, pad_stages=pads,
                  pad_flops=15 * sum(pads.values()), RL=sch['pv']['RL'])
    (out / 'vport_dq_pads.json').write_text(json.dumps(padrec, indent=1) + '\n')
    res = dict(vport_dq_pads={k: v for k, v in padrec.items() if k != 'rule'})
    for tag, P, rtab, k_rt in (('asbuilt', P_asb, rs, 80), ('bound', P_bnd, rs_bnd, None), ('bound_padded', P_pad, rs_bnd, None)):
        natural = max(8 + P[f'krq_{st}_{g}'] + P[f'krs_{st}_{g}'] for st in STACKS for g in range(8))
        ages = derive_ages(P, rtab, k_rt or natural)
        if result_calendar is not None and tag != 'asbuilt':
            ages['pv']['RESULT_TRUNK_EXTRA'] = result_trunk_extra
            ages['pv']['result_calendar'] = result_calendar
            if result_pin_extra:
                ages['pv']['RESULT_PIN_EXTRA'] = result_pin_extra
                # The native 96-word DIECFG and the programme's profile must
                # consume the SAME generated boot F_DLY (including source pins).
                ages['boot_ages'] = boot_words(ages['schedule'], ages['qk']['QK_ISSUE_AGE'])['ages']
        (out / f'die_ages_{tag}.json').write_text(json.dumps(ages, indent=1) + '\n')
        qk = ages['qk']['QK_ISSUE_AGE']
        img = boot_words(ages['schedule'], qk)
        (out / f'boot_ages_{tag}.json').write_text(json.dumps(img, indent=1) + '\n')
        res[tag] = dict(QK_ISSUE_AGE=qk, response_lat=ages['qk']['response_lat_range'], pv=ages['pv'],
                        link={k: v.get('edges') for k, v in ages['link'].items()}, boot_error=img['error'],
                        boot_attn=img['ages']['attn'], vport={k: (v['RT'], v['DQ']) for k, v in ages['vport'].items()})
    # QK 23 alternative (TOKi / BINDER3 RL + 11): only the boot D_QK word changes; record what it needs
    ab = json.loads((out / 'die_ages_bound_padded.json').read_text())
    res['bound_qk23'] = dict(D_QK=boot_words(ab['schedule'], 23)['ages']['attn']['D_QK'],
                             boot_error=boot_words(ab['schedule'], 23)['error'])
    sv = json.loads((Path(a.model).parent / 'boot_ages.json').read_text()) if (Path(a.model).parent / 'boot_ages.json').is_file() else None
    res['asbuilt_boot_reproduces_case_boot_ages'] = None if sv is None else \
        json.loads((out / 'boot_ages_asbuilt.json').read_text())['words'] == sv['words']
    print(json.dumps(res, indent=1))


def native_die_config(path):
    """Current native ABI: 32 ECTL + 43 reset + capability + 19 ages + seal, all from the real die producer."""
    from tools.qwen_kv_die.kv_static_kvjf_join import DIE_CFG_SEAL
    words=[int(w,16) for w in Path(path).read_text().split()]
    if len(words)!=96 or any(not 0<=w<(1<<64) for w in words):
        raise ValueError('native DIECFG image must contain 96 uint64 words (NRST43, CAP1, AGES1)')
    if any(w >= (1<<15) for w in words[:32]) or any(w>=256 for w in words[32:75]) or words[75] not in (0,1) or any(w>=(1<<32) for w in words[76:95]) or words[95]!=DIE_CFG_SEAL:
        raise ValueError('native DIECFG ECTL/reset/capability/seal fields do not match the source ABI')
    return words


def service_pad(a):
    """DIE-KV-18: the static attention-service pad the bound ages need (the RESULT slot follows the worst context's
    service); run_mu833.sh feeds it to the pair image AND the compile (link_image_check keeps them equal)"""
    from tools.qwen_kv_die import kv_static_programme as P
    P.MU = bool(P.LINK_MU if a.mu is None else a.mu)
    ages = json.loads(Path(a.ages).read_text())
    os.environ['OT_KV_EMB_FILL_RELAYS'] = str(a.rs)
    os.environ['OT_KV_WRITER_DIE'] = '1'
    r = P.service_slot_pad(P.profile('die', ages))
    r['ages'] = str(a.ages)
    print(json.dumps(r, indent=1))


K_STAGES = ('KS_RXV', 'KS_RXP', 'KS_TXS', 'KS_TXK', 'KS_TXB', 'SK_TXV', 'SK_TXP')      # the order kst.py prints


def image_fits_die(image, lanes, hxk, head_hxk):
    """what the image takes for granted about the die -> list of differences.  image = text of d2d_cal_image.svh; lanes = the seven landed
    depths of the command and result lanes (kst.py); hxk = score tag depth of the die's endpoint controllers; head_hxk = the depth the compile
    ran with (kv_head_kst.hxk(13)).  D_QK = 3 + hxk - 13 at the default issue age, so a wrong hxk is a wrong D_QK."""
    m = re.search(r'die stages (\{[^}]*\})', image)
    if not m:
        return ['the image names no die stages']
    s = json.loads(m[1].replace("'", '"'))
    bad = [f'{k}: image {s.get(k)}, die {n}' for k, n in zip(K_STAGES, lanes, strict=True) if s.get(k) != n]
    if head_hxk != hxk:
        bad.append(f'HXK: compile {head_hxk} (OT_KV_HEAD_KST, OT_KV_RANK_EDGES), die {hxk}: D_QK would be {head_hxk - hxk:+d} off')
    return bad


def check_image(a):
    if a.groups is None or a.hxk is None:
        raise ValueError('an image of record needs --groups and --hxk: lane stages and D_QK are checked against the die')
    from tools.qwen_kv_die import kv_head_kst
    from tools.qwen_kv_die import kv_static_programme as P
    p = subprocess.run([sys.executable, str(Path(__file__).with_name('kst.py')), str(a.groups)], capture_output=True, text=True)
    if p.returncode:
        raise ValueError(f'kst.py: {p.stderr.strip()}')
    bad = image_fits_die(Path(P.LINK_IMAGE).read_text(), [int(x) for x in p.stdout.split(',')], a.hxk, kv_head_kst.hxk(13))
    if bad:
        raise ValueError('the image does not fit the die: ' + '; '.join(bad))


N30_K_RT = 31     # K round trip every frame of the frozen n30 lane table is padded to (request + answer lanes + 8)


def vport_pads(dq, env=os.environ):
    """(DQ bound of the hardware, {port: pad stages its W request lane needs}).  The pads exist only where a lane table was made with them;
    the lanes of the n30 definition (OT_KV_BOOT_WIDE=1) are frozen without, so a wait above the bound stops there."""
    top = int(env.get('OT_KV_VPORT_DQ') or 15)
    pads = {k: max(0, v - top) for k, v in dq.items()}
    if env.get('OT_KV_BOOT_WIDE') == '1' and any(pads.values()):
        bad = sorted(k for k, n in pads.items() if n)
        raise ValueError(f'V port wait: {len(bad)} ports need more than the {top} cycles of OT_KV_VPORT_DQ ({", ".join(f"{k} {dq[k]}" for k in bad[:4])}); '
                         'the n30 lanes have no pads')
    return top, pads


def check_vport(ages, landed, env=os.environ):
    """n30: the W request age of every V port in the ages file is its landed lane.  Ages made with pads (older tool, or a DQ bound of 15) would
    load a wait that is short by the pads.  landed = {port: stages} of the lane table"""
    if env.get('OT_KV_BOOT_WIDE') != '1':
        return
    if landed is None:
        raise ValueError('V port wait: the n30 definition is only compiled with --groups (the ages are checked against the lanes)')
    vp = ages.get('vport', {})
    bad = [f'{k} {vp.get(k, {}).get("WP")} for {n}' for k, n in sorted(landed.items()) if vp.get(k, {}).get('WP') != n]
    if bad or not landed or set(vp) != set(landed):
        raise ValueError(f'V port wait: request ages of {len(bad)} ports are not the landed lanes ({", ".join(bad[:4])}); ages made for a die with pads?')
    # one RT per port serves both halves: a half whose request + reply is shorter or longer is taken in the wrong cycle.  RT = 9 + the longer half,
    # so the sum below cannot see it (L2516, 2026-12-26: one half one cycle off passed)
    side = {k: v.get('sides') for k, v in sorted(vp.items())}
    bad = [f'{k} {s}' for k, s in side.items() if not isinstance(s, (list, tuple)) or len(s) != 2 or None in s or s[0] != s[1]]
    if bad:
        raise ValueError(f'V port wait: the two halves of {len(bad)} ports do not have one round trip ({", ".join(bad[:4])})')
    # DQ = RL - (4 + W + RT) with one RL for all ports, the longest port waits 0: a wait that was cut breaks the common sum
    total = {k: v['DQ'] + v['W'] + v['RT'] for k, v in vp.items()}
    if len(set(total.values())) > 1 or min(v['DQ'] for v in vp.values()):
        few = min(sorted(total), key=total.get)
        raise ValueError(f'V port wait: responses are not aligned, DQ + W + RT from {total[few]} ({few}) to {max(total.values())}, '
                         f'smallest DQ {min(v["DQ"] for v in vp.values())} (0 expected); a wait was cut?')


def vport_lanes(groups):
    G = Groups(groups)
    return {f'vport_{st}_{i}': max(m['bnd'] for m in path_members(G, f'pvrq_{st}_{i}')) for st in STACKS for i in range(4)}


def check_k_rt(ages, env=os.environ):
    """the n30 definition (OT_KV_BOOT_WIDE=1) may only be compiled at the round trip its lanes and head controllers have;
    kv_static_ages falls back to 80 without a word when OT_KV_K_RT is missing"""
    if env.get('OT_KV_BOOT_WIDE') != '1':
        return
    e, b = env.get('OT_KV_K_RT'), ages.get('qk', {}).get('k_rt_budget')
    if e != str(N30_K_RT) or b != N30_K_RT:
        raise ValueError(f'K round trip: OT_KV_K_RT={e}, ages file {b}, the plan has {N30_K_RT}')


def compile_(a):
    from tools.qwen_kv_die import kv_static_programme as P
    P.MU = bool(P.LINK_MU if a.mu is None else a.mu)     # Native MU1 RTL requires the compiler's real 471-word MU layer image.
    P.AGES = str(Path(a.ages).resolve())   # priced_template (write) reads the SAME ages file the compile used
    ages = json.loads(Path(a.ages).read_text())
    check_k_rt(ages)
    wide = os.environ.get('OT_KV_BOOT_WIDE') == '1'
    check_vport(ages, vport_lanes(a.groups) if wide and a.groups else None)
    if a.qk is not None:
        ages['qk']['QK_ISSUE_AGE'] = a.qk
    os.environ['OT_KV_EMB_FILL_RELAYS'] = str(a.rs)
    os.environ['OT_KV_WRITER_DIE'] = '1'
    pr = P.profile('die', ages)
    die_cfg = native_die_config(a.die_config) if a.die_config else None
    if a.native_contract:
        check_image(a)
        if a.die_config or a.capability is None:
            raise ValueError('native contract requires explicit --capability and no separate --die-config')
        contract=json.loads(Path(a.native_contract).read_text())
        if contract.get('abi') != dict(NRST=43,CAP=1,AGES=1) or contract.get('required_target10_words')!=96:
            raise ValueError('native source contract does not match NRST43/CAP1/AGES1')
        from tools.qwen_kv_die.kv_static_kvjf_join import die_cfg_image
        ages_image=boot_words(ages['schedule'],ages['qk']['QK_ISSUE_AGE'])
        if ages_image['error']:raise ValueError(f'current compiler boot ages do not fit: {ages_image["error"]}')
        die_cfg=die_cfg_image(contract['ectl_a'],contract['ectl_b'],contract['ectl_c'],contract['reset_words'],a.capability,ages=ages_image['words'],hub_values=hub_boot_values())
        if len(die_cfg)!=96:raise ValueError('native producer returned a different target10 ABI')
    r = P.compile_all(pr, 0x0b0b, die_cfg_words=die_cfg, die_cfg_ages=die_cfg is not None)
    image_words={im['target']:len(im['program'])+len(im['descriptors']) for im in r['images']}
    if image_words.get(1)!=(471 if P.MU else 327):raise ValueError('compiled layer image does not match requested MU ABI')
    if die_cfg is not None and image_words.get(10)!=96:raise ValueError('compiled native bundle dropped DIECFG target 10')
    hub_fields = check_hub_fields(next((im for im in r['images'] if im['target'] == 10), None), hub_boot_values()) if die_cfg is not None else 0
    rep = P.write(r, Path(a.out))
    keep = dict(status=rep['status'], profile={k: pr[k] for k in ('start_relays', 'att', 'rx', 'writer', 'kvn', 'groups', 'qk_age',
                                                                  'qk_row_latency', 'v_rl', 'd_rl', 'pv_result_extra', 'attn_service_pad', 'd_qk', 'f_dly')},
                link=r['link'], leads={k: v for k, v in r['leads'].items() if k != 'law'},
                writer=dict(slots=r['writer']['slots'], stop=r['writer']['stop']), writer_die=r['writer_die'],
                emb_fill=r['emb_fill'], ownership=r['ownership']['words'][:3],
                attention={k: r['attention'][k] for k in ('compiled_rx_cmd', 'compiled_tx_first', 'compiled_end', 'service_end',
                                                          'start_qk_run_age')},
                attention_control=r['attention']['control']['cal_gen'],
                stage1_roots=r['layer']['rows'][0]['roots'], token_core_cycles=r['layer']['token_core_cycles'],
                phase_outside=None if r['phase'] is None else len(r['phase']['outside_window']),
                groups={k: {kk: v[kk] for kk in ('H0_front', 'H0_landing', 'XU', 'K', 'V')} for k, v in r['groups'].items()},
                es_cfg=dict(relay=r['es_cfg']['relay'], return_relay=r['es_cfg']['return_relay']),
                link_cfg_check=r['link_cfg']['check'], images={str(im['target']): len(im['program']) + len(im['descriptors'])
                                                                 for im in r['images']},
                link_image=P.LINK_IMAGE, mu_images='compiled MU target1/3' if P.MU else 'skipped (--no-mu)',
                native_die_config_words=0 if die_cfg is None else len(die_cfg), hub_boot_fields=hub_fields)
    (Path(a.out) / 'kv_p6_summary.json').write_text(json.dumps(keep, indent=1, default=str) + '\n')
    print(json.dumps(dict(status=keep['status'], profile=keep['profile'], writer_die=dict(kvn=r['writer_die']['kvn_relays']),
                          emb_fill={k: r['emb_fill'][k] for k in ('status', 'margin')}, token=keep['token_core_cycles']), default=str))


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('prep')
    p.add_argument('--rs', required=True)
    p.add_argument('--model', required=True)
    p.add_argument('--groups', required=True)
    p.add_argument('--bind-dir', help='the bind directory of --groups (side files of the V-D-H check); default: its parent')
    p.add_argument('--core-splits', type=Path, help='asbuilt.core_splits (plan asbuilt or bare list): price INNER rows of split '
                   'PCC/PCF halves on their as-built bus')
    p.add_argument('--out', required=True)
    p.add_argument('--pv-result-calendar', type=Path, help='explicit landed result-trunk calendar; input ages stay unchanged')
    c = sp.add_parser('compile')
    c.add_argument('--ages', required=True)
    c.add_argument('--rs', required=True)
    c.add_argument('--out', required=True)
    c.add_argument('--qk', type=int)
    c.add_argument('--mu', action=argparse.BooleanOptionalAction, default=None, help='compile the real MU1 target1/3 image; required by native nc32')
    c.add_argument('--die-config', type=Path, help='producer target10 hex: 32 ECTL + 43 reset + capability + 19 ages + seal')
    c.add_argument('--native-contract', type=Path, help='actual source-derived native_die_cfg_contract JSON')
    c.add_argument('--capability',type=int,choices=[0,1],help='explicit selected native fused-programme capability')
    c.add_argument('--groups', type=Path, help='bus_groups.json of the bind: the image must have its command / result lane stages')
    c.add_argument('--hxk', type=int, help='HXK of the endpoint controllers in the bound die: fixes D_QK')
    s = sp.add_parser('service-pad', help='DIE-KV-18: attention-service pad the ages need (JSON on stdout)')
    s.add_argument('--ages', required=True)
    s.add_argument('--rs', required=True)
    s.add_argument('--mu', action=argparse.BooleanOptionalAction, default=None)
    a = ap.parse_args()
    {'prep': prep, 'compile': compile_, 'service-pad': service_pad}[a.cmd](a)
