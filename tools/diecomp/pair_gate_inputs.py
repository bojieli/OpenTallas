#!/usr/bin/env python3
"""AUTOLOOP/CONS-KV: the two inline scripts of the KV image gate (results/rtl/kv_img_mu833_1203_onet/gate.sh, KV-CAL2-I /
KV-PERIOD) as one tool, run with cwd = the compile tree.
  pair_gate_inputs.py bench GATE_DIR IMG OUT [BASE_TARGET1]   boot-bench inputs (events, starts, 4 mutant images)
  pair_gate_inputs.py equality GATE_DIR IMG BENCH WORK OUT    compute command calendar equality / link / unit checks"""
import json
import pickle
import shutil
import sys
from pathlib import Path


def imports():
    for p in ("tools", "tools/qwen_kv_die", "."):
        sys.path.insert(0, p)


def bench(gate, img, out):
    from tools.qwen_static_schedule import mu_calendar as MC
    gate, img, out = Path(gate), Path(img), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    fs = pickle.load(open(gate / "fs_in.pkl", "rb"))
    MC.KV_PHASE.update(fs["PHASE"])
    MC.KV_ATT_END = fs["ATT_END"]
    MC.KV_LINK = fs["LINK"]
    assert MC.KV_LINK, "this gate is for a link-calendar frame"
    rd = lambda p: [int(x, 16) for x in open(p).read().split()]
    su = rd(gate / "cmp_su/target1.hex")
    rows = MC.kv_rows_from_image(su)
    st, cal = MC.kv_frame_search(rows, fs["F"], filler_tokens=1)
    gaps, _ = MC.kv_gap_table(cal)
    starts = MC.kv_frame_starts(cal)
    MC.check_kv_programme(rows, gaps, starts, cal["H"])
    H = cal["H"]
    image = rd(img / "cmp_mu833/target1.hex")
    assert MC.kv_layer_image_mu(su, gaps) == image, "bench image differs from the boot image"
    st2 = {u: [s + k * H for k in range(2) for s in ss] for u, ss in starts.items()}
    hexw = lambda name, ws: (out / name).write_text("".join(f"{w:016x}\n" for w in ws))
    hexw("target1.hex", image)
    shutil.copyfile(gate / "cmp_su/target3.hex", out / "target3.hex")
    (out / "bench_starts.txt").write_text("".join(f"{s} {u} {i}\n" for s, u, i in
                                                  sorted((s, u, i) for u, ss in st2.items() for i, s in enumerate(ss))))
    ev = MC.kv_event_list(rows, gaps, st2)
    (out / "bench_events.txt").write_text("".join(f"{c} {u} {s} {m}\n" for c, u, s, m in ev))
    g0 = [list(g) for g in gaps]
    g0[0][5] = 7
    hexw("mut_u0gap.hex", MC.kv_layer_image_mu(su, g0))
    gc = [list(g) for g in gaps]
    b1 = st2[1][0] + gc[1][0]
    c0 = [c for c, u, s, m in ev if u == 0 and c > b1][0]
    gc[1][0] += c0 - b1
    hexw("mut_collide.hex", MC.kv_layer_image_mu(su, gc))
    hexw("mut_sealwrong.hex", su)
    print("bench inputs: event edges", len(ev), "H", H, "starts", starts)


def equality(gate, img, benchdir, work, out):
    from tools.qwen_static_schedule import mu_qc_cal as Q
    gate, img, work = Path(gate), Path(img), Path(work)
    fs = pickle.load(open(gate / "fs_in.pkl", "rb"))
    inp, qimg = work / "qcin", work / "qcimg"
    inp.mkdir(parents=True, exist_ok=True)
    qimg.mkdir(parents=True, exist_ok=True)
    (inp / "kv_fs_inputs.json").write_text(json.dumps(fs) + "\n")
    shutil.copyfile(gate / "link/pair_calendar.json", inp / "pair_calendar.json")
    shutil.copyfile(Path(benchdir) / "bench_starts.txt", inp / "kv_bench_starts.txt")
    for n in ("target1.hex", "target3.hex"):
        shutil.copyfile(img / "cmp_mu833" / n, qimg / n)
    shutil.copyfile(img / "img_bnd/d2d_cal_image.svh", qimg / "d2d_cal_image.svh")
    shutil.copyfile(gate / "link/image/price.json", qimg / "price.json")
    d = Q.load(qimg, inp)
    cal = Q.build(d, link=True)
    f, rec = Q.check(cal, d)
    lf, lr = Q.check_link(cal, d)
    uf = Q.check_unit_windows(cal, cal["inputs"]["dv_l0_front"])
    res = dict(frame_equality=dict(verdict="FAIL" if f else "PASS", failures=f, **rec),
               link_calendar=dict(verdict="FAIL" if lf else "PASS", failures=lf, **lr),
               unit_windows_as_played=dict(verdict="FAIL" if uf else "PASS", failures=uf))
    Path(out).write_text(json.dumps(res, indent=1, default=str) + "\n")
    print("QC_CAL", {k: v["verdict"] for k, v in res.items()})
    return 1 if f or lf or uf else 0


if __name__ == "__main__":
    imports()
    mode, args = sys.argv[1], sys.argv[2:]
    if mode == "bench":
        bench(*args[:3])
    elif mode == "equality":
        sys.exit(equality(*args))
    else:
        sys.exit(__doc__)
