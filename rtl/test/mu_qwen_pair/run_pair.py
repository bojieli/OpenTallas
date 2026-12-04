#!/usr/bin/env python3
"""KV-COSIM-P 2026-12-03: images, builds and runs of the MU pair control-plane co-simulation (tb_mu_pair.sv).
    run_pair.py --work DIR prep|build|run RUN...  --kvin DIR (bench_events.txt / bench_starts.txt of the record's image)
Binaries: nu4_asb (D2D period of the bound images), nu4_aln (both D2D sequencers' PERIOD = frame T), nu1_aln (C2).
Face ROM (tools/qwen_split/sys_face_image.py build): program = record link/dv/program.memh unchanged (its DW5 / DW6 hold the boot context record), T = the record's user0_face_starts.json (stage starts, L flag on stages 1..36, token-run mark at
GO_OFS, END at the period), L = qc_prog_roms.l_pattern on link/pair_calendar.json (compiler KVSLOT / VIS) plus a
BENCH-BOOKED 32-beat QSLOT burst Q_LEAD edges before the link calendar's q data slots (no compiler producer on main),
E = rtl/test/qwen_split/sys_face_bench_events.json (bench)."""
import argparse, json, re, subprocess, sys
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


def sources(work, name):
    nu = 1 if name.startswith('nu1') else 4
    per = PERIODS[name.split('_')[1]]
    d = work / f'src_{name}'; d.mkdir(parents=True, exist_ok=True)
    face = subprocess.check_output(['python3', str(HERE / 'resolve.py'), str(ROOT), 'qfd_sys_face_lctx3_wrapped',
                                    'qkd_program_auth_tx', 'qkd_host_native_context_tx'], text=True).split()
    ctl = (ROOT / 'rtl/test/qwen_dv/tt_ctlm_dv_sources.f').read_text().split()
    ctl += ['rtl/qwen_split/mu/qfd_mu_ctx_rx.sv']
    kv = [x for x in (ROOT / 'rtl/test/mu_qwen_1018/lists/tb_mu_kv_boot.f').read_text().split() if not x.endswith('tb_mu_kv_boot.sv')]
    seen, src = set(), []
    for f in face + ctl + kv:
        if f in seen: continue
        seen.add(f)
        p = ROOT / f
        if p.name == 'qfd_sysface_cseq_single.sv' and per != PERIODS['asb']:
            (d / 'img_qc.svh').write_text(set_period(QCSVH.read_text(), per))
            t = p.read_text().replace('../qwen_sys/d2d_static_20261015/d2d_cal_image_qc_pair.svh', str(d / 'img_qc.svh'))
            p = d / p.name; p.write_text(t)
        src.append(str(p))
    k = (REC / 'd2d_cal_image.svh').read_text()
    (d / 'mu_pair_kimg.svh').write_text(set_period(k, per))
    subprocess.check_call(['python3', str(HERE / 'mk_kv_tb.py'), str(ROOT / 'rtl/test/mu_qwen_1018/tb_mu_kv_boot.sv'), str(d / 'tb_mu_pair_kv.sv')])
    src += [str(d / 'tb_mu_pair_kv.sv'), str(HERE / 'tb_mu_pair.sv')]
    return nu, d, src


def build(work, name, vl, jobs):
    nu, d, src = sources(work, name)
    cmd = [vl, '--binary', '--timing', '-O2', '-j', str(jobs), '-Wno-fatal', '-Wno-lint', '-Wno-style', '-Wno-TIMESCALEMOD',
           '-Wno-MULTIDRIVEN', '-Wno-UNOPTFLAT', '-Wno-WIDTH', '-Wno-PINMISSING', '-Wno-WIDTHCONCAT', '--x-assign', '0',
           '--x-initial', '0', '--top-module', 'tb_mu_pair', f'-GNU={nu}', f'-GOPSEG={1 if nu > 1 else 0}',
           f'-I{d}', f'-I{D2D}', f'-I{ROOT}/rtl/qwen_split', '-Mdir', str(d / 'obj')] + src
    r = subprocess.run(cmd, capture_output=True, text=True, cwd=ROOT)
    (d / 'build.log').write_text(' '.join(cmd) + '\n' + r.stdout + r.stderr)
    ok = r.returncode == 0 and (d / 'obj/Vtb_mu_pair').exists()
    print('build', name, 'OK' if ok else 'FAIL', flush=True)
    if not ok: print('\n'.join(l for l in r.stderr.split('\n') if 'Error' in l)[:4000])
    return ok


def run(work, tag, binname, rom, ncyc, kvin, extra):
    rd = work / f'rom_{rom}'
    kv = ROOT / 'results/rtl/kv_img_mu833_1203_f5link'
    lg = work / f'{tag}.log'
    args = [str(work / f'src_{binname}/obj/Vtb_mu_pair'), f'+OT_ROM_DIR={rd}', f'+PROG={rd}/program.memh', f'+LOG={lg}',
            f'+NCYC={ncyc}', f'+IMG={kv}/target1.hex', '+NW=471', f'+IMG2={kv}/target2.hex', f'+IMG3={kv}/target3.hex',
            f'+STARTS={kvin}/bench_starts.txt', f'+EVENTS={kvin}/bench_events.txt'] + extra
    r = subprocess.run(args, capture_output=True, text=True)
    (work / f'{tag}.out').write_text(' '.join(args) + '\n' + r.stdout + r.stderr + f'\nrc {r.returncode}\n')
    print('run', tag, 'rc', r.returncode, flush=True)


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True); ap.add_argument('cmd', choices=['prep', 'build', 'run'])
    ap.add_argument('names', nargs='*'); ap.add_argument('--verilator', default=str(Path.home() / '.local/opentallas-tools/verilator-5.050/bin/verilator'))
    ap.add_argument('--jobs', type=int, default=4); ap.add_argument('--ncyc', type=int, default=2 * H + 7000)
    ap.add_argument('--kvin'); ap.add_argument('--bin'); ap.add_argument('--rom'); ap.add_argument('--plus', nargs='*', default=[])
    a = ap.parse_args()
    work = Path(a.work).resolve(); work.mkdir(parents=True, exist_ok=True)
    if a.cmd == 'prep': prep(work)
    elif a.cmd == 'build':
        sys.exit(0 if all([build(work, n, a.verilator, a.jobs) for n in a.names]) else 1)
    else:
        run(work, a.names[0], a.bin, a.rom, a.ncyc, Path(a.kvin).resolve(), ['+' + p for p in a.plus])
