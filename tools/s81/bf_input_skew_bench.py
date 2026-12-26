#!/usr/bin/env python3
"""bf_input_skew_bench.py -- what a BF16 element does when parts of its input arrive in different edges (XS4-RTL 2026-12-26).

The full BF die pair (dsfd_bf_front_static + two dsfd_bf_col) of tools/s81/bf6_front_n32_bench.py: real ROM contents, an
independent oracle, ROM (q) and BF phases alternating.  A copy of the bench gets delay lines in front of the pair:

  DM xb_meta (valid, tags, go_bf)   DX xb_data[491:0] (x2 lane)   DA xb_data[1023:492] (xa / xb lanes)   DS x0 / x1
  DC go and cfg                     DP go of the f_prog producer (the programme's date)   GB go_bf alone
  RB / RA copies of the x word before / after it, with the unused position 6 / 7 (PB=1: with the word's own position)
  HOLD data lines between words: 0 inverted word, 1 the word before, 2 zeros (what the slice streamer drives)
  SG the 256-bit group that is valid (the bench sends one group per word)

  bf_input_skew_bench.py --work DIR [--case NAME ...] [--jobs N] [--list]      exit 0 when every case ends as recorded below

Not covered: words on consecutive edges (the bench sends one word every 40 edges; HOLD=1 stands for the neighbour's bits),
more than one valid group per word, the column frame around the pair.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COPY = ('rtl/s81', 'rtl/v41rom', 'rtl/common', 'rtl/dsrom_sys/s81_die_bind', 'tools/s81',
        'results/rtl/s81_bf_compact_20261010/bench_prep_1013', 'results/rtl/s81_bf_programme_1015',
        'physical/asap7_memory_macros_v2/ot_rom_4096x274_m8')
X1 = 'DM=1 DX=1 DA=1 DS=1 HOLD=2'
#  name: (plusargs, wrong partials expected?, fault expected?)
CASES = {
    'aligned': ('', False, False),
    'x_and_go_later': (X1 + ' DC=1 DP=1', False, False),
    'x_early_2': ('DC=2 DP=2 HOLD=2', False, False),
    'x_late_old_programme': (X1, True, True),
    'x_late_new_programme': (X1 + ' DP=1', True, True),          # go samples the go_bf of the phase before
    'x_late_new_programme_go_bf_on_time': (X1 + ' DP=1 GB=0', False, False),
    'x2_data_late': ('DX=1 HOLD=2', True, False),                # torn word: silent
    'x2_data_late_neighbour_word': ('DX=1 HOLD=1', True, False),
    'xab_data_late': ('DA=1 HOLD=2 SG=3', True, False),
    'x2_data_late_one_copy': ('DX=1 HOLD=2 RB=1', False, False),
    'xab_data_late_one_copy': ('DA=1 HOLD=2 SG=3 RB=1', False, False),
    'x2_data_late_copy_same_position': ('DX=1 HOLD=2 RB=1 PB=1', True, True),
}


def patch(R):
    p=R+'/rtl/dsrom_sys/s81_die_bind/test/bf_die_pair_static.sv'; t=open(p).read()
    assert t.count('.xb(xb)')==1 and t.count('.x0(x0), .x1(x1)')==1 and t.count('u_prog (.ck(clk), .rst_n(rst_n), .go(go)')==1
    t=t.replace('.xb(xb)','.xb(xb_k)').replace('.x0(x0), .x1(x1)','.x0(x0_k), .x1(x1_k)')
    t=t.replace('e0 (.cfg(cfg), .go(go)','e0 (.cfg(cfg_k), .go(go_k)'); assert 'go_k)' in t
    t=t.replace('u_prog (.ck(clk), .rst_n(rst_n), .go(go)','u_prog (.ck(clk), .rst_n(rst_n), .go(go_p)')
    ins='''
    integer DM=0,DX=0,DA=0,DS=0,DC=0,DP=0,HOLD=0;
    initial begin void'($value$plusargs("DM=%d",DM));void'($value$plusargs("DX=%d",DX));void'($value$plusargs("DA=%d",DA));void'($value$plusargs("DS=%d",DS));void'($value$plusargs("DC=%d",DC));void'($value$plusargs("DP=%d",DP));void'($value$plusargs("HOLD=%d",HOLD));
      $display("XGOBF DM %0d DX %0d DA %0d DS %0d DC %0d DP %0d HOLD %0d",DM,DX,DA,DS,DC,DP,HOLD); end
    // HOLD: the source keeps each data word (1024 bits) until the next valid beat
    reg [1023:0] hd = 0; always @(posedge clk) if (xb_v) hd <= xb_d;
    integer SG=0; initial void'($value$plusargs("SG=%d",SG));     // the bench sends one 256-bit group per beat (xb_sv = 1): SG = which
    wire [43:0] mg = {32'(xb[43:12]) << (8*SG), 4'(xb[11:8] << SG), xb[7:0]};
    wire [1023:0] sd = xb_v ? xb_d : (HOLD == 2) ? 1024'd0 : (HOLD != 0) ? hd : ~hd;   // HOLD 0: other data on the bus between beats
    integer RB=0,RA=0,PB=0; initial begin void'($value$plusargs("RB=%d",RB));void'($value$plusargs("RA=%d",RA));void'($value$plusargs("PB=%d",PB)); $display("XGOBF RB %0d RA %0d PB %0d",RB,RA,PB); end
    localparam integer SW=1068+549; reg [SW-1:0] sh [0:15]; reg [54:0] sc [0:15]; integer si,sj; initial for(si=0;si<16;si=si+1) begin sh[si]=0; sc[si]=0; end
    function automatic isv(input [SW-1:0] s); isv = s[549+4] | s[548]; endfunction
    function automatic [SW-1:0] cp(input [SW-1:0] s); begin cp=s; if (PB==0) begin cp[549+2+:2]=2'b11; cp[266+278+:2]=2'b11; end end endfunction
    reg [SW-1:0] fo; reg ff;
    always @* begin sh[0]={sd,mg,x0,x1}; sc[0]={cfg,go}; fo=sh[RB]; ff=isv(fo);
      for(sj=1;sj<=RB;sj=sj+1) if(!ff && isv(sh[RB-sj])) begin fo=cp(sh[RB-sj]); ff=1; end
      for(sj=1;sj<=RA;sj=sj+1) if(!ff && isv(sh[RB+sj])) begin fo=cp(sh[RB+sj]); ff=1; end end
    always @(posedge clk) for(si=1;si<16;si=si+1) begin sh[si]<=sh[si-1]; sc[si]<=sc[si-1]; end
    wire [1067:0] fb; wire [548:0] fx; assign {fb,fx}=fo; wire [54:0] fc=sc[RB];
    reg [1067:0] hb [0:31]; reg [548:0] hx [0:31]; reg [54:0] hc [0:31]; integer i;
    initial for (i=0;i<32;i=i+1) begin hb[i]=0; hx[i]=0; hc[i]=0; end
    always @(posedge clk) begin hb[1] <= fb; hx[1] <= fx; hc[1] <= fc; for (i=2;i<32;i=i+1) begin hb[i]<=hb[i-1]; hx[i]<=hx[i-1]; hc[i]<=hc[i-1]; end end
    wire [1067:0] b0 = fb;
    wire [1067:0] bm = DM==0 ? b0 : hb[DM], bx = DX==0 ? b0 : hb[DX], ba = DA==0 ? b0 : hb[DA];
    integer GB=-1; initial void'($value$plusargs("GB=%d",GB));   // go_bf (meta bit 0) with its own delay
    wire gbk = GB<0 ? bm[0] : GB==0 ? b0[0] : hb[GB][0];
    wire [1067:0] xb_k = {ba[1067:536], bx[535:44], bm[43:1], gbk};
    wire [282:0] x0_k; wire [265:0] x1_k; assign {x0_k,x1_k} = DS==0 ? fx : hx[DS];
    wire [53:0] cfg_k; wire go_k; assign {cfg_k,go_k} = DC==0 ? fc : hc[DC];
    wire go_p = DP==0 ? fc[0] : hc[DP][0];
    reg go_kd = 0; always @(posedge clk) go_kd <= go_p;
'''
    a='    wire [1:0]    st;\n'; assert t.count(a)==1; t=t.replace(a,a+ins)
    # descriptor index follows the delayed go of the producer
    b='begin go_d <= go; if (rst_n && go && !go_d) nph <= nph + 1; end'; assert t.count(b)==1
    t=t.replace(b,'begin go_d <= go_p; if (rst_n && go_p && !go_d) nph <= nph + 1; end')
    i0=t.index('    reg go_d = 1\'b0;'); i1=t.index('    wire [1:0]    st;\n')
    assert i1<i0
    open(p,'w').write(t)
    q=R+'/tools/s81/bf_txn_bench.py'; s=open(q).read()
    n=s.count('$fatal(1, "DIFF TXN lane=%0d n=%0d ref=%h shadow=%h",'); assert n==2,n
    s=s.replace('$fatal(1, "DIFF TXN lane=%0d n=%0d ref=%h shadow=%h",','t_bad = t_bad + 1; if (t_bad <= 3) $display("DIFF TXN lane=%0d n=%0d ref=%h shadow=%h",') if 0 else s
    s=s.replace('!== t_ref[t_im][t_nr[t_im]]) $fatal(1, "DIFF TXN','!== t_ref[t_im][t_nr[t_im]]) t_bug(1, "DIFF TXN')
    s=s.replace('!== t_ref[t_im][t_ns[t_im]]) $fatal(1, "DIFF TXN','!== t_ref[t_im][t_ns[t_im]]) t_bug(1, "DIFF TXN')
    assert s.count('t_bug(1,')==2
    s=s.replace('t_bug(1, "DIFF TXN lane=%0d n=%0d ref=%h shadow=%h",\n                    t_im,','t_bug(t_im,'); assert s.count('t_bug(t_im,')==2
    s=s.replace("    reg t_rf = 1'b0, t_sf = 1'b0;","""    integer t_bad = 0;
    task t_bug(input integer l, input integer n, input [61:0] r, input [61:0] v); begin t_bad = t_bad + 1; if (t_bad <= 2) $display("DIFF TXN lane=%0d n=%0d ref=%h shadow=%h t=%0t", l, n, r, v, $time); end endtask
    final $display("XGOBF wrong=%0d fault_ref=%b fault_shadow=%b", t_bad, t_rf, t_sf);
    reg t_rf = 1'b0, t_sf = 1'b0;""")
    assert s.count('.xb(xb)')==2
    s=s.replace("count('.xb(xb)')","count('.xb(xb_k)')").replace("replace('.xb(xb)', '.xb_data(xb[1067:44]), .xb_meta(xb[43:0])')","replace('.xb(xb_k)', '.xb_data(xb_k[1067:44]), .xb_meta(xb_k[43:0])')")
    m="        cmd[1:1] = defs\n"; assert s.count(m)==1; s=s.replace(m,"        cmd[1:1] = defs + ['-MAKEFLAGS','OPT_FAST=-O0 OPT_SLOW=-O0 OPT_GLOBAL=-O0']\n")
    open(q,'w').write(s)


def build(work):
    tree = work / 'tree'
    if tree.exists():
        raise SystemExit(f'{tree} exists: give a new --work')
    for d in COPY:
        shutil.copytree(ROOT / d, tree / d)
    patch(str(tree))
    env = dict(os.environ, GIT_CEILING_DIRECTORIES=str(work), CCACHE_DISABLE='1')
    # the driver compiles, then runs the untouched case once; its own verdict is not used here
    subprocess.run([sys.executable, 'tools/s81/bf6_front_n32_bench.py', '--work', str(work / 'w'), '--case', 'n32soq'],
                   cwd=tree, env=env, stdout=(work / 'build.log').open('w'), stderr=subprocess.STDOUT)
    exe = work / 'w/n32soq/obj_bfcolumn/Vtb_bfcolumn'
    if not exe.is_file():
        raise SystemExit(f'no simulator was built: {work / "build.log"}')
    return exe


def run(exe, work, name):
    args, wrong, fault = CASES[name]
    d = work / 'runs' / name
    d.mkdir(parents=True, exist_ok=True)
    p = subprocess.run([str(exe), f'+OT_ROM_DIR={work / "w/mapped_rom_images"}', *('+' + a for a in args.split())], cwd=d,
                       capture_output=True, text=True, timeout=3600)
    (d / 'run.log').write_text(p.stdout + p.stderr)
    m = re.search(r'XGOBF wrong=(\d+) fault_ref=(\d) fault_shadow=(\d)', p.stdout)
    n = re.search(r'compared=(\d+)', p.stdout)
    ok = bool(m and n and int(n[1]) > 0 and m[2] == '0' and (int(m[1]) > 0) == wrong and (m[3] == '1') == fault)
    print(f'{"ok  " if ok else "FAIL"} {name:38s} {args:34s} wrong {m[1] if m else "?"} of {n[1] if n else "?"}, fault '
          f'{m[3] if m else "?"} (expected {"wrong" if wrong else "0 wrong"}, {"fault" if fault else "no fault"})', flush=True)
    return ok


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--work', type=Path)
    ap.add_argument('--case', nargs='*', choices=list(CASES), default=list(CASES))
    ap.add_argument('--jobs', type=int, default=4)
    ap.add_argument('--list', action='store_true')
    a = ap.parse_args(argv)
    if a.list:
        for k, v in CASES.items():
            print(k, v)
        return 0
    if a.work is None:
        ap.error('--work is required')
    a.work = a.work.resolve()
    a.work.mkdir(parents=True, exist_ok=True)
    exe = build(a.work)
    with ThreadPoolExecutor(a.jobs) as ex:
        res = list(ex.map(lambda n: run(exe, a.work, n), a.case))
    print(f'BF_INPUT_SKEW {"PASS" if all(res) else "FAIL"} {sum(res)}/{len(res)}')
    return 0 if all(res) else 1


if __name__ == '__main__':
    raise SystemExit(main())
