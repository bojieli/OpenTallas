#!/usr/bin/env python3
"""KV-COSIM-P 2026-12-03: images, builds and runs of the MU pair control-plane co-simulation (tb_mu_pair.sv).
    run_pair.py --work DIR prep|build|run RUN...  --kvin DIR (bench_events.txt / bench_starts.txt of the record's image)
    run_pair.py --work DIR rec --record DIR --cimg SVH --kviamap HEX --events TXT[.gz]      (KV-PERIOD-C, as bound:
        no parameter or constant override; images only from the record directory and the committed files named here; the KV
        end is the bound tile qkd_d2d_cal_seq_pin_bc4; writes WORK/manifest.json, which check_pair.py --manifest audits)
        --kv-record DIR       the record the KV die is bound to (target images, link boot words, KV master TXDP, starts);
                              default = --record. A different directory is a ONE-SIDED rebind (the compute side keeps
                              --record / --cimg).
        The die-to-die link (mu_pair_link.sv) is part of rec mode; --no-link (the pre-12-05 vehicle) is an override.
        --ctl-compute-period P  CONTROL only: the compute die's include (face T END and sequencer) with period P
        --qc-fdi 1            the bound QC die's one glue station on each compute FDI crossing (recorded as an override)
        --epb N               CONTROL only: package edges of the forwarded epoch strobe (declared 11)
        --ctl-face-period P   CONTROL only: face T END (and the face's include copy used by the ROM build) = P while both
        sequencers keep the committed constants; recorded as an override, can never give a PASS verdict
Binaries: nu4_asb (D2D period of the bound images), nu4_aln (both D2D sequencers' PERIOD = frame T), nu1_aln (C2).
Face ROM (tools/qwen_split/sys_face_image.py build): program = record link/dv/program.memh unchanged (its DW5 / DW6 hold the boot context record), T = the record's user0_face_starts.json (stage starts, L flag on stages 1..36, token-run mark at
GO_OFS, END at the period), L = qc_prog_roms.l_pattern on link/pair_calendar.json (compiler KVSLOT / VIS) plus a
BENCH-BOOKED 32-beat QSLOT burst Q_LEAD edges before the link calendar's q data slots (no compiler producer on main),
E = rtl/test/qwen_split/sys_face_bench_events.json (bench)."""
import argparse, gzip, hashlib, json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path[:0] = [str(ROOT / 'tools'), str(ROOT / 'tools/qwen_split'), str(ROOT / 'tools/qwen_layerbench')]
import sys_face_image as SFI                    # noqa: E402
import qc_prog_roms as QC                       # noqa: E402

REC = ROOT / 'results/rtl/kv_img_mu833_1203_f5link'
D2D = ROOT / 'rtl/qwen_sys/d2d_static_20261015'
QCSVH = D2D / 'd2d_cal_image_qc_pair.svh'
T_FRAME, H = 293439, 1467195
Q_LEAD = 40
PERIODS = dict(asb=293376, aln=T_FRAME)
EP = 4000


def sv_int(p, n):
    return int(re.search(rf'{n} = (\d+)', p.read_text()).group(1))


def set_period(text, p):
    out, n = re.subn(r'(D2D_TOKEN_PERIOD = )\d+', rf'\g<1>{p}', text)
    assert n == 1
    return out


def face_events(cal, period, mut):
    S = cal['die_stages']
    face = json.loads((REC / 'link/dv/user0_face_starts.json').read_text())
    T = [(3, 5, 128)]
    for x in face:
        st = x['stage']
        flag = 64 if 1 <= st <= 36 else 0
        c = 3 + x['cycle']
        if mut and st == 5:
            c += 1                              # C3: L5 start one edge late
        if mut and st == 7:
            flag = 0                            # C3: L7 L-calendar start removed
        T.append((c, 0, st | flag))
    T.append((period, 1, 4))
    ev = dict(first_token=sv_int(QCSVH, 'D2D_FIRST_TOKEN') - 3, T=T)
    starts = {1: cal['program']['layers'][0]['start'], 0: 0}
    for name, seg in (('L0', 1), ('L1', 0)):
        pat = QC.l_pattern(cal['messages'], seg, starts[seg], S, 8)
        q = sorted(m['cyc'] for m in cal['messages'] if m.get('seg', 0) == seg and m['src'] == 'C' and m['tx_port'] == 0 and m['kind'] == 2)[:32]
        first = q[0] - starts[seg] - Q_LEAD
        ev[name] = sorted(pat + [[first + i, 2, i] for i in range(32)])
    ev['E'] = json.loads((ROOT / 'rtl/test/qwen_split/sys_face_bench_events.json').read_text())['E']
    return ev


