#!/usr/bin/env python3
"""KV-PERIOD 2026-12-03: cross-die period / image consistency check of the Qwen ROM pair (compute die + KV die).

One token period T and one D2D pair image must reach every consumer:
  frame        RECORD/price.json  frame F, H, T_latency_user, user 0 token starts     (KV programme, host starts)
  compute cmd  RECORD/link/dv/receipt.json H, T; user0_face_starts.json                (qfd_tt_ctlm_dv ROMs, face T calendar)
  link         RECORD/link/pair_calendar.json program.token_period
  pair image   RECORD/d2d_cal_image.svh                                                (what the KV programme was compiled on)
  compute end  the include of rtl/qwen_split/qfd_sysface_cseq_single.sv                (netlist constants of u_cseq)
  KV end       RECORD/kv_dcal.profile.json and/or --kv-profile                         (calendar ROM u_dcal.u_profile content)

Rules (each failure is one line; exit 1 on any):
  R1  H == F x T, and user 0's token starts are k x T
  R2  compute command calendar H / T == the frame's
  R3  link calendar token period == T
  R4  pair image D2D_TOKEN_PERIOD == T
  R5  compute-end image == the record's pair image, every D2D_* constant (period, first token, admission, START,
      segment bases, all four calendar images, TXDP)
  R6  KV calendar profile == the K half of the record's pair image (PERIOD, FIRST_OFS, ADM_OFS, ADM_LEN, SEG bases, START)
  R7  user 0 face layer starts (stages 2..36) == the pair image START table; every start < T

usage: xdie_period_check.py [--record DIR] [--compute-image SVH] [--kv-profile JSON ...] [--json OUT]
Defaults: record = the directory of tools/uarch_model.py qwen_kv_mu_frame_price's record; compute image = the file
qfd_sysface_cseq_single.sv includes.  Stdlib only."""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CSEQ = 'rtl/qwen_split/qfd_sysface_cseq_single.sv'
LP = re.compile(r"localparam\s+(?:integer|\[[^\]]+\])\s+(D2D_\w+)\s*=\s*([^;]+);")


def parse_image(text):
    """{name: int} of every D2D_* localparam of a d2d_cal_seq_image.py image"""
    out = {}
    for n, v in LP.findall(text):
        v = v.strip()
        m = re.fullmatch(r"\d+'h([0-9a-fA-F_]+)", v)
        out[n] = int(m.group(1).replace('_', ''), 16) if m else int(v)
    return out


def starts_of(img):
    s = img['D2D_CAL_START']
    return [(s >> (20 * i)) & 0xfffff for i in range(36)]


def default_record(root=ROOT):
    m = re.search(r'def qwen_kv_mu_frame_price\(record="([^"]+)/price\.json"', (root / 'tools/uarch_model.py').read_text())
    if not m:
        raise SystemExit('xdie_period_check: tools/uarch_model.py names no record of the frame price')
    return root / m.group(1)


def default_compute_image(root=ROOT):
    src = root / CSEQ
    m = re.search(r'`include\s+"([^"]+\.svh)"', src.read_text())
    if not m:
        raise SystemExit(f'xdie_period_check: {CSEQ} includes no pair image')
    return (src.parent / m.group(1)).resolve()


