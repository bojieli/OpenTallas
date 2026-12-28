"""S81 svc memory closure, per-helper STRUCTURAL steps (OPUS-FIX-S81-SVC-R9 11-22, COORD 18:0x ruling).

The class port in s81_svc_memory_closure.py re-targets the four T7 transforms (pmem, pvq, land, stage) through a
structural name map of the T7 bound.  It applies only to bounds of the T7 shape (all four native helpers, same att
variant).  The J7 monolithic hi rs t4/t5, lo rs t3/t6, pvso_entry t1 and J8 lo t4 bounds are another att variant
(narrow pvq helper 133b963e 8x1064 instead of 9c28 8x2120): measured on the real lo t3 bound, NO regenerated reference
(incl. the two with the same stage digest) maps their pmem or land cone, so the class port refuses them whatever
the helper gate says.

This module closes such a bound one helper at a time, each cone matched by exact structural witnesses whose net names
are derived from the bound (every pattern must match exactly once, cross references consistent; anything else raises):
  stage : the two stage2 ot_hdc_v41x_attn_staging #(.D(32),.NL(4),.SRAM_MACRO(0),.TROWS(640)) -> _staging_fit, SRAM 1
  pmem  : native PMEM 193c9 + its packed/payload/skid cone -> ot_t7_pmem_capture_v2 (4 x 256x256)
          with OT_SVC_EIX (register stages between the memory outputs and the engine) the word does not reach the skid
          registers directly: native PMEM + word select + the word's 1,024 bits of the first stage -> ot_t7_pmem_stage_v1
          (the same 4 macros under the same names; their registered read is that stage)
  land  : no structural cut yet (class port only); a present land helper stays native and is reported
  pvq   : narrow pvq stays native (8.5k bits); 9c28 pvq is class port only
The plan rows follow the steps: a capture/staging macro row is placed only when its step applied
(plan_row_group / ghost_rows), and plan_gate_pre MACROGHOST predicts the same from the bound before any kit.
"""
import re

HELPER = {'pmem': 'ot_bind_native_193c9bdc13b0c4251a5bbbc4', 'pvq': 'ot_bind_native_9c28130c03bbd6a26f6fd9a5',
          'land': 'ot_bind_native_4c805a5536bda0930879099e', 'stage': 'ot_hdc_v41x_attn_staging'}
PVQ_NARROW = 'ot_bind_native_133b963e2a98e3a3fc42b281'
PMEM_CAPTURE = 'ot_t7_pmem_capture_v2'
PMEM_MASK_TREE = 'ot_t7_pmem_capture_t2_mask_tree'
PMEM_STAGE = 'ot_t7_pmem_stage_v1'               # form behind OT_SVC_EIX
PMEM_STAGE_TREE = 'ot_t7_pmem_stage_t2_mask_tree'
PMEM_TREE = {PMEM_CAPTURE: PMEM_MASK_TREE, PMEM_STAGE: PMEM_STAGE_TREE}
PMEM_MASK_TREE_TYPE = 'svc_lo_dsdv_svc_rs__t2'
STEPS = ('pmem', 'pvq', 'land', 'stage')
STRUCT_STEPS = ('pmem', 'stage')                 # steps with a structural (non class-port) form
# v2 children / macros per step (MACROS['v2'] of the closure, split by the step that instantiates them)
STEP_CHILD = {'pmem': 'ot_t7_pmem_capture_v2.sv', 'pvq': 'ot_t7_pvq_capture_v2.sv', 'land': 'ot_t7_land_capture_v2.sv',
              'stage': 'ot_hdc_v41x_attn_staging_fit.sv'}
STEP_MACROS = {'pmem': {'ot_sram_1r1w_256x256_m1_r0c0': 4}, 'pvq': {'ot_sram_1r1w_32x128_m1_r0c0': 17},
               'land': {'ot_sram_1r1w_160x256_m1_r0c0': 12}, 'stage': {'ot_sram_1r1w_160x265_m1_r0c0': 8}}