def prep(work):
    cal = json.loads((REC / 'link/pair_calendar.json').read_text())
    w = [int(x, 16) for x in (REC / 'link/dv/program.memh').read_text().split()]
    prog = list(w)                                  # DW5 / DW6 (filler boot context record) already set by the record
    assert prog[1023] == 0                          # bench: the XPF1 footer the face's program ledger needs (PW1023 unused
    prog[1023] = (0x58504631 << 32) | (1 << 12) | (1 << 6) | (1 << 2) | 2      # by the calendar), as bench_program()
    for name, per, mut in (('asb', PERIODS['asb'], False), ('aln', PERIODS['aln'], False), ('mut', PERIODS['aln'], True)):
        d = work / f'rom_{name}'; d.mkdir(parents=True, exist_ok=True)
        img = d / 'd2d_img.svh'; img.write_text(set_period(QCSVH.read_text(), per))
        ev = face_events(cal, per, mut)
        rows, rec = SFI.build(ev, prog, str(img))
        (d / 'sys_face_cfg.viamap.hex').write_text(SFI.viamap(rows))
        (d / 'program.memh').write_text(''.join(f'{x:016x}\n' for x in prog))
        (d / 'qfd_tt_ctlm_opseg.viamap.hex').write_text((REC / 'link/dv/qfd_tt_ctlm_opseg.viamap.hex').read_text())
        (d / 'sys_face_image.json').write_text(json.dumps(dict(events=ev, entries={k: len(v) for k, v in rec['calendars'].items()},
                                                               l_contexts=rec['l_contexts'], period=per), indent=1))
        print('rom', name, {k: len(v) for k, v in rec['calendars'].items()})
        if name == 'aln':                           # C2: the NU 1 OPSEG 0 reference takes no boot context record
            sd = work / 'rom_solo'; sd.mkdir(exist_ok=True)
            sp = prog[:1029] + [0, 0] + prog[1031:]
            srows, _ = SFI.build(ev, sp, str(img))
            (sd / 'sys_face_cfg.viamap.hex').write_text(SFI.viamap(srows))
            (sd / 'program.memh').write_text(''.join(f'{x:016x}\n' for x in sp))
            (sd / 'qfd_tt_ctlm_opseg.viamap.hex').write_text((REC / 'link/dv/qfd_tt_ctlm_opseg.viamap.hex').read_text())


CSEQ = 'rtl/qwen_split/qfd_sysface_cseq_single.sv'
LINK = ['rtl/lib/ot_rst_pipe.sv', 'rtl/qwen_sys/split_20261014/ot_qwen_crc_parallel.sv',
        'rtl/qwen_sys/split_20261014/ot_qwen_static_slot_link.sv', 'rtl/qwen_sys/split_20261014/ot_qkvd_d2d_llr.sv',
        'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_static.sv', 'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_services.sv',
        'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_dies.sv',
        'physical/die_plan/qwen_kvsys/cores/sys_c_views_m6/ot_qkvd_ucie_x64_phy/ot_qkvd_ucie_x64_phy_model.sv',
        'physical/asap7_memory_macros_v2/ot_sram_1r1w_64x512_m1_r2c2/ot_sram_1r1w_64x512_m1_r2c2.v',
        'rtl/test/mu_qwen_pair/mu_pair_link.sv']
