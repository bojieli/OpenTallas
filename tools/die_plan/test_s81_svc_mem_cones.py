"""OPUS-FIX-S81-SVC-R9 11-22 (COORD 18:0x): per-helper svc memory closure (s81_svc_mem_cones), its plan rows and the
plan_gate_pre MACROGHOST check."""
import json
import re
import shutil
import subprocess

import pytest

import plan_gate_pre as PG
import s81_svc_mem_cones as C
import s81_svc_memory_closure as MC

H = C.HELPER


def bound_text(G='g_u_rsv_06_u_u_att_', land=True, pvq='narrow', name='s81p_svc_lo_dsdv_svc_rs__t3_bound'):
    """a minimal svc bound with the structural pmem cone (net names of the J7/J8 narrow-pvq variant)"""
    P, E = 'w_' + G[2:], 'w_' + G[2:] + 'u_eng_'
    U = 'u_' + G[2:]
    RD = P + 'pmem_RD_DATA'
    pr, phase, owner = P + 'driver_pr_Q[8:0]', P + '765_Y[1:0]', P + '768_Y[0]'
    push, wptr = E + '111_Y[0]', E + 'driver_g_pskid_wp_Q[0]'
    sk = [E + f'driver_g_pskid_sk{i}_Q' for i in range(2)]
    sq = [G + f'u_eng_driver_g_pskid_sk{i}_q' for i in range(2)]
    mux = [E + 'src_82dbfb880ff11832511c_Y', E + 'src_78b0a765f0fe2c615f5d_Y']
    pay, packed, second, ph2 = P + '785_Y', P + 'src_fbec4fd5cfde05d7eac1_Y', P + 'src_5877571a652d7724a45d_Y', P + 'src_64bef01d53623389636d_Y'
    s0, s1, nw = E + 'src_bafb416dc3650d88b313_Y', E + 'src_b3fd49500983f7d3ad57_Y', E + 'src_9b63422bdfff6b0a1f85_Y'
    inc = P + 'src_1651537f0099f5e8b296_Y'
    L = [f'module {name}(input clk);',
         f'    wire [1023:0] {RD};', f'    wire [1023:0] {pay};', f'    wire [1023:0] {packed};', f'    wire [511:0] {second};',
         f'    wire [1023:0] {mux[0]};', f'    wire [1023:0] {mux[1]};', f'    reg [1023:0] {sq[0]};', f'    reg [1023:0] {sq[1]};',
         f"    {H['pmem']} {G}pmem (.RD_ADDR({{{pr}, {inc}[8:0]}}), .RD_DATA({RD}), .WR_ADDR({P}driver_pw_Q[8:0]), "
         f".WR_CLK(clk), .WR_DATA(w_u_rsv_06_u_u_att_src_a522b67e2f8d4c0856fd_Q[511:0]), .WR_EN({P}src_0f96741361b34e41097a_Y[511:0]));",
         f"    assign {inc} = {pr} + 9'b000000001;",
         f"    assign {ph2} = {phase} == 2'b10;", f'    assign {nw} = !{wptr};',
         f'    assign {s0} = {push} && {nw}[0];', f'    assign {s1} = {push} && {wptr};',
         f"    assign {second} = {ph2}[0] ? {RD}[511:0] : {{512{{1'b1}}}};",
         f"    assign {packed} = {owner} ? {{{second}[511:0], {RD}[1023:512]}} : {{1024{{1'b0}}}};",
         f'    assign {pay} = {packed}[1023:0];',
         f'    assign {mux[0]} = {s0}[0] ? {pay}[1023:0] : {sk[0]}[1023:0];',
         f'    assign {mux[1]} = {s1}[0] ? {pay}[1023:0] : {sk[1]}[1023:0];']
    for i in range(2):
        L += [f'    always @(posedge clk) {sq[i]} <= {mux[i]}[1023:0];  // loc', f'    assign {sk[i]} = {sq[i]};']
    for i in range(2):
        L += [f"    ot_hdc_v41x_attn_staging #(.D(32), .NL(4), .SRAM_MACRO(1'b0), .TROWS(640)) {U}u_eng_g_stage2_u_stage{i} (", '    );']
    if land:
        L += [f'    {H["land"]} {G}land (.RD_DATA(x));']
    if pvq == 'narrow':
        L += [f'    {C.PVQ_NARROW} {G}pvq (.RD_DATA(y));']
    elif pvq == 'wide':
        L += [f'    {H["pvq"]} {G}pvq (.RD_DATA(y));']
    L += [f'    dsdv_svc_mem_ar #(.AW(3), .W(341)) {U}g_wqm_0_g_pc_0_u_wq_mem (', '    );']
    return '\n'.join(L) + '\nendmodule\n'


def test_helpers_and_steps_of_the_narrow_pvq_variant():
    s = bound_text()
    h = C.helpers(s)
    assert h == dict(pmem=1, pvq=0, land=1, stage=2, pvq_narrow=1)
    assert not MC.applies(s) and MC.closure_kind(s) == 'struct'
    assert C.predict_steps(s) == {'pmem', 'stage'}
    full = bound_text(pvq='wide')
    assert MC.applies(full) and MC.closure_kind(full) == 'class' and C.predict_steps(full) == set(C.STEPS)
    assert MC.closure_kind('module m; endmodule\n') is None


@pytest.mark.parametrize('G', ['g_u_rsv_06_u_u_att_', 'g_u_rsv_01_u_u_att_u_a_', 'g_u_rsv_05_u_u_u_att_u_a_', 'g_u_rsv_u_att_u_a_'])
def test_struct_closure_cuts_pmem_and_flips_staging(G):
    s = bound_text(G)
    closed, steps, rep = C.close_struct(s)
    assert steps == ['stage', 'pmem'] and rep['left_native'] == dict(land=1, pvq_narrow=1)
    assert closed.count('ot_t7_pmem_capture_v2 ' + G + 'pmem_capture (') == 1
    assert H['pmem'] not in closed and 'pmem_RD_DATA' not in closed
    assert closed.count("ot_hdc_v41x_attn_staging_fit #(.D(32), .NL(4), .SRAM_MACRO(1'b1), .TROWS(640))") == 2
    assert "SRAM_MACRO(1'b0)" not in closed
    assert H['land'] in closed and C.PVQ_NARROW in closed          # untouched helpers stay native
    assert s.split(');', 1)[0] == closed.split(');', 1)[0]