def check(price, receipt, face_starts, pair_cal, rec_img, c_img, profiles):
    """every argument is parsed data (profiles: [(name, dict)]); None = that input is absent -> its own failure.
    -> (failures [str], facts dict)"""
    bad = []
    need = dict(price=price, receipt=receipt, face_starts=face_starts, pair_calendar=pair_cal, record_image=rec_img,
                compute_image=c_img)
    for k, v in need.items():
        if v is None:
            bad.append(f'R0 input missing: {k}')
    if not profiles:
        bad.append('R0 input missing: KV calendar profile (RECORD/kv_dcal.profile.json or --kv-profile)')
    facts = {}
    T = None
    if price is not None:
        fr = price['frame']; F, H, T = fr['F'], fr['H'], fr['T_latency_user']
        facts.update(F=F, H=H, T=T)
        if H != F * T:
            bad.append(f'R1 H {H} != F {F} x T {T}')
        u0 = fr.get('token_starts', {}).get('0')
        if u0 is not None and u0 != [k * T for k in range(len(u0))]:
            bad.append(f'R1 user 0 token starts {u0} are not k x T {T}')
        if receipt is not None and (receipt.get('H'), receipt.get('T')) != (H, T):
            bad.append(f"R2 compute command calendar H/T {receipt.get('H')}/{receipt.get('T')} != frame {H}/{T}")
        if pair_cal is not None:
            lp = pair_cal['program']['token_period']; facts['link_token_period'] = lp
            if lp != T:
                bad.append(f'R3 link calendar token period {lp} != frame T {T}')
        if rec_img is not None:
            facts['record_image_period'] = rec_img.get('D2D_TOKEN_PERIOD')
            if rec_img.get('D2D_TOKEN_PERIOD') != T:
                bad.append(f"R4 record pair image D2D_TOKEN_PERIOD {rec_img.get('D2D_TOKEN_PERIOD')} != frame T {T}")
    if rec_img is not None and c_img is not None:
        facts['compute_image_period'] = c_img.get('D2D_TOKEN_PERIOD')
        for n in sorted(set(rec_img) | set(c_img)):
            a, b = c_img.get(n), rec_img.get(n)
            if a != b:
                show = (lambda v: v if v is None or v < 1 << 32 else f'{v:x}'[-24:])
                bad.append(f'R5 compute-end image {n} {show(a)} != record pair image {show(b)}')
    if rec_img is not None:
        want = dict(PERIOD=rec_img.get('D2D_TOKEN_PERIOD'), FIRST_OFS=rec_img.get('D2D_FIRST_TOKEN'),
                    ADM_OFS=rec_img.get('D2D_ADM_OFS'), ADM_LEN=rec_img.get('D2D_ADM_LEN'),
                    TX_SEG1=rec_img.get('D2D_CAL_K_TX_SEG1'), RX_SEG1=rec_img.get('D2D_CAL_K_RX_SEG1'),
                    TX_SEG2=rec_img.get('D2D_CAL_K_TX_SEG2'), RX_SEG2=rec_img.get('D2D_CAL_K_RX_SEG2'),
                    START=starts_of(rec_img))
        for name, pr in profiles:
            for k, v in want.items():
                if pr.get(k) != v:
                    g = pr.get(k)
                    if k == 'START' and isinstance(g, list):
                        d = [i for i, (x, y) in enumerate(zip(g, v)) if x != y]
                        bad.append(f'R6 KV profile {name} START differs from the pair image at entries {d[:6]} (of {len(d)})')
                    else:
                        bad.append(f'R6 KV profile {name} {k} {g} != pair image K half {v}')
        if face_starts is not None:
            st = starts_of(rec_img)
            for e in face_starts:
                s, c = e['stage'], e['cycle']
                if 2 <= s <= 36 and c != st[s - 1]:
                    bad.append(f'R7 user 0 face start of stage {s} at {c} != pair image START {st[s - 1]}')
                if T is not None and not 0 <= c < T:
                    bad.append(f'R7 user 0 face start of stage {s} at {c} outside the token period {T}')
    return bad, facts


def load(record, compute_image, kv_profiles):
    record = Path(record)
    rd = lambda p: json.loads(p.read_text()) if p.is_file() else None
    img = lambda p: parse_image(p.read_text()) if p.is_file() else None
    profiles = []
    p = record / 'kv_dcal.profile.json'
    if p.is_file():
        profiles.append((str(p.name), json.loads(p.read_text())))
    for q in kv_profiles:
        profiles.append((str(q), json.loads(Path(q).read_text())))
    return dict(price=rd(record / 'price.json'), receipt=rd(record / 'link/dv/receipt.json'),
                face_starts=rd(record / 'link/dv/user0_face_starts.json'), pair_cal=rd(record / 'link/pair_calendar.json'),
                rec_img=img(record / 'd2d_cal_image.svh'), c_img=img(Path(compute_image)), profiles=profiles)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--record', type=Path, default=None)
    ap.add_argument('--compute-image', type=Path, default=None)
    ap.add_argument('--kv-profile', type=Path, action='append', default=[])
    ap.add_argument('--json', type=Path, default=None)
    a = ap.parse_args(argv)
    record = a.record or default_record()
    cimg = a.compute_image or default_compute_image()
    bad, facts = check(**load(record, cimg, a.kv_profile))
    rel = lambda p: str(Path(p).resolve().relative_to(ROOT)) if str(Path(p).resolve()).startswith(str(ROOT)) else str(p)
    out = dict(schema='opentallas.qwen_pair.xdie_period_check.v1', verdict='FAIL' if bad else 'PASS', record=rel(record),
               compute_image=rel(cimg), kv_profiles=[rel(p) for p in a.kv_profile], facts=facts, failures=bad)
    if a.json:
        a.json.write_text(json.dumps(out, indent=1) + '\n')
    for b in bad:
        print('FAIL', b)
    print(f"XDIE_PERIOD {out['verdict']} record {out['record']} T {facts.get('T')} failures {len(bad)}")
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