EPB = 11
# KV relay 5 + package + QC relay 5.  KV-PAIR 12-06: the package edges are the ONE number of tools/diecomp/pair_profile.json
# link.package_epoch_edges (the value pair_link_latency.py compiles CAL_OFS from), no longer a literal here.
PACKAGE_EDGES = int(json.loads((ROOT / 'tools/diecomp/pair_profile.json').read_text())['link']['package_epoch_edges'])
BOUND_EPOCH_EDGES = 5 + PACKAGE_EDGES + 5
KTILE = ['physical/die_plan/qwen_kvsys/dcal_rom/bind/position2144b19/qkd_d2d_cal_seq_bc4_rom64.sv',
         'rtl/qwen_sys/d2d_static_20261015/ot_qwen_d2d_cal_seq_rom64_core.sv',
         'physical/asap7_memory_macros_v2/ot_rom_64x32_m2/ot_rom_64x32_m2.v']
BENCH_BUILT = [  # inputs of the face / ctlm side that no committed record or RTL produces (listed in every manifest)
    'QSLOT bursts: 32 beats 40 edges before the link calendar q data slots (bench booking, qc_prog_roms emits none)',
    'face E calendar: rtl/test/qwen_split/sys_face_bench_events.json (bench list)',
    'PW1023 XPF1 footer inserted in the face program copy',
    'program-store consumed-write observers; tt_layer_context_v and dh_user tied 0 (tb_mu_pair.sv)',
    'KV frame time 0 = KV-end token cal_start + 16 edges (the host context -> layer programme start path is not in the vehicle)',
    'one fwd_epoch edge drives compute face and KV tile on the same edge (package / die epoch relays not modelled)',
    'KV link boot words: record target11 presented on bcfg_* by the bench (dispatcher form; qkd_kvs_ctl link_cfg not wired)',
]


def blob(path):
    """(repo-relative path, sha256, committed-and-clean) of an input file"""
    p = Path(path).resolve()
    try:
        rel = str(p.relative_to(ROOT))
    except ValueError:
        return dict(path=str(p), sha256=hashlib.sha256(p.read_bytes()).hexdigest(), committed=False)
    tracked = subprocess.run(['git', '-C', str(ROOT), 'ls-files', '--error-unmatch', rel], capture_output=True).returncode == 0
    clean = tracked and subprocess.run(['git', '-C', str(ROOT), 'diff', '--quiet', 'HEAD', '--', rel]).returncode == 0
    return dict(path=rel, sha256=hashlib.sha256(p.read_bytes()).hexdigest(), committed=clean)


def face_include():
    m = re.search(r'`include "([^"]*d2d_cal_image[^"]*\.svh)"', (ROOT / CSEQ).read_text())
    return (ROOT / CSEQ).parent.joinpath(m.group(1)).resolve()


def consts(path):
    t = Path(path).read_text()
    out = {}
    for n in ('D2D_ADM_OFS', 'D2D_ADM_LEN', 'D2D_FIRST_TOKEN', 'D2D_TOKEN_PERIOD', 'D2D_CAL_OFS'):
        m = re.search(rf'{n} = (-?\d+)', t)
        out[n] = int(m.group(1)) if m else None
    return out


def viamap_profile(path):
    """the committed profile.json beside the KV ROM content, checked against nothing here (information in the manifest)"""
    p = Path(path).parent / 'kv_dcal.profile.json'
    j = json.loads(p.read_text())
    return {k: j[k] for k in ('PERIOD', 'FIRST_OFS', 'ADM_OFS', 'ADM_LEN', 'TX_SEG2', 'RX_SEG2')}