@pytest.mark.parametrize('old,new', [
    ('src_0f96741361b34e41097a_Y[511:0]));', 'src_0f96741361b34e41097a_Y[511:0]), .X(z));'),    # extra pmem port
    ("{1024{1'b0}}", "{1024{1'b1}}"),                                                          # other payload cone
    ('_stage1 (', '_stageX ('),                                                                # staging instance missing
    ('assign w_u_rsv_06_u_u_att_u_eng_driver_g_pskid_sk1_Q = ', 'assign w_u_rsv_06_u_u_att_u_eng_driver_g_pskid_sk1_Q = ~'),  # skid output
])
def test_any_cone_difference_refuses(old, new):
    s = bound_text()
    assert s.count(old) == 1
    with pytest.raises(C.ConeError):
        C.close_struct(s.replace(old, new))


def test_skid_reg_with_an_extra_reader_refuses():
    s = bound_text()
    s = s.replace('endmodule', '    assign w_peek = g_u_rsv_06_u_u_att_u_eng_driver_g_pskid_sk0_q[0];\nendmodule')
    with pytest.raises(C.ConeError, match='skid reg'):
        C.close_struct(s)


def test_plan_rows_follow_the_steps():
    rows = [dict(inst='u_bound.g_u_rsv_06_u_u_att_pmem_capture.b[0].s[0].ram'),
            dict(inst='u_bound.g_u_rsv_06_u_u_att_land_capture.g_w[0].g_b[0].ram'),
            dict(inst='u_bound.g_u_rsv_06_u_u_att_pvq_capture.b[0].s'),
            dict(inst='u_bound.u_u_rsv_06_u_u_att_u_eng_g_stage2_u_stage0.g_macro.g_fit.g_lane[0].u_mem'),
            dict(inst='u_bound.u_u_rsv_06_u_g_smt_u_tgt.g_bank[0].u_mem')]
    assert [C.plan_row_group(r['inst']) for r in rows] == ['pmem', 'land', 'pvq', 'stage', None]
    assert [r['inst'] for r in C.ghost_rows(rows, {'pmem', 'stage'})] == [rows[1]['inst'], rows[2]['inst']]
    assert C.ghost_rows(rows, set(C.STEPS)) == []
    raw = dict(partition_types=dict(t=dict(contents=list(rows))))
    assert C.derive_rows(raw, dict(t={'pmem', 'stage'})) == dict(t=[rows[1]['inst'], rows[2]['inst']])
    assert len(raw['partition_types']['t']['contents']) == 3


@pytest.fixture
def struct_macro_views():
    """The real macro views these two apply-kit paths resolve dynamically."""
    lefs = (
        'physical/asap7_memory_macros_v2/ot_sram_1r1w_160x265_m1_r0c0/ot_sram_1r1w_160x265_m1_r0c0.lef',
        'physical/asap7_memory_macros_v2/ot_sram_1r1w_256x256_m1_r0c0/ot_sram_1r1w_256x256_m1_r0c0.lef',
    )
    for lef in lefs:
        assert (MC.ROOT / lef).is_file(), f'missing struct closure test view {lef}'


def test_apply_kit_struct_path_lists_only_the_applied_children(tmp_path, struct_macro_views):
    bm = 's81p_svc_lo_dsdv_svc_rs__t3_bound'
    b = tmp_path / (bm + '.sv')
    b.write_text(bound_text(name=bm))
    (tmp_path / 'kit_rtl.f').write_text(str(b) + '\n')
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(bound_module=bm, bound_type='svc_lo_dsdv_svc_rs__t3', files=[str(b)])))
    rep = MC.apply_kit(tmp_path)
    assert rep['status'] == 'APPLIED' and rep['kind'] == 'struct' and rep['steps'] == ['stage', 'pmem']
    assert rep['macros_added'] == {'ot_sram_1r1w_160x265_m1_r0c0': 8, 'ot_sram_1r1w_256x256_m1_r0c0': 4}
    kr = json.loads((tmp_path / 'kit_rtl.json').read_text())
    names = [x.rsplit('/', 1)[-1] for x in kr['files']]
    assert 'ot_t7_pmem_capture_v2.sv' in names and 'ot_hdc_v41x_attn_staging_fit.sv' in names
    assert 'ot_t7_land_capture_v2.sv' not in names and 'ot_t7_pvq_capture_v2.sv' not in names
    assert (tmp_path / 'ot_t7_pmem_capture_v2.sv').read_bytes() == MC.struct_child('ot_t7_pmem_capture_v2.sv')
    assert 'ot_t7_pmem_capture_v2' in b.read_text() and set(kr['hard_macros']) == set(rep['macros_added'])
    assert MC.apply_kit(tmp_path)['status'] == 'APPLIED'          # receipt: idempotent, no second transform


def test_t2_uniform_pmem_mask_is_distributed_per_bank(tmp_path):
    ptype = C.PMEM_MASK_TREE_TYPE
    bm = f's81p_{ptype}_bound'
    bound = tmp_path / (bm + '.sv')
    source = bound_text(name=bm)
    mask = 'w_u_rsv_06_u_u_att_src_0f96741361b34e41097a_Y'
    assign = f"    assign {mask} = write_enable[0] ? {{512{{1'b1}}}} : {{512{{1'b0}}}};"
    uniform = source.replace('endmodule', assign + '\nendmodule')
    assert C.uniform_pmem_mask(uniform, mask + '[511:0]')
    assert not C.uniform_pmem_mask(uniform.replace(assign, assign.replace('512', '511', 1)), mask + '[511:0]')
    assert not C.uniform_pmem_mask(uniform.replace('endmodule', f'assign {mask}[0] = other;\nendmodule'), mask + '[511:0]')
    assert C.PMEM_MASK_TREE not in C.close_struct(uniform)[0]
    bound.write_text(uniform)
    (tmp_path / 'kit_rtl.f').write_text(str(bound) + '\n')
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(
        bound_module=bm, bound_type=ptype, files=[str(bound)],
        hard_macros={macro: {} for macro in C.STEP_MACROS['pmem'] | C.STEP_MACROS['stage']},
    )))
    rep = MC.apply_kit(tmp_path)
    assert rep['pmem_mask_tree'] == dict(banks=4, groups_per_bank=16, bits_per_group=16)
    child = tmp_path / (C.PMEM_MASK_TREE + '.sv')
    assert child.is_file() and C.PMEM_MASK_TREE in bound.read_text()
    assert not (tmp_path / 'ot_t7_pmem_capture_v2.sv').exists()
    rtl = child.read_text()
    assert '.w_mask_in(bank_mask)' in rtl and '.w_ce_in((wa[0]==bank)&&(|wm[256*slice+:256]))' in rtl
    assert (tmp_path / 'kit_rtl.f').read_text().splitlines()[1] == str(tmp_path / 'ot_hdc_v41x_attn_staging_fit.sv')
    assert str(child) in (tmp_path / 'kit_rtl.f').read_text().splitlines()