STAGE = "ot_hdc_v41x_attn_staging #(.D(32), .NL(4), .SRAM_MACRO(1'b0), .TROWS(640)) "
RE_ROW = re.compile(r'(?:^|\.)g_\w*?_(pmem|pvq|land)_capture\.|_g_stage2_u_stage[01]\.g_macro\.')


class ConeError(ValueError):
    pass


def helpers(bound_text):
    """{step: native instance count}, plus 'pvq_narrow'"""
    h = {k: len(re.findall(r'^\s*' + m + r'\b', bound_text, re.M)) for k, m in HELPER.items()}
    h['pvq_narrow'] = len(re.findall(r'^\s*' + PVQ_NARROW + r'\b', bound_text, re.M))
    return h


def class_shape(h):
    """the T7 shape the class port closes: every helper, one native memory each, two staging instances"""
    return h['pmem'] == 1 and h['pvq'] == 1 and h['land'] == 1 and h['stage'] == 2


def predict_steps(bound_text):
    """steps the closure applies to this bound: all four (class port) or the structural subset present"""
    h = helpers(bound_text)
    if class_shape(h):
        return set(STEPS)
    return {s for s in STRUCT_STEPS if h[s]}


def plan_row_group(inst):
    """capture/staging group a plan macro row belongs to (pmem / pvq / land / stage), else None"""
    m = RE_ROW.search(inst)
    if not m:
        return None
    return m.group(1) or 'stage'


def ghost_rows(rows, steps):
    """plan content rows (dicts with 'inst') of a closure group whose step does not apply"""
    return [r for r in rows if plan_row_group(r.get('inst', '')) not in (None, *steps)]


def one(rx, text, what):
    hits = re.findall(rx, text, re.M)
    if len(hits) != 1:
        raise ConeError(f'{what}: {len(hits)} matches')
    return hits[0]


def att_prefix(source):
    """generate prefix G of the attention unit (g_u_rsv_NN_u_u_att_, ..._u_a_, g_u_rsv_u_att_u_a_) from the single
    native PMEM instance"""
    return one(r'^\s*' + HELPER['pmem'] + r' (g_u_rsv\w*?_att_(?:u_a_)?)pmem \(', source, 'pmem instance')


def stage_prefix(source):
    """instance prefix of the two stage2 staging instances (u_<att unit>u_eng_)"""
    pre = one(r'^\s*' + re.escape(STAGE) + r'(u_\w+?_)g_stage2_u_stage0 \(', source, 'stage2 instance 0')
    return pre


def stage_struct(source):
    pre = stage_prefix(source)
    for i in range(2):
        row = STAGE + pre + 'g_stage2_u_stage%d (' % i
        if source.count(row) != 1:
            raise ConeError('stage2 instance %d: %d matches' % (i, source.count(row)))
        source = source.replace(row, row.replace('attn_staging', 'attn_staging_fit').replace("1'b0", "1'b1"), 1)
    if re.search(r'^\s*' + re.escape(STAGE), source, re.M):
        raise ConeError('a behavioural staging instance is left')
    return source


def _concat_parts(s):
    parts, d, cur = [], 0, ''
    for c in s:
        d += c == '{'; d -= c == '}'
        if c == ',' and d == 0: parts.append(cur); cur = ''
        else: cur += c
    return [p.strip() for p in parts + [cur]]

KEEP = r'(?:\(\* keep \*\) )?'      # the bind writes a register whose RTL carries (* keep *) as `(* keep *) reg [n:0] r;`
KREG = 'ot_hdc_v41x_kreg'      # rtl: always_ff @(posedge clk) q <= d with R = 0; a kept-hierarchy stage (OT_SVC_MWX), so the bind keeps the instance