def rec_mode(work, a):
    global REC, QCSVH
    REC = Path(a.record).resolve()
    krec = Path(a.kv_record).resolve() if a.kv_record else REC
    cimg = Path(a.cimg).resolve()
    assert cimg in (face_include(), REC / 'd2d_cal_image.svh'), \
        f'--cimg {cimg} is neither the include the bound u_cseq reads ({face_include()}) nor the compute record\'s own image'
    link_on = not a.no_link
    if a.bound_onet and (not link_on or a.qc_fdi):
        raise ValueError('bound-onet uses the committed QC FDI and epoch paths')
    if (a.epb is not None or a.ctl_no_fdi) and a.bound_onet and not a.ctl_bound:
        raise ValueError('bound-onet: --epb / --ctl-no-fdi are CONTROLS, name them with --ctl-bound (never a PASS verdict)')
    ctl_c = None
    if a.ctl_compute_period:                 # CONTROL: the compute die alone (face T END and sequencer) on another period
        cd = work / 'ctl'; cd.mkdir(parents=True, exist_ok=True)
        ctl_c = cd / 'ctl_compute_img.svh'; ctl_c.write_text(set_period(cimg.read_text(), a.ctl_compute_period))
        cimg = ctl_c
    QCSVH = cimg
    kvia = Path(a.kviamap).resolve()
    link = json.loads((REC / 'link_check.json').read_text())
    T, H = link['T'], link['H']
    per = sv_int(cimg, 'D2D_TOKEN_PERIOD')
    overrides, bench = [], list(BENCH_BUILT)
    if a.bound_onet and a.epb is not None and a.epb != BOUND_EPOCH_EDGES:   # KV-PAIR 12-06: package sweep on the bound pair
        overrides.append(f'CONTROL: bound epoch path = {a.epb} edges = KV relay 5 + package {a.epb - 10} + QC relay 5 (pair_profile package {PACKAGE_EDGES})')
    if a.bound_onet and a.ctl_no_fdi:
        overrides.append('CONTROL: bound pair WITHOUT the QC FDI glue station (the as-built direct crossing)')
    if a.qc_fdi:
        overrides.append(f'CONTROL: {a.qc_fdi} station on each compute FDI crossing (the bound QC die glue u_bout / u_bin)')
    if ctl_c:
        overrides.append(f'CONTROL: compute include period = {a.ctl_compute_period} (generated copy, not committed)')
    inputs = [blob(cimg), blob(kvia), blob(a.events)] + [blob(REC / f) for f in (
        'link_check.json', 'link/dv/program.memh', 'link/dv/qfd_tt_ctlm_opseg.viamap.hex', 'link/dv/user0_face_starts.json',
        'link/pair_calendar.json', 'd2d_cal_image.svh')] + [blob(krec / f) for f in (
        'link/kv_bench_starts.txt', 'target1.hex', 'target2.hex', 'target3.hex', 'target11.hex', 'd2d_cal_image.svh')]
    cal = json.loads((REC / 'link/pair_calendar.json').read_text())
    prog = [int(x, 16) for x in (REC / 'link/dv/program.memh').read_text().split()]
    assert prog[1023] == 0
    prog[1023] = (0x58504631 << 32) | (1 << 12) | (1 << 6) | (1 << 2) | 2
    d = work / 'rom_rec'; d.mkdir(parents=True, exist_ok=True)
    frec = REC / 'face/sys_face_cfg.viamap.hex'
    if frec.exists() and not a.ctl_face_period:
        (d / 'sys_face_cfg.viamap.hex').write_text(frec.read_text())
        inputs.append(blob(frec)); face_src = 'committed record face ROM'; fper = None
    else:
        fper = a.ctl_face_period or per
        img = cimg
        if a.ctl_face_period:
            img = d / 'ctl_face_img.svh'; img.write_text(set_period(cimg.read_text(), fper))
            overrides.append(f'CONTROL: face T END = {fper} (committed include {per})')
        ev = face_events(cal, fper, False)
        rows, _ = SFI.build(ev, prog, str(img))
        (d / 'sys_face_cfg.viamap.hex').write_text(SFI.viamap(rows))
        (d / 'face_events.json').write_text(json.dumps(ev))
        face_src = 'bench-built from record user0_face_starts / pair_calendar, END = include D2D_TOKEN_PERIOD'
        bench.insert(0, 'face ROM (' + face_src + '): the record carries no face ROM')
    (d / 'program.memh').write_text(''.join(f'{x:016x}\n' for x in prog))
    (d / 'qfd_tt_ctlm_opseg.viamap.hex').write_text((REC / 'link/dv/qfd_tt_ctlm_opseg.viamap.hex').read_text())
    kv = work / 'kvin'; kv.mkdir(exist_ok=True)
    (kv / 'bench_starts.txt').write_text((krec / 'link/kv_bench_starts.txt').read_text())
    ev = Path(a.events)
    (kv / 'bench_events.txt').write_bytes(gzip.decompress(ev.read_bytes()) if ev.suffix == '.gz' else ev.read_bytes())
    link = None
    if link_on:
        sdir = work / 'src_nu4_rec'; sdir.mkdir(parents=True, exist_ok=True)
        txc, txk = txdp(cimg, 'C'), txdp(krec / 'd2d_cal_image.svh', 'K')
        (sdir / 'mu_pair_link_cfg.svh').write_text(f"    localparam [31:0] MU_LINK_TXDP_C = 32'h{txc:08x};\n"
                                                   f"    localparam [31:0] MU_LINK_TXDP_K = 32'h{txk:08x};\n")
        link = dict(txdp_c=f'{txc:08x}', txdp_k=f'{txk:08x}', epb=(a.epb if a.epb is not None else BOUND_EPOCH_EDGES) if a.bound_onet else (a.epb if a.epb is not None else EPB),
                    qc_fdi=int((a.bound_onet and not a.ctl_no_fdi) or a.qc_fdi), phy_lat=5)
        if a.bound_onet:
            with (sdir / 'mu_pair_link_cfg.svh').open('a') as cfg:
                cfg.write(f"    localparam integer DEFAULT_EPB = {BOUND_EPOCH_EDGES}, DEFAULT_QCFDI = 1;\n")
        else:
            with (sdir / 'mu_pair_link_cfg.svh').open('a') as cfg:
                cfg.write("    localparam integer DEFAULT_EPB = 11, DEFAULT_QCFDI = 0;\n")
        bench = [item for item in bench if not item.startswith('one fwd_epoch')]
        bench.append('D2D link: real die masters / slot link / PHY model (mu_pair_link.sv); its producers are tag shift '
                     'registers of TXDP depth, the face->master relays (4/5/6) and forwarded epoch path are declared in the link manifest')
        if a.epb is not None and a.epb != EPB and not a.bound_onet:
            overrides.append(f'CONTROL: epoch package delay EPB = {a.epb} (declared {EPB})')
    else:
        overrides.append('CONTROL: no D2D link in the vehicle (--no-link)')
    sub = cimg if cimg != face_include() else None
    nu, sd, src = sources(work, 'nu4_rec', kvia, link_on, sub)
    defines = ['+define+MU_PAIR_KBOUND'] + (['+define+MU_PAIR_LINK'] if link_on else []) + \
        [f'+define+MU_PAIR_KVIAMAP="{kvia}"']
    if not a.skip_build:
        if not build(work, 'nu4_rec', a.verilator, a.jobs, kvia, defines, link_on, sub):
            sys.exit(1)
    sinputs = []
    for s in src:
        p = Path(s)
        if p.name == 'tb_mu_pair_kv.sv' or (sub is not None and p.parent == work / 'src_nu4_rec'):
            continue                                    # derived: clock / run base / end only (mk_kv_tb.py, in sources)
        sinputs.append(blob(p))
    if sub is not None:
        sinputs.append(blob(ROOT / CSEQ))
    sinputs += [blob(HERE / 'mk_kv_tb.py'), blob(HERE / 'run_pair.py'), blob(ROOT / 'rtl/test/mu_qwen_1018/tb_mu_kv_boot.sv')]
    plus = [f'+T11={krec}/target11.hex'] + ([f'+EPB={a.epb}'] if link_on and a.epb is not None else []) + ([f'+QCFDI={a.qc_fdi}'] if a.qc_fdi else []) + (['+QCFDI=0'] if a.bound_onet and a.ctl_no_fdi else [])
    man = dict(mode='rec', record=str(REC.relative_to(ROOT)), kv_record=str(krec.relative_to(ROOT)), link=link,
               compute_include_substituted=sub is not None, source_sha=subprocess.check_output(['git', '-C', str(ROOT), 'rev-parse', 'HEAD'], text=True).strip(),
               frame=dict(T=T, H=H), face_rom=face_src, face_T_end=fper,
               compute_include=dict(path=blob(cimg)['path'], **consts(cimg)),
               kv_rom=dict(path=blob(kvia)['path'], **viamap_profile(kvia)),
               record_include=consts(REC / 'd2d_cal_image.svh'),
               verilator_G=dict(NU=4, OPSEG=1), defines=defines[:-1], plusargs=plus, overrides=overrides,
               bench_built=bench, inputs=inputs, sources=sinputs)
    (work / 'manifest.json').write_text(json.dumps(man, indent=1) + '\n')
    ncyc = a.ncyc if a.ncyc else 2 * H + 7000
    run(work, a.tag, 'nu4_rec', 'rec', ncyc, kv, plus, rec=krec)