def test_apply_kit_struct_witness_difference_fails_and_leaves_the_kit(tmp_path):
    bm = 's81p_svc_lo_dsdv_svc_rs__t3_bound'
    b = tmp_path / (bm + '.sv')
    b.write_text(bound_text(name=bm).replace("{1024{1'b0}}", "{1024{1'b1}}"))
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(bound_module=bm, files=[str(b)])))
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    with pytest.raises(ValueError):
        MC.apply_kit(tmp_path)
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before


def test_macroghost_flags_rows_the_bound_cannot_have(tmp_path):
    rtl = tmp_path / 'bind' / 'rtl'
    rtl.mkdir(parents=True)
    (rtl / 's81p_svc_lo_dsdv_svc_rs__t3.sv').write_text(bound_text())
    (rtl / 's81p_svc_hi_dsdv_svc_rs__t1.sv').write_text(bound_text('g_u_rsv_01_u_u_att_u_a_', pvq='wide'))
    lef = dict(lef='x.lef')
    plan = tmp_path / 'plan.json'
    plan.write_text(json.dumps(dict(partition_types={
        'svc_lo_dsdv_svc_rs__t3': dict(contents=[
            dict(inst='u_bound.g_u_rsv_06_u_u_att_pmem_capture.b[0].s[0].ram', **lef),
            dict(inst='u_bound.g_u_rsv_06_u_u_att_pvq_capture.b[0].s', **lef),
            dict(inst='u_bound.u_u_rsv_06_u_u_att_g_wqm_0_g_pc_0_u_wq_mem.g_m[0].g_32.u_mem', **lef),
            dict(inst='u_bound.u_u_irg_03.g_land[0].u_mem', **lef)]),
        'svc_hi_dsdv_svc_rs__t1': dict(contents=[
            dict(inst='u_bound.g_u_rsv_01_u_u_att_u_a_pvq_capture.b[0].s', **lef)]),
        'no_bind_type': dict(contents=[dict(inst='u_bound.u_x.ram', **lef)])})))
    out = PG.check_macroghost(str(plan), str(tmp_path / 'bind'))
    fails = [x for x in out if x.startswith('FAIL MACROGHOST')]
    warns = [x for x in out if x.startswith('WARN MACROGHOST')]
    assert len(fails) == 1 and 'svc_lo_dsdv_svc_rs__t3: 1 placed' in fails[0] and 'pvq not closed' in fails[0]
    assert len(warns) == 1 and 'u_u_irg_03' in warns[0] and 'wq_mem' not in warns[0]
    assert PG.check_macroghost(str(plan), None) == [] and PG.check_macroghost(str(plan), str(tmp_path / 'none')) == []
    assert 'MACROGHOST' in PG.CLASSES


def test_apply_kit_struct_retypes_tr_cores_of_the_plan_type(tmp_path, monkeypatch, struct_macro_views):
    import s81_svc_hi4_att_fit as R9
    bm = 's81p_svc_lo_dsdv_svc_rs__t3_bound'
    b = tmp_path / (bm + '.sv')
    b.write_text(bound_text(name=bm))
    (tmp_path / 'kit_rtl.f').write_text(str(b) + '\n')
    (tmp_path / 'kit_rtl_sim.f').write_text(str(b) + '\n')
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(bound_module=bm, files=[str(b)])))
    rows = [dict(module=R9.TR_LOGICAL, physical_master='ot_tr_x%d' % i, params=dict(XOFF=8 * i)) for i in range(4)]
    typ = dict(contents=plan_contents('g_u_rsv_06_u_u_att_'), hard_cores=rows + [dict(module=R9.TR_LOGICAL, params=dict(XOFF=0)), dict(module='other', physical_master='m')])
    seen = {}
    def fake(source, t, tree, engine, expect):
        seen.update(engine=engine, expect=expect, tree=tree)
        assert 'ot_t7_pmem_capture_v2' in source
        return source + '// typed\n', {r['physical_master'] + '_bb.v': b'(* blackbox *)\n' for r in rows}
    monkeypatch.setattr(R9, 'typed_tr', fake)
    rep = MC.apply_kit(tmp_path, typ=typ, tree=tmp_path)
    assert seen == dict(engine='u_u_rsv_06_u_u_att_u_eng_g_tr_', expect=4, tree=tmp_path)
    assert rep['tr_typed'] == sorted('ot_tr_x%d_bb.v' % i for i in range(4)) and b.read_text().endswith('// typed\n')
    names = lambda p: [x.rsplit('/', 1)[-1] for x in p.read_text().split()]
    assert 'ot_tr_x0_bb.v' in names(tmp_path / 'kit_rtl.f') and 'ot_tr_x0_bb.v' not in names(tmp_path / 'kit_rtl_sim.f')
    assert 'ot_tr_x3_bb.v' in [x.rsplit('/', 1)[-1] for x in json.loads((tmp_path / 'kit_rtl.json').read_text())['files']]
    assert MC.tr_rows(dict(hard_cores=[dict(module=R9.TR_LOGICAL)])) == [] and MC.tr_rows(None) == []


