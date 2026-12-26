#!/usr/bin/env python3
"""KV-CAL15 10-20: die-composed embedding calendar model for tb_kvcal15_emb_die.sv.

The production es_cfg images (kv_static_programme.es_cfg_words) are compiled by kvjc3_pc_chain.emb_calendar.  On the
route-A static die the PC chain sees per-stack DOWN relays (kvs_ctl.o_hroot -> hroot [+ HROOT_LAND chain] -> kvpc_31) and
RETURN relays (kvpc_31 -> hroot [+ HROOT_LAND embedding] -> kvs_emb), the join start reaches join4_cal `skew` edges before
the fan root, and OT_KV_EMB_PJ delays every join word one edge.  This writes the bench inputs:

  boot.memh   the es_cfg bus words the compiler emits for (down, ret + skew)      [= kv_static_programme law]
  words.memh  expected join word edges relative to the JOIN start (+ PIPE_JOIN)
  bench.svh   `defines: per-stack DUT delay lines (the die's real relays), root-start skew, PIPE_JOIN

Mutants (--mut): 1 = compile without the root/join skew, 2 = compile one return edge short (the HROOT_LAND return
+1 missed), 3 = expectation without the PIPE_JOIN edge, 4 = compile at relays 0 (today's production es_cfg).  Each must FAIL.

--chain FILE (12-25) = the registers between the PCs of a bound die (kvjc3_pc_chain.load_chain); the bench then plays the bound
station.  Mutants with it: 5 = compiled without the table (the calendar up to 12-25: one register per PC, none between),
6 = two registers per PC but none between them, 7 = one register of the pair WN 17>16 missed, 8 = one of ES 8>9 missed.

    kvcal15_emb_die_model.py --down 83,25,72,16 --ret 67,21,77,32 --skew 1 --pj 1 --out DIR [--mut N] [--window W]

KV-EMBWIN16 10-20: --window W (token-run embedding window, d2d_link_calendar --emb-window) adds the row header deadline:
OT_KC15_HDR = the row_tx slot (header slot + emb_tx_slot relay) - the fan root start (RESULT at the KV d2d + svc relays to
kvs_ctl), the kv_static_programme.emb_fill law; the bench requires the measured last join word + 1 <= OT_KC15_HDR (edges
from the join start: the law counts from the root start, i.e. it is conservative by the root/join skew).
"""
import argparse
import json
from pathlib import Path

import kvjc3_pc_chain as C3


def wrong_chain(chain, mut):
    if mut == 5:
        return None
    if mut == 6:
        return dict(chain, out=[[0] * 31] * 4, back=[[0] * 31] * 4)
    c = dict(chain, out=[list(x) for x in chain['out']], back=[list(x) for x in chain['back']])
    row, k = {7: (c['out'][1], 16), 8: (c['back'][2], 8)}[mut]
    if row[k] == 0:
        raise ValueError(f'mutant {mut}: the pair has no register to miss')
    row[k] -= 1
    return c


def chain_defines(chain):
    word = lambda at: sum(n << (6 * (32 * s + p)) for s in range(4) for p, n in at(s))
    out = word(lambda s: list(enumerate(chain['out'][s])))
    back = word(lambda s: [(p + 1, n) for p, n in enumerate(chain['back'][s])])
    return f"`define OT_KC15_CHAIN\n`define OT_KC15_OUT 768'h{out:x}\n`define OT_KC15_BACK 768'h{back:x}\n"


def build(down, ret, skew, pj, mut=0, ctrl_lat=92, chain=None, scale_gap=None):
    m_down = [0] * 4 if mut == 4 else list(down)
    m_ret = [0] * 4 if mut == 4 else [r + (0 if mut == 1 else skew) - (1 if mut == 2 else 0) for r in ret]
    cal = C3.emb_calendar(ctrl_lat, m_down, return_relay=m_ret, scale_gap=scale_gap, chain=wrong_chain(chain, mut) if mut >= 5 else chain)
    words = C3.boot_words(cal)
    exp_pj = 0 if mut == 3 else pj
    exp = [dict(edge=w['edge'] + exp_pj, scale=w['scale'], word=w['word']) for w in cal['words']]
    return cal, words, exp