def txdp(svh, die):
    m = re.search(rf"D2D_TXDP_{die} = 32'h([0-9a-fA-F]+)", Path(svh).read_text())
    return int(m.group(1), 16)


def sources(work, name, kvia=None, link=False, sub=None):
    nu = 1 if name.startswith('nu1') else 4
    rec = name.endswith('_rec')
    per = None if rec else PERIODS[name.split('_')[1]]
    d = work / f'src_{name}'; d.mkdir(parents=True, exist_ok=True)
    face = subprocess.check_output(['python3', str(HERE / 'resolve.py'), str(ROOT), 'qfd_sys_face_lctx3_wrapped',
                                    'qkd_program_auth_tx', 'qkd_host_native_context_tx'], text=True).split()
    ctl = (ROOT / 'rtl/test/qwen_dv/tt_ctlm_dv_sources.f').read_text().split()
    ctl += ['rtl/qwen_split/mu/qfd_mu_ctx_rx.sv']
    kv = [x for x in (ROOT / 'rtl/test/mu_qwen_1018/lists/tb_mu_kv_boot.f').read_text().split() if not x.endswith('tb_mu_kv_boot.sv')]
    seen, src = set(), []
    for f in face + ctl + kv + (KTILE if rec else []) + (LINK if link else []):
        if f in seen: continue
        seen.add(f)
        p = ROOT / f
        if p.name == 'qfd_sysface_cseq_single.sv' and not rec and per != PERIODS['asb']:
            (d / 'img_qc.svh').write_text(set_period(QCSVH.read_text(), per))
            t = p.read_text().replace('../qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh', str(d / 'img_qc.svh'))
            p = d / p.name; p.write_text(t)
        if p.name == 'qfd_sysface_cseq_single.sv' and sub is not None:     # the compute die bound to another record
            t, n = re.subn(r'`include "[^"]*d2d_cal_image[^"]*\.svh"', f'`include "{sub}"', p.read_text())
            assert n == 1
            p = d / p.name; p.write_text(t)
        src.append(str(p))
    if not rec:
        (d / 'mu_pair_kimg.svh').write_text(set_period((REC / 'd2d_cal_image.svh').read_text(), per))
    subprocess.check_call(['python3', str(HERE / 'mk_kv_tb.py'), str(ROOT / 'rtl/test/mu_qwen_1018/tb_mu_kv_boot.sv'), str(d / 'tb_mu_pair_kv.sv')])
    src += [str(d / 'tb_mu_pair_kv.sv'), str(HERE / 'tb_mu_pair.sv')]
    return nu, d, src