def flat_bound(P='u_u_irg_03_', D=139, cite='35b4139a8c40_dsdv_idx_rg3.sv'):
    """a bound with the flat svc_lo reader (13 top-level dsdv_idx_rg2_m1k, J7/J8 bind form)"""
    W = 'w_' + P[2:]
    z8 = lambda n: "{{2{1'b0}}, %s[7:0]}" % n
    def inst(role, ra, wa, wd, re_='x_re[0]', we='x_we[0]'):
        return (f"    dsdv_idx_rg2_m1k #(.SRAM_MACRO(1'b1)) {P}{role} (\n        .ck(clk),\n        .ra({ra}),\n"
                f"        .rd({W}{role}_rd),\n        .re({re_}),\n        .wa({wa}),\n        .wd({wd}),\n        .we({we})\n    );")
    L = ['module s81p_svc_lo_dsdv_svc_rs__t3_bound(input clk);',
         f'    assign {W}x_Y = {W}y;  // structural_full/{cite}:12.1-12.9']
    for k in range(4):
        L.append(inst('g_land_%d_u_h0' % k, f'{W}h0r{k}[9:0]', f'{W}lwa{k}[9:0]', f'{W}lwd{k}[255:0]'))
        L.append(inst('g_land_%d_u_h1' % k, z8(f'{W}c_row'), f'{W}lwa{k}[9:0]', f'{W}lwd{k}[255:0]'))
    for k in range(2):
        L.append(inst('g_lm_%d_u_mem' % k, z8(f'{W}lfr'), z8(f'{W}lfw'), f'{W}lfd[255:0]'))
    L.append(inst('u_iq', f'{W}iqr[9:0]', f'{W}iqw[9:0]', "{{221{1'b0}}, %siqd[34:0]}" % W))
    L.append(inst('u_sq', f'{W}sqr[9:0]', f'{W}sqw[9:0]', "{{217{1'b0}}, %ssqd[38:0]}" % W))
    L += [f'    wire [255:0] {W}u_mq_rd;', f"    assign {W}mqra_Y = {W}mw_Q[9:0] - 10'b{D:010b};",
          inst('u_mq', f'{W}mqra_Y[9:0]', f'{W}mw_Q[9:0]', "{{233{1'b0}}, %smqd[22:0]}" % W, "1'b1", "1'b1"),
          f'    assign {W}use = {W}u_mq_rd[22:0];', 'endmodule']
    return '\n'.join(L) + '\n'


@pytest.fixture
def idx_source_tree():
    """Keep the proven reader sources in the sparse structural-test tree."""
    source_dir = MC.ROOT / 'physical/die_plan/s81/bind/source_modules/portfix178'
    assert (source_dir / 'dsdv_idx_rg3.sv').is_file()
    assert (source_dir / 'dsdv_idx_rg3_nq_native.sv').is_file()
    assert (source_dir / 'dsdv_idx_rg3_nq.sv').is_file()
    return MC.ROOT


@pytest.mark.parametrize('P,D,T', [('u_u_irg_03_', 139, 12), ('u_u_irg_07_u_rg3_', 139, 12), ('u_u_irg_01_', 123, 0)])
def test_flat_idx_fit_retypes_the_13_reader_memories(P, D, T, idx_source_tree):
    import s81_svc_idx_fit as IDX
    cite = ('797dbb85dc12_dsdv_idx_rg3_nq_native.sv' if 'u_rg3' in P else '35b4139a8c40_dsdv_idx_rg3.sv')
    b = flat_bound(P, D, cite)
    out, n, mac, rep = IDX.fit_flat(b, idx_source_tree)
    assert n == 13 and mac == IDX.MACROS and rep['mq_depth'] == D and rep['mq_tail'] == T and rep['prefix'] == P
    assert 'dsdv_idx_rg2_m1k' not in out
    assert out.count("dsdv_idx_fit_mem #(.SRAM_MACRO(1'b1), .WORDS(768), .BITS(256)) %sg_land_" % P) == 4
    assert out.count("dsdv_idx_fit_mem #(.SRAM_MACRO(1'b1), .WORDS(256), .BITS(256))") == 6
    assert "dsdv_idx_fit_mem #(.SRAM_MACRO(1'b1), .WORDS(128), .BITS(23)) %su_mq (" % P in out
    W = 'w_' + P[2:]
    if T:
        assert f"wire [9:0] {P}mq_ra_fit = {W}mw_Q[9:0] - 10'd127;" in out and f'.ra({P}mq_ra_fit)' in out
        assert f'reg [{23 * T - 1}:0] {P}mq_sh;' in out and f"assign {W}u_mq_rd = {{{{233{{1'b0}}}}, {P}mq_sh[{23 * T - 1} -: 23]}};" in out
    else:
        assert 'mq_ra_fit' not in out and f'.rd({W}u_mq_rd)' in out
    assert IDX.fit_flat('module m; endmodule\n', idx_source_tree) == ('module m; endmodule\n', 0, {}, None)


@pytest.mark.parametrize('old,new,why', [
    ("{{2{1'b0}}, w_u_irg_03_lfr[7:0]}", 'w_u_irg_03_lfr[9:0]', '8-bit'),
    ("{{217{1'b0}}, ", "{{216{1'b0}}, ", 'wd is not zero'),
    ("10'b0010001011", "10'b0010010000", '>= 144'),
    ('structural_full/35b4139a8c40_dsdv_idx_rg3.sv', 'structural_full/35b4139a8c40_other.sv', 'provenance'),
    ('u_u_irg_03_u_iq (', 'u_u_irg_03_u_iqx (', 'reader roles'),
])
def test_flat_idx_fit_refuses_any_netlist_difference(old, new, why, idx_source_tree):
    import s81_svc_idx_fit as IDX
    b = flat_bound()
    assert old in b
    with pytest.raises(ValueError, match=why):
        IDX.fit_flat(b.replace(old, new), idx_source_tree)