def kreg_output(source, net, width):
    """True if `net` is the whole q of ONE KREG instance without reset (R = 0, rst_n tied 1) on the port clk with W = width and nothing else
    connects to it by a port named q; False if no q port names it (the caller then refuses it); every other form raises."""
    rows = re.findall(r'^\s*([\w$]+)\s*((?:#\([^;]*?\)\s*)?)([\w$]+)\s*\(((?:[^;])*?\.q\(\s*' + re.escape(net) + r'\s*\)[^;]*)\);', source, re.M)
    if not rows: return False
    if len(rows) != 1: raise ConeError('%s is the q of %d instances' % (net, len(rows)))
    mod, par, inst, body = rows[0]
    par = dict(re.findall(r'\.(\w+)\(([^()]*)\)', par)); pins = re.findall(r'\.(\w+)\(([^()]*)\)', body); con = dict(pins)
    if (mod != KREG or par != {'R': '0', 'W': str(width)} or len(pins) != 4 or set(con) != {'clk', 'd', 'q', 'rst_n'}
            or con['clk'].strip() != 'clk' or con['rst_n'].strip() != "1'b1" or con['q'].strip() != net):
        raise ConeError('%s: driver %s %s is not a plain %d-bit stage: %s %s' % (net, mod, inst, width, par, {k: v[:40] for k, v in con.items()}))
    return True


def flop_root(source, expr, width):
    """The root net of `expr` if it is the `width` contiguous bits of one flop's Q, else ConeError (S10-SVC 12-03).
    Accepts only pure alias / part-select / concatenation assigns ending in bits [width-1:0] of ONE net of that width which is
    `assign Q = r;` of a register r with exactly one assignment in the form `always @(posedge clk) r <= ...;`.  Everything else
    (logic, mux, inverter, latch, negedge, two drivers, mixed / reordered / shifted / partial bits, undriven or cell-driven net,
    and also a flop in an async-reset form `always @(posedge clk or negedge rn) if (!rn) r <= ...; else r <= ...;`: it is
    refused, the lo K-stage data register this was written for has no reset) raises."""
    widths = {m[2]: int(m[1]) + 1 for m in re.finditer(r'^\s*(?:wire|reg) (?:\[(\d+):0\] )?([\w$]+);', source, re.M) if m[1] is not None}
    asg = {}
    for m in re.finditer(r'^\s*assign ([\w$]+)(\[[\d:]+\])? = (.*?);(?:\s*//.*)?$', source, re.M):
        asg.setdefault(m[1], []).append((m[2], m[3]))
    def bits(e, seen):                       # LSB-first (net, index) of a PURE expression
        e = e.strip()
        if e.startswith('{') and e.endswith('}'):
            return [b for p in reversed(_concat_parts(e[1:-1])) for b in bits(p, seen)]
        m = re.fullmatch(r'([\w$]+)(?:\[(\d+)(?::(\d+))?\])?', e)
        if not m: raise ConeError('not a pure alias / concat: %s' % e[:80])
        n = m[1]
        if m[2] is None:
            if n not in widths: raise ConeError('width of %s unknown' % n)
            lo, hi = 0, widths[n] - 1
        else:
            hi = int(m[2]); lo = int(m[3]) if m[3] is not None else hi
        a = asg.get(n, [])
        if not a or (len(a) == 1 and a[0][0] is None and re.fullmatch(r'[\w$]+', a[0][1]) and re.search(r'^\s*' + KEEP + r'reg (?:\[\d+:0\] )?%s;' % re.escape(a[0][1]), source, re.M)):
            return [(n, i) for i in range(lo, hi + 1)]       # a root (flop Q candidate, or an undriven / cell-driven net: checked below)
        if len(a) != 1 or a[0][0] is not None: raise ConeError('%s has partial / multiple assigns' % n)
        if n in seen: raise ConeError('alias loop at %s' % n)
        full = bits(a[0][1], seen | {n})
        if hi >= len(full): raise ConeError('select out of range on %s' % n)
        return full[lo:hi + 1]
    b = bits(expr, frozenset())
    if len(b) != width: raise ConeError('width %d, want %d' % (len(b), width))
    root = b[0][0]
    if b != [(root, i) for i in range(width)] or widths.get(root) != width:
        raise ConeError('not the %d contiguous bits of one %d-bit net' % (width, width))
    a = asg.get(root, [])
    if not a and kreg_output(source, root, width): return root
    if len(a) != 1 or a[0][0] is not None: raise ConeError('root %s is not a flop Q alias' % root)
    r = a[0][1]
    lhs = re.findall(r'(?<![\w$])%s\s*(?:\[[^\]]*\])?\s*<=' % re.escape(r), source)
    clk = re.findall(r'^\s*always @\(posedge clk\) %s <= [^;]*;' % re.escape(r), source, re.M)
    if len(lhs) != 1 or len(clk) != 1: raise ConeError('%s is not one clocked flop (%d assignments, %d posedge-clk forms)' % (r, len(lhs), len(clk)))
    return root


