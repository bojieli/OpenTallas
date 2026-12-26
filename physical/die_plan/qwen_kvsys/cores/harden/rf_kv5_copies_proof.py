#!/usr/bin/env python3
"""KV-PC-LDPR 2026-12-25: proof that the register copies of rf_kv5_copies.py change nothing.

usage: rf_kv5_copies_proof.py OLD_ROOT NEW_ROOT WORK [--jobs N] [--break] [--second] [--only CORE.MODULE]      (yosys from $YOSYS)
--second: the copies of rf_kv5_copies2.py; OLD_ROOT then is the folder without that second set only.
OLD_ROOT / NEW_ROOT = rtl_rf5 folders without and with the copies.  For every changed module, with the parameters it has in the core:
  base  after 6 edges in reset every copy equals its original, from any starting state
  step  if every copy equals its original, it does so one edge later, for any inputs and any other state
  equal under that equality the old and the new module have the same outputs and the same next state of every common register
--break: one broken copy per module; each run has to fail (red controls).
"""
import concurrent.futures as cf
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
YOSYS = os.environ.get('YOSYS', str(Path.home() / '.local/opentallas-tools/yosys-0.68/bin/yosys'))

TIMING = """    always @* begin
      assume (wq_nz == (wq_n != 0)); assume (wq_rph == wq_rp1); assume (wq_rp1 == WQW'(wq_rp + 1'b1)); assume (wq_n <= 4);
      assume (!wq_nz || hb_oh == wq_oh[wq_rp]); assume (sq_nz == (sq_n != 0)); assume (sq_rpc == sq_rp); assume (sq_n <= 4);
    end
"""
TIMINGH = """    always @* begin
      assume (wq_nz == (wq_n != 0)); assume (wq_rph == wq_rp1); assume (wq_rp1 == WQW'(wq_rp + 1'b1)); assume (wq_rpc == wq_rp);
      assume (sq_nz == (sq_n != 0)); assume (sq_rpc == sq_rp);
    end
"""
CTRL = """    always @* begin
      assume (hgo_b == {12{hgo}}); assume (trc == {7{tr[TQA-1:0]}}); assume (trd == {3{tr1}}); assume (col_bank_t == {2{col_bank}});
    end
"""
# the old writer word as a ghost: whenever wes[0] is set the new data equal it; it takes the port's place in the comparison ...
GHOST = """    reg [287:1] wes_g;
    always @(posedge ck) if (h0 | h1) wes_g <= {c[F_SV], c[F_SV], c[F_AD +: 29], h0 ? c[F_D0 +: 256] : c[F_D1 +: 256]};
    always @* assume (!wes_v || {wes_a, wes_d} == wes_g);
    assign wes = {wes_g, wes_v};
"""
# ... and the reader (unchanged) gives the same result with any other data while wes[0] is 0
JUNK = '    wire [287:1] junk;      // free\n    always @(posedge ck) es[287:1] <= w_first ? (wes[0] ? wes[287:1] : junk) :'
FRONT = "    always @* assume (ra_c == {NG{rp[AW-1:0]}});\n"
FRONTB = "        always @* begin assume (lvb == land_v); assume (wpb == wp[AW-1:0]); end\n"

# module, reset input, {file: [(anchor, text put before it)]}, (file, right, broken)
def sched(inv, right, wrong):
    return ('qkd_ctrl_pc_sched_nc', 'hrst', {
        'ot_qkd_static_kv_timing.sv': [('    `define RFKV2_SEL(', inv)],
        'qkd_ctrl_pc_nc.sv': [('    reg [15:0] ep0,ep1,ep2;\n', CTRL)]}, ('ot_qkd_static_kv_timing.sv', right, wrong))
SCHED = sched(TIMING, '(wr_ok ? wq_n[WQW:1] != 0 : wq_nz)', '(wr_ok ? wq_n[WQW:1] != 1 : wq_nz)')
SCHEDH = sched(TIMINGH, '(s_v && s_r) ? sq_n != 0 : sq_n != 1)', '(s_v && s_r) ? 1\'b1 : sq_n != 1)')      # the underflow case
def chain(p):
    return ('qkd_kv_pc_chain_station_b' + p, 'rst_n', {f'qkd_kv_pc_chain_station_b{p}.sv': [('    assign wes = {wes_a, wes_d, wes_v};\n', GHOST, '')]},
            (f'qkd_kv_pc_chain_station_b{p}.sv', 'wes_l <= {4{h0}};', 'wes_l <= {h1, {3{h0}}};'))