# ---- WR_DATA structural root (S10-SVC 12-03): the name test of pmem_struct replaced by a flop-Q check ----
WD_Q = "wire [511:0] q;\nreg [511:0] r;\nassign q = r;\nalways @(posedge clk) r <= d;\n"
def wd_mid(rhs, w=513): return "wire [%d:0] m;\nassign m = %s;\n" % (w - 1, rhs)
def test_wd_direct(): assert C.flop_root(WD_Q, 'q[511:0]', 512) == 'q'
def test_wd_alias_concat_chain():
    s = WD_Q + "wire [804:0] c;\nwire [804:0] c2;\nassign c = {h[290:0], v[0], q[511:0], u[0]};\nassign c2 = c[804:0];\n"
    assert C.flop_root(s, 'c2[512:1]', 512) == 'q'
@pytest.mark.parametrize('src,expr', [
    (WD_Q + wd_mid('q & x', 512), 'm[511:0]'),                                              # logic cell
    (WD_Q + wd_mid("s[0] ? q : z", 512), 'm[511:0]'),                                       # mux
    (WD_Q + wd_mid('~q', 512), 'm[511:0]'),                                                 # inverter
    (WD_Q.replace('always @(posedge clk) r <= d;', 'always @(*) if (en) r <= d;'), 'q[511:0]'),   # latch
    (WD_Q.replace('posedge clk', 'negedge clk'), 'q[511:0]'),
    (WD_Q + "always @(posedge clk) r <= e;\n", 'q[511:0]'),                             # two drivers
    (WD_Q + wd_mid('{x[0], q[510:0], u[0]}'), 'm[512:1]'),                                  # mixed root
    (WD_Q + wd_mid('{q[255:0], q[511:256], u[0]}'), 'm[512:1]'),                            # reordered
    (WD_Q + wd_mid('{q[511:0], u[0]}'), 'm[511:0]'),                                        # shifted by one
    (WD_Q, 'q[255:0]'),                                                                  # partial width
    ("wire [511:0] q;\n", 'q[511:0]'),                                                # cell / undriven net
])
def test_wd_rejects(src, expr):
    with pytest.raises(C.ConeError):
        C.flop_root(src, expr, 512)

# A root flop with an async reset block is REJECTED: the accepted form is exactly one `always @(posedge clk) r <= d;`.
# Reason: PMEM write data is a plain datapath register (no reset) in both the sealed RTL and the K stages (data fields of g_attk are
# not reset); a reset form would mean a different net (a control field) reached WR_DATA.  Netlist spelling of the reset form as bind
# writes it: two assignments to r (reset value and data).
def test_async_reset_flop_rejected():
    s = WD_Q.replace('always @(posedge clk) r <= d;', "always @(posedge clk or negedge rn)\n        if (!rn[0]) r <= 512'b0; else r <= d;")
    with pytest.raises(C.ConeError):
        C.flop_root(s, 'q[511:0]', 512)


def test_wd_rejects_async_reset_flop():
    """a flop in the async-reset always form is refused (documented in flop_root)"""
    src = ("wire [511:0] q;\nreg [511:0] r;\nassign q = r;\n"
           "always @(posedge clk or negedge rn)\n    if (!rn) r <= 512'd0; else r <= d;\n")
    with pytest.raises(C.ConeError):
        C.flop_root(src, 'q[511:0]', 512)


def test_wd_pmem_struct_accepts_renamed_flop_and_rejects_gate():
    """pmem_struct on the test bound: a WR_DATA net that misses the witness name passes only when it is one flop's Q"""
    base = bound_text()
    old = 'w_u_rsv_06_u_u_att_src_a522b67e2f8d4c0856fd_Q[511:0]'
    assert base.count(old) == 1
    flop = ("    wire [511:0] wd_q;\n    reg [511:0] wd_r;\n    assign wd_q = wd_r;\n    always @(posedge clk) wd_r <= wd_d;\n"
            "    wire [0:0] wd_v;\n    wire [512:0] wd_c;\n    assign wd_c = {wd_q[511:0], wd_v};\n")
    head, rest = base.split('\n', 1)
    renamed = head + '\n' + flop + rest.replace(old, 'wd_c[512:1]')
    assert 'ot_t7_pmem_capture_v2' in C.pmem_struct(renamed)
    gated = renamed.replace('assign wd_c = {wd_q[511:0], wd_v};', 'assign wd_c = {wd_q[511:0] & wd_en, wd_v};')
    with pytest.raises(C.ConeError, match='WR_DATA'):
        C.pmem_struct(gated)


# ---------------------------------------------------------------- OT_SVC_EIX (SVC-RTL 12-25): register stages behind the memory word
def eix_text(G='g_u_rsv_06_u_u_att_', hop=False, **k):
    """bound_text with three stages of 1,036 bits (the memory word is the low 1,024) between the word select and the skid registers"""
    s, P = bound_text(G, **k), 'w_' + G[2:]
    pay, packed = P + '785_Y', P + 'src_fbec4fd5cfde05d7eac1_Y'
    old = f'    assign {pay} = {packed}[1023:0];'
    assert s.count(old) == 1
    d = f'{{{P}other_Q[11:0], {packed}[1023:0]}}'
    L = []
    if hop:
        L += [f'    wire [1035:0] {P}cat_Y;', f'    assign {P}cat_Y = {d};  // loc']
        d = f'{P}cat_Y[1035:0]'
    for i in range(1, 4):
        L += [f'    reg [1035:0] {G}st{i}_q;', f'    wire [1035:0] {P}st{i}_Q;', f'    assign {P}st{i}_Q = {G}st{i}_q;',
              f'    always @(posedge clk) {G}st{i}_q <= {d};  // loc']
        d = f'{P}st{i}_Q[1035:0]'
    return s.replace(old, '\n'.join(L) + f'\n    assign {pay} = {P}st3_Q[1023:0];')


PREFIXES = ['g_u_rsv_06_u_u_att_', 'g_u_rsv_01_u_u_att_u_a_', 'g_u_rsv_u_att_u_a_']


def plan_contents(G):
    return ([dict(lef='x', inst=f'u_bound.{G}pmem_capture.b[{b}].s[{s}].ram') for b in range(2) for s in range(2)]
            + [dict(lef='x', inst=f'u_bound.u_{G[2:]}u_eng_g_stage2_u_stage{i}.g_macro.g_fit.g_lane[{k}].u_mem') for i in range(2) for k in range(4)]
            + [dict(lef='x', inst=f'u_bound.u_{G[2:]}u_sw_mem.g_b[0].g_m[0].u_mem')])