def uniform_pmem_mask(source, port):
    """Accept only the bound whole-vector replication of one scalar enable."""
    vector = re.fullmatch(r'(\w+)\[511:0\]', port)
    if not vector:
        return False
    assignments = re.findall(r'^\s*assign\s+' + re.escape(vector[1]) +
                             r'\s*(\[[^\]]+\])?\s*=\s*([^;]+);', source, re.M)
    return (len(assignments) == 1 and not assignments[0][0] and
            re.fullmatch(r"\w+\[0\]\s*\?\s*\{512\{1'b1\}\}\s*:\s*\{512\{1'b0\}\}",
                         assignments[0][1].strip()) is not None)


def pmem_mask_tree_child(template, form=PMEM_CAPTURE):
    """Use one preserved root per bank and sixteen preserved 16-bit groups."""
    name = 'module ' + form + '('
    decl = '  wire[255:0]q;'
    mask = '.w_mask_in(wm[256*slice+:256])'
    if any(template.count(token) != 1 for token in (name, decl, mask)):
        raise ConeError('PMEM mask tree no longer matches the v2 capture template')
    tree = """  wire bank_mask_root;
  wire [255:0] bank_mask;
  (* keep=1 *) BUFx8_ASAP7_75t_R u_mask_root(.A(wm[0]), .Y(bank_mask_root));
  for (genvar group=0; group<16; group++) begin:g_native_mask
    wire mask_bit;
    (* keep=1 *) BUFx8_ASAP7_75t_R u_mask_group(.A(bank_mask_root), .Y(mask_bit));
    assign bank_mask[16*group+:16] = {16{mask_bit}};
  end"""
    return (template.replace(name, 'module ' + PMEM_TREE[form] + '(', 1)
            .replace(decl, decl + '\n' + tree, 1)
            .replace(mask, '.w_mask_in(bank_mask)', 1))