def header_deadline(window, svc_root=4, slot=1):
    """OT_KC15_HDR for a token-run embed window: row_tx slot - fan root start on the production link calendar layout"""
    import gzip
    import sys
    import tempfile
    root = Path(__file__).resolve().parents[2]
    sys.path.insert(0, str(root / 'tools/qwen_split'))
    import d2d_link_calendar as L
    with tempfile.TemporaryDirectory() as t:
        tp = Path(t) / 'tp.json'
        tp.write_bytes(gzip.decompress((root / 'results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz').read_bytes()))
        _, lay = L.program_profile(8, 7, str(tp), emb_window=window, host_stages=0, st_ofs=40)   # --pinreg txl/phy
    r = lay['hbm_embedding_budget']['result_at_kv_host'] + svc_root
    return lay['emb_header_send'] + slot - r, dict(window=lay['embed']['cycles'], header_slot=lay['emb_header_send'],
                                                    root_start=r, row_tx_slot=lay['emb_header_send'] + slot)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--down', required=True)
    ap.add_argument('--ret', required=True)
    ap.add_argument('--skew', type=int, default=0)
    ap.add_argument('--pj', type=int, default=0)
    ap.add_argument('--mut', type=int, default=0)
    ap.add_argument('--out', type=Path, required=True)
    ap.add_argument('--window', type=int, default=None, help='embed window: add the row header deadline check')
    ap.add_argument('--chain', type=Path, default=None, help='registers between the PCs (kvjc3_pc_chain.load_chain)')
    ap.add_argument('--ctrl-lat', type=int, default=92)
    ap.add_argument('--scale-gap', type=int, default=None)
    a = ap.parse_args()
    if a.mut >= 5 and a.chain is None:
        raise SystemExit('mutants 5..8 need --chain')
    chain = C3.load_chain(a.chain) if a.chain else None
    down = [int(x) for x in a.down.split(',')]
    ret = [int(x) for x in a.ret.split(',')]
    if len(down) != 4 or len(ret) != 4 or min(down + ret) < 0 or a.skew < 0 or a.pj not in (0, 1):
        raise SystemExit('need 4 nonnegative down / ret, skew >= 0, pj 0|1')
    cal, words, exp = build(down, ret, a.skew, a.pj, a.mut, a.ctrl_lat, chain, a.scale_gap)
    hdr, hinfo = header_deadline(a.window) if a.window is not None else (None, None)
    a.out.mkdir(parents=True, exist_ok=True)
    (a.out / 'boot.memh').write_text(''.join(f'{ad:02x}{dt:016x}\n' for ad, dt in words))
    (a.out / 'words.memh').write_text(''.join(f'{w["edge"]:04x}{w["scale"]:01x}{w["word"]:02x}\n' for w in exp))
    (a.out / 'bench.svh').write_text(''.join(f'`define OT_KC15_DN{s} {d}\n' for s, d in enumerate(down)) +
                                     ''.join(f'`define OT_KC15_RT{s} {r}\n' for s, r in enumerate(ret)) +
                                     (chain_defines(chain) if chain else '') +
                                     f'`define OT_KC15_LAT {a.ctrl_lat}\n`define OT_KC15_SKEW {a.skew}\n`define OT_KC15_PJ {a.pj}\n'
                                     f'`define OT_KC15_LAST {exp[-1]["edge"]}\n' +
                                     (f'`define OT_KC15_HDR {hdr}\n' if a.window is not None else ''))
    (a.out / 'model.json').write_text(json.dumps(dict(down=down, ret=ret, skew=a.skew, pj=a.pj, mut=a.mut,
                                                      last_word=exp[-1]['edge'], header_deadline=hdr, header=hinfo, calendar={k: cal[k] for k in (
                                                          'issue', 'code_return', 'first_root_beat', 'scale_root_beat',
                                                          'last_word', 'beat_segments', 'relay', 'return_relay')}), indent=1) + '\n')
    print(f'down {down} ret {ret} skew {a.skew} pj {a.pj} mut {a.mut}: last join word {exp[-1]["edge"]} '
          f'(rel join start), boot words {len(words)}' + (f', header deadline {hdr} (window {a.window})' if hdr is not None else ''))


if __name__ == '__main__':
    main()