@pytest.mark.parametrize('hop', [False, True])
@pytest.mark.parametrize('G', PREFIXES)
def test_eix_word_moves_into_the_macros_registered_read(G, hop):
    s, P = eix_text(G, hop), 'w_' + G[2:]
    closed, steps, rep = C.close_struct(s)
    assert steps == ['stage', 'pmem'] and C.closed_pmem(closed) == (C.PMEM_STAGE, C.PMEM_STAGE)
    assert closed.count(f'{C.PMEM_STAGE} {G}pmem_capture (') == 1 and H['pmem'] not in closed and 'pmem_RD_DATA' not in closed
    assert f'reg [1035:1024] {G}st1_q;' in closed and f'assign {P}st1_Q = {{{G}st1_q, {P}pmem_capture_Q[1023:0]}};' in closed
    want = f'{P}cat_Y[1035:1024]' if hop else f'{P}other_Q[11:0]'
    assert f'always @(posedge clk) {G}st1_q <= {{{want}}};' in closed
    for keep in (f'reg [1035:0] {G}st2_q;', f'reg [1023:0] {G}u_eng_driver_g_pskid_sk0_q;', f'{G}st3_q <= {P}st2_Q[1035:0];'):
        assert keep in closed                                      # the later stages and the skid registers stay flops
    assert f".pstep({P}765_Y[1:0]), .owner({P}768_Y[0])" in closed
    assert C.check_macros(closed, plan_contents(G), 't') == dict(pmem=4, stage=8)


@pytest.mark.parametrize('old,new', [
    ('g_u_rsv_06_u_u_att_st1_q <= {', 'g_u_rsv_06_u_u_att_st1_q <= ~{'),                                    # logic before the stage
    ('always @(posedge clk) g_u_rsv_06_u_u_att_st1_q', 'always @(negedge clk) g_u_rsv_06_u_u_att_st1_q'),
    ('always @(posedge clk) g_u_rsv_06_u_u_att_st1_q', 'always @(posedge clk) if (en) g_u_rsv_06_u_u_att_st1_q'),
    ('st1_q <= {w_u_rsv_06_u_u_att_other_Q[11:0], w_u_rsv_06_u_u_att_src_fbec4fd5cfde05d7eac1_Y[1023:0]}',
     'st1_q <= {w_u_rsv_06_u_u_att_src_fbec4fd5cfde05d7eac1_Y[1023:0], w_u_rsv_06_u_u_att_other_Q[11:0]}'),  # not the low part
    ('src_fbec4fd5cfde05d7eac1_Y[1023:0]}', 'src_fbec4fd5cfde05d7eac1_Y[1022:0]}'),                          # a bit short
    ('endmodule', '    assign peek = w_u_rsv_06_u_u_att_src_fbec4fd5cfde05d7eac1_Y[0];\nendmodule'),        # second reader of the word
    ('endmodule', '    assign peek = g_u_rsv_06_u_u_att_st1_q[1030];\nendmodule'),                          # second reader of the stage
    ("{1024{1'b0}}", "{1024{1'b1}}"),
])
def test_eix_any_cone_difference_refuses(old, new):
    s = eix_text()
    assert s.count(old) == 1
    with pytest.raises(C.ConeError):
        C.close_struct(s.replace(old, new))


@pytest.mark.parametrize('bit', [0, 1030])                                # a word bit, a bit of the other field
def test_eix_second_reader_of_the_wire_between_word_and_stage_refuses(bit):
    """the wire keeps its name after the cut and its word bits are tied to 0: only the reader count sees a second reader"""
    s = eix_text(hop=True).replace('endmodule', f'    assign peek = w_u_rsv_06_u_u_att_cat_Y[{bit}];\nendmodule')
    with pytest.raises(C.ConeError, match=r'cat_Y: 2 readers, want the one stage register'):
        C.close_struct(s)


# the forms bind.py writes for the T29 slices (svc_hi t6, 12-25): OT_SVC_MWX stages are kept register modules, a (* keep *) register keeps its
# attribute, the step is a field of a stage word, and the memory word passes a plain alias before the concatenation in front of the stage
def kreg(i, d, q, W=512, R=0, mod='ot_hdc_v41x_kreg', clk='clk', rst="1'b1"):
    return f"    {mod} #(.R({R}), .W({W})) {i} (\n        .clk({clk}),\n        .d({d}),\n        .q({q}),\n        .rst_n({rst})\n    );\n"