def pmem_struct(source, *, t2_mask_tree=False):
    """native PMEM + payload / skid cone -> ot_t7_pmem_capture_v2 (witness of the hi4 t4_att fit, names derived)"""
    G = att_prefix(source)
    P, E = 'w_' + G[2:], 'w_' + G[2:] + 'u_eng_'
    PM = HELPER['pmem']
    pm = P + 'pmem_RD_DATA'
    lines = [x for x in source.splitlines() if x.lstrip().startswith(PM + ' ' + G + 'pmem (')]
    if len(lines) != 1:
        raise ConeError('pmem instance line: %d' % len(lines))
    line = lines[0]
    ports = dict(re.findall(r'\.(\w+)\((.*?)\)(?=,|\);)', line))
    if set(ports) != {'RD_ADDR', 'RD_DATA', 'WR_ADDR', 'WR_CLK', 'WR_DATA', 'WR_EN'}:
        raise ConeError('pmem ports %s' % sorted(ports))
    m = re.fullmatch(r'\{' + re.escape(P) + r'driver_pr_Q\[8:0\], (' + re.escape(P) + r'src_\w+_Y)\[8:0\]\}', ports['RD_ADDR'])
    pr = P + 'driver_pr_Q[8:0]'
    ok = (m and ports['RD_DATA'] == pm and ports['WR_ADDR'] == P + 'driver_pw_Q[8:0]' and ports['WR_CLK'] == 'clk'
          and re.fullmatch(re.escape(P) + r'src_\w+_Y\[511:0\]', ports['WR_EN']))
    if not ok:
        raise ConeError('pmem port map differs from the witness: %r' % ports)
    # WR_DATA: the witness name (a src_* register Q), else the same fact checked on structure (the data port is one flop's Q
    # through pure wiring, e.g. a K-stage register on the lo slices)
    if not re.fullmatch(r'w_u_rsv_\w*?src_\w+_Q\[511:0\]', ports['WR_DATA']):
        try:
            flop_root(source, ports['WR_DATA'], 512)
        except ConeError as e:
            raise ConeError('pmem port map differs from the witness: WR_DATA %s: %s' % (ports['WR_DATA'][:120], e))
    inc = m[1]
    if source.count(f"assign {inc} = {pr} + 9'b000000001;") != 1:
        raise ConeError('pmem read address increment')
    packed, owner, second = one(r'^\s*assign (' + re.escape(P) + r'src_\w+_Y) = (\S+)\[0\] \? \{(' + re.escape(P)
                                + r'src_\w+_Y)\[511:0\], ' + re.escape(pm) + r"\[1023:512\]\} : \{1024\{1'b0\}\};", source, 'packed')
    if len(re.findall(re.escape(pm) + r'\[1023:512\]', source)) != 1:
        raise ConeError('pmem upper half has another reader')
    phase2 = one(r'^\s*assign ' + re.escape(second) + r' = (' + re.escape(P) + r'src_\w+_Y)\[0\] \? ' + re.escape(pm)
                 + r"\[511:0\] : \{512\{1'b1\}\};", source, 'second')
    # the 2-bit step: a net of its own, or a field of a stage word (OT_SVC_EIX: word[45:44])
    phase, hi, lo = one(r'^\s*assign ' + re.escape(phase2) + r" = ([\w$]+_Y\[(\d+):(\d+)\]) == 2'b10;", source, 'phase2')
    if int(hi) != int(lo) + 1:
        raise ConeError('pmem step %s is not 2 bits' % phase)
    # the skid form reads the word's alias in the skid muxes; a plain alias on the way to an OT_SVC_EIX stage does not make it one
    alias = re.findall(r'^\s*assign (\S+_Y) = ' + re.escape(packed) + r'\[1023:0\];', source, re.M)
    if not any(re.search(r'\? ' + re.escape(x) + r'\[1023:0\] : ' + re.escape(E) + r'driver_g_pskid_sk', source) for x in alias):
        return pmem_stage(source, G, line, ports, pm, packed, second, owner + '[0]', phase, pr, t2_mask_tree)
    payload = one(r'^\s*assign (\S+_Y) = ' + re.escape(packed) + r'\[1023:0\];', source, 'payload')
    owner = owner + '[0]'
    wp = E + 'driver_g_pskid_wp_Q[0]'
    sk = [E + f'driver_g_pskid_sk{i}_Q' for i in range(2)]
    skreg = [G + f'u_eng_driver_g_pskid_sk{i}_q' for i in range(2)]
    mux = [one(r'^\s*always @\(posedge clk\) ' + re.escape(skreg[i]) + r' <= (\S+_Y)\[1023:0\];', source, f'skid{i} reg')
           for i in range(2)]
    sel = [one(r'^\s*assign ' + re.escape(mux[i]) + r' = (\S+_Y)\[0\] \? ' + re.escape(payload) + r'\[1023:0\] : '
               + re.escape(sk[i]) + r'\[1023:0\];', source, f'mux{i}') for i in range(2)]
    push = one(r'^\s*assign ' + re.escape(sel[1]) + r' = (\S+_Y\[0\]) && ' + re.escape(wp) + r';', source, 'select1')
    not_wptr = one(r'^\s*assign ' + re.escape(sel[0]) + r' = ' + re.escape(push) + r' && (\S+_Y)\[0\];', source, 'select0')
    if source.count(f'assign {not_wptr} = !{wp};') != 1:
        raise ConeError('select0 inverter')
    for i in range(2):                                   # each skid reg: its declaration, one always, one output assign
        got = {re.sub(r'\s*//.*$', '', l.strip()) for l in source.splitlines() if re.search(r'\b' + re.escape(skreg[i]) + r'\b', l)}
        n = sum(1 for l in source.splitlines() if re.search(r'\b' + re.escape(skreg[i]) + r'\b', l))
        want = {f'always @(posedge clk) {skreg[i]} <= {mux[i]}[1023:0];', f'assign {sk[i]} = {skreg[i]};',
                f'reg [1023:0] {skreg[i]};'}
        if n != 3 or got != want:
            raise ConeError(f'skid reg {skreg[i]} references differ: {sorted(got)}')
    cut = {pm, payload, packed, second, mux[0], mux[1], *skreg}
    remove = re.compile(r'(^\s*(?:wire|assign) (?:\[.*?\] )?(?:' + '|'.join(re.escape(x) for x in cut - set(skreg))
                        + r')\b)|\b(?:' + '|'.join(re.escape(x) for x in skreg) + r')\b', re.M)
    retained = '\n'.join(l for l in source.splitlines() if not remove.search(l))
    for n in cut - {pm}:
        if re.search(r'\b' + re.escape(n) + r'\b', retained):
            raise ConeError(f'{n} has a reader outside the pmem cone')
    capture = PMEM_MASK_TREE if t2_mask_tree and uniform_pmem_mask(source, ports['WR_EN']) else PMEM_CAPTURE
    child = '\n'.join([
        f'    {capture} {G}pmem_capture (',
        f"        .clk(clk), .pr({pr}), .wa({ports['WR_ADDR']}),",
        f'        .pstep({phase}), .owner({owner}), .push({push}), .wp({wp}),',
        f"        .wd({ports['WR_DATA']}), .wm({ports['WR_EN']}),",
        f'        .slot0({sk[0]}[1023:0]), .slot1({sk[1]}[1023:0]));',
    ])
    seed = retained.replace(line, child, 1) + '\n'
    if PM + ' ' + G in seed or pm in seed or len(re.findall(r'\b' + capture + r'\b', seed)) != 1:
        raise ConeError('pmem cut left native state')
    return seed