MRG = ('qkd_static_kv_pc_es_merge_b', 'rst_n', {'qkd_static_kv_pc_es_merge_b.sv': [('    always @(posedge ck) es[287:1] <= w_first ? wes[287:1] :', JUNK, '')]},
       ('qkd_static_kv_pc_es_merge_b.sv', ': wes[0];', ': wes[0] | hq[0];'))
FRT = ('qkd_kv_hbm_elastic_front_mc_nc', 'hrst', {'qkd_static_kv_pc_path_nc.sv': [('    always @(posedge pll_hbm) if(take)out_q<=mem_rd;', FRONT),
                                                                                   ('        // RF-KV1 (DIE-KV-64', FRONTB)]},
       ('qkd_static_kv_pc_path_nc.sv', 'if (lvb) wpb <=', 'if (land_v || co_in[0]) wpb <='))
WORK = dict(qkd_kvs_pcc=[SCHED, chain(''), MRG], qkd_kvs_pcc_h_head_p=[SCHEDH, chain('_p'), MRG], qkd_kvs_pcf=[FRT], qkd_kvs_pcf_h_head_p=[FRT])

# second set (rf_kv5_copies2.py)
SECOND = """    always @* begin
      assume (blk_a == blk); assume (rrdl_y == rrdl_z);
      assume (rsel_q == (ref_c == RW'(LEAD) || ref_c == RW'(LEAD + 1))); assume (lead_q == (ref_c == RW'(LEAD)));
    end
"""
LEFT = ' always @* for(integer z=0;z<N;z=z+1) assume (lz[z] == (left_q[z] != 0));\n'
OWN = '    always @* assume (own_e == own);\n'
TIM2 = sched(SECOND, "rsel_q <= ref_n == RW'(LEAD) ||", "rsel_q <= ref_n == RW'(LEAD + 2) ||")
CAL2 = ('qkd_controller_context_calendar', 'rst_n', {'qkd_controller_context_calendar.sv': [(' wire [N-1:0] fire,live;\n', LEFT)]},
        ('qkd_controller_context_calendar.sv', "lz[i]<=left_q[i]!=10'd1;", "lz[i]<=left_q[i]!=10'd2;"))
MRG2 = ('qkd_static_kv_pc_es_merge_b', 'rst_n', {'qkd_static_kv_pc_es_merge_b.sv': [('    // slice word pin flop\n', OWN)]},
        ('qkd_static_kv_pc_es_merge_b.sv', 'own_e <= !emb_boot_ready;', "own_e <= 1'b0;"))
WORK2 = dict(qkd_kvs_pcc=[TIM2, CAL2, MRG2], qkd_kvs_pcc_h_head_p=[TIM2, CAL2, MRG2])


def sources(root, core):
    d = Path(root) / core
    for f in json.loads((d / f'{core}_core.json').read_text())['files']:
        yield (d / Path(f).name) if f.startswith('results/') else ROOT / f


def quiet(s):
    """simulation messages out; yosys -formal does not know them"""
    return re.sub(r'\$(fatal|error|warning)\s*\(((?:"[^"]*"|[^;"])*)\)\s*;', 'begin end', s)