def real_text(wdata=None, eix=True, stage=kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q')):
    G = PREFIXES[0]
    P = 'w_' + G[2:]
    s = eix_text(G, hop=True) if eix else bound_text(G)
    wd = re.search(r'\.WR_DATA\((\S+?)\)', s)[1]
    s = s.replace(f'.WR_DATA({wd})', '.WR_DATA(mw_b[511:0])')
    s = s.replace(f"{P}765_Y[1:0] == 2'b10", "lx_word_Y[45:44] == 2'b10")
    wires = ('    wire [511:0] mw12_q;\n    wire [511:0] mw13_q;\n    wire [511:0] mw_a;\n    wire [511:0] mw_b;\n    assign mw_a = '
             + (wdata or 'mw13_q[511:0]') + ';\n    assign mw_b = mw_a[511:0];\n' + kreg('u_mw12', 'mw11[511:0]', 'mw12_q') + stage)
    if eix:
        packed = P + 'src_fbec4fd5cfde05d7eac1_Y'
        s = s.replace(f'{packed}[1023:0]}};', f'{P}962_Y[1023:0]}};').replace(f'reg [1035:0] {G}st1_q;', f'(* keep *) reg [1035:0] {G}st1_q;')
        wires += f'    wire [1023:0] {P}962_Y;\n    assign {P}962_Y = {packed}[1023:0];\n'
    return s.replace('endmodule', wires + 'endmodule')


def test_real_bind_form_is_closed():
    G = PREFIXES[0]
    closed, steps, _ = C.close_struct(real_text())
    assert steps == ['stage', 'pmem'] and C.closed_pmem(closed) == (C.PMEM_STAGE, C.PMEM_STAGE)
    assert '.pstep(lx_word_Y[45:44])' in closed and '.wd(mw_b[511:0])' in closed
    assert f'(* keep *) reg [1035:1024] {G}st1_q;' in closed and closed.count(kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q')) == 1
    assert C.check_macros(closed, plan_contents(G), 't') == dict(pmem=4, stage=8)


def test_old_skid_form_stays_the_skid_form():
    """the same write stages without OT_SVC_EIX: the skid registers read the word's alias, so the capture child takes them over"""
    closed = C.close_struct(real_text(eix=False))[0]
    assert C.closed_pmem(closed) == (C.PMEM_CAPTURE, C.PMEM_CAPTURE) and 'g_pskid_sk0_q' not in closed and C.PMEM_STAGE not in closed


@pytest.mark.parametrize('eix', [False, True])
def test_word_read_by_the_skid_and_by_a_stage_refuses(eix):
    """neither form may be chosen when the word feeds both: an alias more on the skid form, a skid reader more on the stage form"""
    G = PREFIXES[0]
    P = 'w_' + G[2:]
    extra = f'    wire [1023:0] {P}77_Y;\n    assign {P}77_Y = {P}src_fbec4fd5cfde05d7eac1_Y[1023:0];\n'
    if eix:
        extra += f'    assign {P}78_Y = sel_Y[0] ? {P}77_Y[1023:0] : {P}u_eng_driver_g_pskid_sk0_Q[1023:0];\n'
    with pytest.raises(C.ConeError):
        C.close_struct(real_text(eix=eix).replace('endmodule', extra + 'endmodule'))


@pytest.mark.parametrize('wdata', [
    '{mw13_q[511:2], mw13_q[0], mw13_q[1]}',                    # one bit swapped with its neighbour
    '{mw13_q[511:301], mw12_q[300], mw13_q[299:0]}',            # one bit from the stage before
    'mw13_q[511:0] & {512{en}}',                                # logic between the stage and the memory
    '~mw13_q[511:0]',
    'mw13_q[510:0]',
])
def test_write_data_must_be_the_stage_bit_by_bit(wdata):
    with pytest.raises(C.ConeError, match='WR_DATA'):
        C.close_struct(real_text(wdata))


@pytest.mark.parametrize('stage', [
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', R=1, rst='rst_n'),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', R=1),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', rst='rst_n'),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', rst='ub_133'),    # a pin the bind left unbound: that netlist has bind errors
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', clk='clk_b'),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', W=511),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q', mod='ot_some_latch'),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q[511:0]'),
    kreg('u_mw13', 'mw12_q[511:0]', 'mw13_q') + kreg('u_mw13b', 'mw12_q[511:0]', 'mw13_q'),
    '',                                                         # no driver at all
])
def test_only_a_plain_register_module_counts_as_a_stage(stage):
    with pytest.raises(C.ConeError, match='WR_DATA'):
        C.close_struct(real_text(stage=stage))


@pytest.mark.parametrize('old,new', [
    ("lx_word_Y[45:44] == 2'b10", "lx_word_Y[46:44] == 2'b10"),              # not the 2-bit step
    ("962_Y = w_u_rsv_06_u_u_att_src_fbec4fd5cfde05d7eac1_Y[1023:0]", "962_Y = ~w_u_rsv_06_u_u_att_src_fbec4fd5cfde05d7eac1_Y[1023:0]"),
    ('endmodule', '    assign peek = w_u_rsv_06_u_u_att_962_Y[5];\nendmodule'),
    ('(* keep *) reg [1035:0]', '(* blackbox *) reg [1035:0]'),
])
def test_real_bind_form_any_difference_refuses(old, new):
    s = real_text()
    assert s.count(old) == 1
    with pytest.raises(C.ConeError):
        C.close_struct(s.replace(old, new))


def test_macro_check_wants_the_plan_rows_and_no_native_memory():
    G = PREFIXES[0]
    closed = C.close_struct(eix_text())[0]
    rows = plan_contents(G)
    with pytest.raises(C.ConeError, match=r'svc_x: pmem: expected 4 macros from the plan row, found 0.*1 native memories left'):
        C.check_macros(C.stage_struct(eix_text()), rows, 'svc_x')           # the P memory not converted
    with pytest.raises(C.ConeError, match=r'svc_x: pmem: expected 3 macros from the plan row, found 4'):
        C.check_macros(closed, rows[1:], 'svc_x')                           # the plan holds one macro less
    one_stage = closed.replace('u_eng_g_stage2_u_stage1 (', 'u_eng_gone (', 1).replace('attn_staging_fit #', 'attn_staging_none #', 1)
    with pytest.raises(C.ConeError, match=r'svc_x: stage: expected 8 macros from the plan row, found 4'):
        C.check_macros(one_stage, rows, 'svc_x')                            # a staging memory is missing
    with pytest.raises(C.ConeError, match='1 native memories left'):
        C.check_macros(closed.replace('endmodule', f"    {H['pmem']} g_second (.RD_DATA(z));\nendmodule"), rows, 'svc_x')
    with pytest.raises(C.ConeError, match=r'pmem: expected 0 macros from the plan row, found 4'):
        C.check_macros(closed, [], 'svc_x')                                 # the plan row holds no such memory
    moved = [dict(r, inst=r['inst'].replace('_06_', '_07_')) for r in rows]
    with pytest.raises(C.ConeError, match='missing'):
        C.check_macros(closed, moved, 'svc_x')                              # right number, other instance names
    assert C.check_macros('module m; endmodule\n', [], 'svc_x') == dict(pmem=0, stage=0)