def pmem_stage(source, G, line, ports, pm, packed, second, owner, phase, pr, t2_mask_tree):
    """OT_SVC_EIX form (12-25): the selected word is the low 1,024 bits of one stage register R (posedge clk, no reset, no enable),
    directly or through pure concatenations.  The memory macros take over those bits (registered read = that stage, 0 cycles); R keeps
    its other bits.  Anything between the word and R, another reader, another clocking or another use of R raises."""
    def refs(net):
        return [l for l in source.splitlines() if re.search(r'(?<![\w$])' + re.escape(net) + r'(?![\w$])', l)
                and not re.match(r'\s*' + KEEP + r'(?:wire|reg) (?:\[\d+:0\] )?' + re.escape(net) + r';', l)]
    def bare(l):
        return re.sub(r'\s*//.*$', '', l.strip())
    edits, net, width, hops = {}, packed, 1024, 0
    while True:
        use = [l for l in refs(net) if not re.match(r'assign ' + re.escape(net) + r' = ', bare(l))]
        if len(use) != 1:
            raise ConeError('pmem word %s: %d readers, want the one stage register' % (net, len(use)))
        m = re.fullmatch(r'(assign ([\w$]+) = |always @\(posedge clk\) ([\w$]+) <= )(.*);', bare(use[0]))
        if not m:
            raise ConeError('pmem word %s: its reader is no assign and no plain stage register: %s' % (net, bare(use[0])[:120]))
        expr = m[4].strip()
        parts = _concat_parts(expr[1:-1]) if expr.startswith('{') and expr.endswith('}') else [expr]
        if parts[-1] not in (net, '%s[%d:0]' % (net, width - 1)) or net in ' '.join(parts[:-1]):
            raise ConeError('pmem word %s is not the low part of %s' % (net, (m[2] or m[3])))
        to = m[2] or m[3]
        w = one(r'^\s*' + ('wire' if m[2] else KEEP + 'reg') + r' \[(\d+):0\] ' + re.escape(to) + r';', source, 'declaration of ' + to)
        if m[3]:
            break
        if m[2]:
            zero = "{1024{1'b0}}" if net == packed else parts[-1]
            edits[use[0]] = use[0].replace(expr, '{' + ', '.join(parts[:-1] + [zero]) + '}', 1)
            net, width, hops = to, int(w) + 1, hops + 1
        if hops > 4:
            raise ConeError('pmem word: more than 4 wire hops to the stage register')
    reg, rw = m[3], int(w) + 1
    rest = parts[:-1] + ([] if width == 1024 else ['%s[%d:1024]' % (net, width - 1)])
    if rw <= 1024 or not rest:
        raise ConeError('pmem stage register %s: %d bits, no other field' % (reg, rw))
    edits[use[0]] = use[0].replace(expr, '{' + ', '.join(rest) + '}', 1)
    own = [l for l in source.splitlines() if re.search(r'(?<![\w$])' + re.escape(reg) + r'(?![\w$])', l)]
    q = [l for l in own if re.fullmatch(r'assign [\w$]+ = ' + re.escape(reg) + ';', bare(l))]
    decl = [l for l in own if re.fullmatch(KEEP + re.escape('reg [%d:0] %s;' % (rw - 1, reg)), bare(l))]
    if len(own) != 3 or len(q) != 1 or len(decl) != 1:
        raise ConeError('pmem stage register %s references differ: %s' % (reg, sorted(bare(l)[:90] for l in own)))
    cap = 'w_' + G[2:] + 'pmem_capture_Q'
    if cap in source:
        raise ConeError(cap + ' exists already')
    edits[decl[0]] = decl[0].replace('[%d:0]' % (rw - 1), '[%d:1024]' % (rw - 1), 1)
    edits[q[0]] = q[0].replace('= ' + reg + ';', '= {' + reg + ', ' + cap + '[1023:0]};', 1)
    child = PMEM_STAGE_TREE if t2_mask_tree and uniform_pmem_mask(source, ports['WR_EN']) else PMEM_STAGE
    edits[line] = '\n'.join([
        f'    wire [1023:0] {cap};',
        f'    {child} {G}pmem_capture (',
        f"        .clk(clk), .pr({pr}), .wa({ports['WR_ADDR']}), .pstep({phase}), .owner({owner}),",
        f"        .wd({ports['WR_DATA']}), .wm({ports['WR_EN']}), .q({cap}[1023:0]));"])
    gone = re.compile(r'^\s*(?:wire (?:\[\d+:0\] )?|assign )(?:' + '|'.join(re.escape(x) for x in (pm, packed, second)) + r')(?![\w$])')
    out = '\n'.join(edits.get(l, l) for l in source.splitlines() if not gone.search(l)) + '\n'
    for n in (pm, packed, second):
        if re.search(r'(?<![\w$])' + re.escape(n) + r'(?![\w$])', out):
            raise ConeError(f'{n} has a reader outside the pmem cone')
    if HELPER['pmem'] + ' ' + G in out or len(re.findall(r'\b' + child + r'\b', out)) != 1:
        raise ConeError('pmem cut left native state')
    return out