def build(work, name, vl, jobs, kvia=None, defines=(), link=False, sub=None):
    nu, d, src = sources(work, name, kvia, link, sub)
    cmd = [vl, '--binary', '--timing', '-O2', '-j', str(jobs), '-Wno-fatal', '-Wno-lint', '-Wno-style', '-Wno-TIMESCALEMOD',
           '-Wno-MULTIDRIVEN', '-Wno-UNOPTFLAT', '-Wno-WIDTH', '-Wno-PINMISSING', '-Wno-WIDTHCONCAT', '--x-assign', '0',
           '--x-initial', '0', '--top-module', 'tb_mu_pair', f'-GNU={nu}', f'-GOPSEG={1 if nu > 1 else 0}',
           f'-I{d}', f'-I{D2D}', f'-I{ROOT}/rtl/qwen_split', '-Mdir', str(d / 'obj')] + list(defines) + src
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    (d / 'build.log').write_text(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    ok = r.returncode == 0 and (d / 'obj/Vtb_mu_pair').exists()
    print('build', name, 'OK' if ok else 'FAIL', flush=True)
    if not ok: print('\n'.join(l for l in r.stderr.split('\n') if 'Error' in l)[:4000])
    return ok


def run(work, tag, binname, rom, ncyc, kvin, extra, rec=None):
    rd = work / f'rom_{rom}'
    kv = rec or ROOT / 'results/rtl/kv_img_mu833_1203_f5link'
    lg = work / f'{tag}.log'
    args = [str(work / f'src_{binname}/obj/Vtb_mu_pair'), f'+OT_ROM_DIR={rd}', f'+PROG={rd}/program.memh', f'+LOG={lg}',
            f'+NCYC={ncyc}', f'+IMG={kv}/target1.hex', f"+NW={len((kv / 'target1.hex').read_text().split())}", f'+IMG2={kv}/target2.hex', f'+IMG3={kv}/target3.hex',
            f'+STARTS={kvin}/bench_starts.txt', f'+EVENTS={kvin}/bench_events.txt'] + extra
    r = subprocess.run(args, capture_output=True, text=True)
    (work / f'{tag}.out').write_text(' '.join(args) + '\n' + r.stdout + r.stderr + f'\nrc {r.returncode}\n')
    print('run', tag, 'rc', r.returncode, flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True); ap.add_argument('cmd', choices=['prep', 'build', 'run', 'rec'])
    ap.add_argument('--record'); ap.add_argument('--cimg'); ap.add_argument('--kviamap'); ap.add_argument('--events')
    ap.add_argument('--ctl-compute-period', type=int); ap.add_argument('--qc-fdi', type=int, default=0, choices=[0, 1])
    ap.add_argument('--bound-onet', action='store_true', help='compose3 QC FDI station and 5+3+5 epoch path')
    ap.add_argument('--ctl-bound', action='store_true', help='CONTROL: allow --epb / --ctl-no-fdi on the bound pair (KV-PAIR 12-06)')
    ap.add_argument('--ctl-no-fdi', action='store_true', help='CONTROL: bound pair without the QC FDI glue station')
    ap.add_argument('--kv-record'); ap.add_argument('--no-link', action='store_true'); ap.add_argument('--epb', type=int)
    ap.add_argument('--tag', default='rec'); ap.add_argument('--ctl-face-period', type=int); ap.add_argument('--skip-build', action='store_true')
    ap.add_argument('names', nargs='*'); ap.add_argument('--verilator', default=str(Path.home() / '.local/opentallas-tools/verilator-5.050/bin/verilator'))
    ap.add_argument('--jobs', type=int, default=4); ap.add_argument('--ncyc', type=int)
    ap.add_argument('--kvin'); ap.add_argument('--bin'); ap.add_argument('--rom'); ap.add_argument('--plus', nargs='*', default=[])
    a = ap.parse_args()
    work = Path(a.work).resolve(); work.mkdir(parents=True, exist_ok=True)
    if a.cmd == 'rec':
        rec_mode(work, a); sys.exit(0)
    a.ncyc = a.ncyc or 2 * H + 7000
    if a.cmd == 'prep': prep(work)
    elif a.cmd == 'build':
        sys.exit(0 if all([build(work, n, a.verilator, a.jobs) for n in a.names]) else 1)
    else:
        run(work, a.names[0], a.bin, a.rom, a.ncyc, Path(a.kvin).resolve(), ['+' + p for p in a.plus])