@pytest.mark.parametrize('ptype', ['svc_lo_dsdv_svc_rs__t3', C.PMEM_MASK_TREE_TYPE])
def test_apply_kit_eix(tmp_path, struct_macro_views, ptype):
    bm = f's81p_{ptype}_bound'
    b = tmp_path / (bm + '.sv')
    mask = 'w_u_rsv_06_u_u_att_src_0f96741361b34e41097a_Y'
    s = eix_text(name=bm).replace('endmodule', f"    assign {mask} = we_Q[0] ? {{512{{1'b1}}}} : {{512{{1'b0}}}};\nendmodule")
    b.write_text(s)
    (tmp_path / 'kit_rtl.f').write_text(str(b) + '\n')
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(bound_module=bm, bound_type=ptype, files=[str(b)])))
    before = {p.name: p.read_bytes() for p in tmp_path.iterdir()}
    with pytest.raises(C.ConeError, match=ptype):                           # one macro row missing: stop, kit untouched
        MC.apply_kit(tmp_path, typ=dict(contents=plan_contents(PREFIXES[0])[1:]))
    assert {p.name: p.read_bytes() for p in tmp_path.iterdir()} == before
    rep = MC.apply_kit(tmp_path, typ=dict(contents=plan_contents(PREFIXES[0])))
    child = C.PMEM_STAGE_TREE if ptype == C.PMEM_MASK_TREE_TYPE else C.PMEM_STAGE
    assert rep['status'] == 'APPLIED' and rep['macro_check'] == dict(pmem=4, stage=8)
    assert rep['macros_added'] == {'ot_sram_1r1w_160x265_m1_r0c0': 8, 'ot_sram_1r1w_256x256_m1_r0c0': 4}
    names = [x.rsplit('/', 1)[-1] for x in json.loads((tmp_path / 'kit_rtl.json').read_text())['files']]
    assert child + '.sv' in names and 'ot_t7_pmem_capture_v2.sv' not in names
    text = (tmp_path / (child + '.sv')).read_text()
    assert text.count('module ' + child + '(') == 1 and ('u_mask_group' in text) == (child == C.PMEM_STAGE_TREE)


def test_apply_kit_without_native_memories_still_wants_the_plan_rows(tmp_path):
    bm = 's81p_svc_hi_dsdv_svc_rs__t1_rs_bound'
    (tmp_path / (bm + '.sv')).write_text(f'module {bm}(input clk);\nendmodule\n')
    (tmp_path / 'kit_rtl.json').write_text(json.dumps(dict(bound_module=bm, bound_type='svc_hi_dsdv_svc_rs__t1_rs', files=[])))
    assert MC.apply_kit(tmp_path, typ=dict(contents=[])) == dict(status='NOT_APPLICABLE')
    with pytest.raises(C.ConeError, match='svc_hi_dsdv_svc_rs__t1_rs: pmem: expected 4'):
        MC.apply_kit(tmp_path, typ=dict(contents=plan_contents(PREFIXES[2])))


STAGE_TB = """`timescale 1ns/1ps
module tb;
  reg clk = 0; always #1 clk = ~clk;
  reg [8:0] pr = 0, pw = 0; reg [1:0] ph = 0; reg ow = 0, we = 0; reg [511:0] wd = 0;
  reg [511:0] mem [0:511]; reg [1023:0] want; wire [1023:0] got; integer i, bad = 0, same = 0; reg [31:0] r;
  wire [8:0] pr1 = pr + 9'd1;
  ot_t7_pmem_stage_v1 dut(.clk(clk), .pr(pr), .wa(pw), .pstep(ph), .owner(ow), .wd(wd), .wm({512{we}}), .q(got));
  always @(posedge clk) begin                         // the flop form: word select in front of the stage register
    want <= ow ? {ph == 2'd2 ? mem[pr1] : {512{1'b1}}, mem[pr]} : 1024'd0;
    if (we) mem[pw] <= wd;
  end
  initial begin
    for (i = 0; i < 1500; i = i + 1) begin
      @(negedge clk);
      if (i > 513) begin if (got !== want) bad = bad + 1; end
      r = $random; we = i < 512 || r[0]; pr = r[1] ? pr + r[3:2] : r[12:4]; pw = i < 512 ? i : r[13] ? pr + r[14] : r[23:15];
      ph = r[24] ? 2'd2 : r[26:25]; ow = r[28:27] != 0; wd = {16{$random}} ^ {8{r, ~r}};
      if (i > 512 && we && (pw == pr || (ph == 2 && pw == pr + 9'd1))) same = same + 1;
    end
    $display("BAD %0d SAMEROW %0d", bad, same); $finish;
  end
endmodule
"""


@pytest.mark.skipif(not shutil.which('iverilog'), reason='iverilog not installed')
@pytest.mark.parametrize('old,new', [
    (None, None), ('hi_1<=owner&&!two', 'hi_1<=!two'), ("pstep==2'd2", "pstep!=2'd0"), ("{7'd0,pr[0]}", "8'd0"),
    ('.rd_out(q)', '.rd_out(q0)'),                    # with the line below: a row written at the edge gives its NEW word
])
def test_stage_child_equals_the_flop_stage(tmp_path, old, new):
    t = MC.struct_child(C.PMEM_STAGE + '.sv').decode()
    if old:
        assert t.count(old) == 1
        t = t.replace(old, new)
        if 'q0' in new:
            t = t.replace('  wire[255:0]q;', '  wire[255:0]q,q0;reg h;reg[255:0]d;always@(posedge clk)begin h<=(wa[0]==bank)&&wm[0]&&'
                          '(wa[8:1]==(bank==0?even_a:odd_a));d<=wd[256*slice+:256];end assign q=h?d:q0;')
    (tmp_path / 'c.sv').write_text(t)
    (tmp_path / 'tb.sv').write_text(STAGE_TB)
    ram = 'ot_sram_1r1w_256x256_m1_r0c0'
    subprocess.run(['iverilog', '-g2012', '-o', str(tmp_path / 'x'), '-s', 'tb', str(tmp_path / 'tb.sv'), str(tmp_path / 'c.sv'),
                    str(MC.ROOT / 'physical/asap7_memory_macros_v2' / ram / (ram + '.v'))], check=True)
    out = subprocess.run(['vvp', str(tmp_path / 'x')], check=True, capture_output=True, text=True).stdout
    bad, same = int(out.split('BAD ')[1].split()[0]), int(out.split('SAMEROW ')[1].split()[0])
    assert same > 80 and (bad == 0) == (old is None), out