def closed_pmem(text):
    """(template module, instantiated module) of the capture / stage child in a closed bound"""
    hits = [(k, m) for k, v in PMEM_TREE.items() for m in (k, v) if re.search(r'^\s*' + m + r'\s+\w', text, re.M)]
    if len(hits) != 1:
        raise ConeError('closed bound: %d P memory children, want 1' % len(hits))
    return hits[0]


def macro_paths(text):
    """{group: macro instance paths} of the P memory and the staging memories as the text instantiates them"""
    kids = '|'.join(m for kv in PMEM_TREE.items() for m in kv)
    return {'pmem': sorted(f'{i}.b[{b}].s[{s}].ram' for i in re.findall(r'^\s*(?:' + kids + r')\s+(\w+)\s*\(', text, re.M)
                           for b in range(2) for s in range(2)),
            'stage': sorted(f'{i}.g_macro.g_fit.g_lane[{k}].u_mem'
                            for i in re.findall(r"^\s*ot_hdc_v41x_attn_staging_fit\s+#\([^;]*?\.SRAM_MACRO\(1'b1\)[^;]*?\)\)?\s+(\w+)\s*\(", text, re.M)
                            for k in range(4))}


def check_macros(text, contents, what):
    """COORD 12-25: the memories turned into macros must be the ones the plan row of the type holds (expected from the plan, not from the
    netlist), and no native P memory / behavioural staging memory may be left.  Returns {group: count}; ConeError names type, expected, found."""
    have, h = macro_paths(text), helpers(text)
    bad = []
    for g in ('pmem', 'stage'):
        want = sorted(r['inst'].split('.', 1)[1] for r in contents if r.get('lef') is not None and plan_row_group(r.get('inst', '')) == g)
        if want != have[g]:
            bad.append('%s: expected %d macros from the plan row, found %d (missing %s, not in the plan %s)' % (
                g, len(want), len(have[g]), sorted(set(want) - set(have[g]))[:4], sorted(set(have[g]) - set(want))[:4]))
        if h[g]:
            bad.append('%s: %d native memories left' % (g, h[g]))
    if bad:
        raise ConeError('%s: %s' % (what, '; '.join(bad)))
    return {g: len(v) for g, v in have.items()}