def run(name, text, work):
    f = work / f'{name}.ys'
    f.write_text(text)
    r = subprocess.run([YOSYS, '-Q', '-T', '-l', str(work / f'{name}.log'), str(f)], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return r.returncode == 0


def prove(old, new, work, core, item, broken):
    mod, rst, ins, bad = item
    w = work / f'{core}.{mod}{".broken" if broken else ""}'
    w.mkdir(parents=True)
    N, O = w / 'new', w / 'old'
    N.mkdir()
    O.mkdir()
    files, before = [], []
    for f in sources(old, core):
        (O / f.name).write_text(quiet(f.read_text()))
        before.append(O / f.name)
    for f in sources(new, core):
        s = f.read_text()
        if broken and f.name == bad[0]:
            assert s.count(bad[1]) == 1, bad
            s = s.replace(bad[1], bad[2])
        for a, t, *keep in ins.get(f.name, []):
            assert s.count(a) == 1, (f.name, a, s.count(a))
            s = s.replace(a, t + (keep[0] if keep else a))
        (N / f.name).write_text(quiet(s))
        files.append(N / f.name)
    half = '; '.join(['proc', 'flatten', 'memory -nomap', 'memory_map', 'async2sync', 'opt_clean', 'check'])
    for n, fs in (('gold', before), ('gate', files)):
        run(f'names_{n}', f'read_verilog -sv -formal -DSYNTHESIS {" ".join(map(str, fs))}\nhierarchy -top {core}\ntee -q -o {w}/{n}.names ls\nwrite_rtlil {w}/{n}.all.il\n', w)
        c = [x.strip() for x in (w / f'{n}.names').read_text().splitlines()]
        c = [x for x in c if x == mod or re.search(r'\\' + mod + r'(\\|$)', x)]
        if len(c) != 1:
            return core, mod, broken, f'module not found once: {c}'
        if not run(f'pre_{n}', f'read_rtlil {w}/{n}.all.il\nrename {c[0]} {n}\nhierarchy -top {n}\nsetattr -mod -unset keep_hierarchy *\nsetattr -unset keep_hierarchy */c:*\n{half}\nhierarchy -top {n}\nwrite_rtlil {w}/{n}.il\n', w):
            return core, mod, broken, 'does not elaborate'
    hold = ' '.join(f'-set-at {t} {rst} 0' for t in range(1, 7))
    ind = f'read_rtlil {w}/gate.il\nchformal -assume2assert\nsetattr -unset keep w:* c:*\ndelete -port o:*\nopt_clean -purge\nstat\n'      # only what the copies depend on
    if not any('assume' in x[1] for v in ins.values() for x in v):
        ind = None                                # no copy in this module: only old == new
    base = ind is None or run('base', ind + f'sat -verify -seq 7 -prove-skip 6 -prove-asserts {hold}\n', w)
    step = ind is None or run('step', ind + 'sat -verify -tempinduct-inductonly -maxsteps 1 -prove-asserts\n', w)
    # h_c1[33:18] is read by nothing and tied to 0 in the new core: compare what h_c1 feeds (e_sec, e_row), not the wire itself
    unread = 'cd gate\nrename h_c1 h_c1_new\ncd ..\n' if mod == 'qkd_ctrl_pc_sched_nc' else ''
    same = run('equal', f'read_rtlil {w}/gold.il\nread_rtlil {w}/gate.il\n{unread}equiv_make gold gate equiv\nhierarchy -top equiv\n'
               'equiv_simple -set-assumes -short\nequiv_simple -set-assumes\nequiv_induct -set-assumes -seq 1\nequiv_status -assert\n', w)
    return core, mod, broken, dict(base=base, step=step, equal=same)


def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 4
    if '--jobs' in sys.argv:
        a.remove(str(jobs))
    broken = '--break' in sys.argv
    only = sys.argv[sys.argv.index('--only') + 1] if '--only' in sys.argv else ''
    if only:
        a.remove(only)
    old, new, work = Path(a[0]), Path(a[1]), Path(a[2])
    bad = 0
    with cf.ThreadPoolExecutor(jobs) as ex:
        for f in cf.as_completed([ex.submit(prove, old, new, work, c, i, broken) for c, v in (WORK2 if '--second' in sys.argv else WORK).items() for i in v if only in f'{c}.{i[0]}']):
            core, mod, _, r = f.result()
            ok = isinstance(r, dict) and all(r.values())
            good = isinstance(r, dict) and not ok if broken else ok
            bad += not good
            print('as-expected' if good else 'WRONG', core, mod, r, flush=True)
    print(f'KV-COPIES {"RED CONTROLS " if broken else ""}{"PASS" if not bad else "FAIL"}')
    sys.exit(bad != 0)


if __name__ == '__main__':
    main()