def close_struct(bound_text, *, t2_mask_tree=False):
    """(closed text, steps applied, report) for a non-class-shape bound; ConeError on any witness difference"""
    h = helpers(bound_text)
    steps, s = [], bound_text
    if h['stage']:
        s = stage_struct(s); steps.append('stage')
    if h['pmem']:
        s = pmem_struct(s, t2_mask_tree=t2_mask_tree)
        steps.append('pmem')
    if not steps:
        raise ConeError('no structural step applies')
    if bound_text.split(');', 1)[0] != s.split(');', 1)[0]:
        raise ConeError('module header changed')
    native = {k: v for k, v in h.items() if k not in steps and v}
    return s, steps, dict(helpers=h, steps=steps, left_native=native)


def derive_rows(plan_raw, rows_by_type):
    """drop the ghost capture/staging rows of each type given {type: steps}; returns {type: [dropped inst]}"""
    dropped = {}
    for tn, steps in rows_by_type.items():
        t = plan_raw['partition_types'][tn]
        ghosts = ghost_rows(t.get('contents', []), steps)
        ids = {id(r) for r in ghosts}
        t['contents'] = [r for r in t.get('contents', []) if id(r) not in ids]
        dropped[tn] = [r['inst'] for r in ghosts]
    return dropped


def main(argv=None):
    import argparse, json, sys
    from pathlib import Path
    ap = argparse.ArgumentParser(description='derive the svc capture/staging plan rows from the closure steps of each bound')
    ap.add_argument('--plan', required=True)
    ap.add_argument('--bound', nargs=2, action='append', metavar=('TYPE', 'BOUND_SV'), required=True)
    ap.add_argument('--out', help='plan with the ghost rows dropped (default: report only)')
    a = ap.parse_args(argv)
    raw = json.loads(Path(a.plan).read_text())
    want = {tn: predict_steps(Path(b).read_text()) for tn, b in a.bound}
    dropped = derive_rows(raw, want)
    for tn in want:
        print('S81_SVC_ROWS', tn, 'steps=' + ','.join(sorted(want[tn])), 'dropped=%d' % len(dropped[tn]))
    if a.out:
        if Path(a.out).exists(): sys.exit('refusing existing ' + a.out)
        Path(a.out).write_text(json.dumps(raw, separators=(',', ':')) + '\n')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
