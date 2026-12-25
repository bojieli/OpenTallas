"""drt_end_early.py + the watchdog's end-early pass + the GRT hold-chunk baseline (PLATEAU-ECO 12-05)"""
import os
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "physical", "common_flow"))
import drt_end_early as E
import noprog_watchdog as W


def log(counts, secs=600, running=None):
    out = ["detailed_route -output_drc /work/r/5_route_drc.rpt -droute_end_iter 64 -verbose 1 -drc_report_iter_step 5"]
    for i, v in enumerate(counts):
        out += ["[INFO DRT-0195] Start %dth optimization iteration." % i, "    Completing 100%% with %d violations." % v,
                "    elapsed time = 00:%02d:%02d, memory = 1.0 (MB)." % divmod(secs, 60), "[INFO DRT-0198] Complete detail routing."[:0]]
    out += ["[INFO DRT-0195] Start %dth stubborn tiles iteration." % len(counts)]
    if running is not None:
        out.append("    Completing 90%% with %d violations." % running)
    return "\n".join(out) + "\n"


def test_flat_low_plateau_ends():
    ok, why, rec = E.decide(E.iterations(log([500] * 20 + [1] * 10, running=1)), 600)
    assert ok, why
    assert rec["iteration"] == 30 and rec["violations_now"] == 1 and rec["best_first_iteration"] == 20


def test_not_ended():
    flat = [500] * 20
    assert not E.decide(E.iterations(log(flat + [9, 7, 5, 3, 2, 2, 2, 2], running=2)), 9000)[0]            # 2 is 4 iterations old
    assert not E.decide(E.iterations(log(flat + [1] * 10, running=1)), 0, flat_h=3.0)[0]                     # too short in wall time
    assert not E.decide(E.iterations(log(flat + [47] * 10, running=47)), 9000)[0]                            # above the healthy limit
    assert E.decide(E.iterations(log(flat + [47] * 10, running=47)), 9000, max_viol=100)[0]                  # the stalled limit
    assert not E.decide(E.iterations(log(flat + [3] * 10, running=2)), 9000)[0]                              # running iteration gaining
    assert not E.decide(E.iterations(log(flat + [0], running=None)), 9000)[0]
    assert not E.decide([], 0)[0]


def test_router_config_found_only_when_every_field_matches():
    want = {"threads": 8, "end_iter": 64, "report_step": 5, "drc_file": "/work/run/reports/asap7/x/base/5_route_drc.rpt"}
    mem = bytearray(1 << 16)
    base, spath = 4096, 40000
    mem[spath:spath + len(want["drc_file"])] = want["drc_file"].encode()
    struct.pack_into("<QQ", mem, base + E.OFF_DRC_FILE, spath, len(want["drc_file"]))
    struct.pack_into("<i", mem, base + E.OFF_RPT_STEP, 5)
    struct.pack_into("<i", mem, base + E.OFF_THREADS, 8)
    mem[base + E.OFF_BATCH:base + E.OFF_BATCH + 16] = E.ANCHOR
    struct.pack_into("<3if i i".replace(" ", ""), mem, base + E.OFF_ACCESS, 3, 3, 10, 0.4, 18, 64)
    read = lambda a, n: bytes(mem[a:a + n])
    regions = [(0, len(mem), "[heap]")]
    assert E.find_configs(regions, read, want, chunk=1024) == [base]
    assert E.find_configs(regions, read, dict(want, end_iter=32)) == []
    assert E.find_configs(regions, read, dict(want, drc_file="/work/other.rpt")) == []
    assert E.run_params(log([1]).replace("/work/r/5_route_drc.rpt", want["drc_file"])) == {"drc_file": want["drc_file"], "end_iter": 64, "report_step": 5}


def _row(tmp_path, n, verdict):
    p = tmp_path / "5_2_route.tmp.log"
    p.write_text(log([500] * 20 + [n] * 10, running=n))
    return {"stage": "5_2_route", "work": str(tmp_path), "log": str(p), "verdict": verdict, "unit": "u", "container": "c", "key": "k", "host": "epyc10", "type": "t", "kit": "/srv/x/kit"}


def test_watchdog_pass_applies_and_never_cancels_a_low_plateau(tmp_path):
    calls = []

    def run(rc):
        def f(cmd, **kw):
            calls.append(cmd)
            return subprocess.CompletedProcess(cmd, rc, "APPLIED {}" if rc == 0 else "REFUSE: 0 matches", "")
        return f

    off = str(tmp_path / "off")
    r = _row(tmp_path, 3, "PLATEAU")
    W.end_early_pass([r], 0, True, run=run(0), tool="/t.py", off=off)
    assert r["verdict"] == W.END_EARLY_VERDICT and r["end_early_applied"] and calls[-1][-1] == "--apply" and "20" in calls[-1]
    r = _row(tmp_path, 47, "NO-PROGRESS")
    W.end_early_pass([r], 0, True, run=run(4), tool="/t.py", off=off)
    assert r["verdict"] == W.LOW_PLATEAU_VERDICT and r["verdict"] not in W.BAD_VERDICTS
    assert W.decide([r], {"k": 0}, 10 ** 9, True) == []
    r = _row(tmp_path, 47, "PROGRESS")
    n = len(calls)
    W.end_early_pass([r], 0, True, run=run(0), tool="/t.py", off=off)
    assert len(calls) == n and r["verdict"] == "PROGRESS"
    r = _row(tmp_path, 500, "NO-PROGRESS")
    W.end_early_pass([r], 0, True, run=run(0), tool="/t.py", off=off)
    assert len(calls) == n and r["verdict"] == "NO-PROGRESS"
    open(off, "w").close()
    r = _row(tmp_path, 3, "PLATEAU")
    W.end_early_pass([r], 0, True, run=run(0), tool="/t.py", off=off)
    assert len(calls) == n


def test_hold_chunk_restart_is_not_no_progress():
    hdr = "Iteration | Resized | Buffers | Cloned Gates |   Area   |   WNS   |   TNS   | Endpoint"
    row = "        0 |       0 |       0 |            0 |    +0.0% | -19.181 | -27349.057 | a/D"
    text = ["[INFO GRT-0018] x", "OT_HOLD_GUARD_GRT start: hold ws -97.82 tns -160148.8 viol 7307, margin 30"]
    for k, t in ((1, 68644.9), (2, 30390.0), (3, 27349.1)):
        text += ["OT_HOLD_GUARD_GRT chunk %d: cap 200 buffers" % k, hdr, row,
                 "OT_HOLD_GUARD_GRT chunk %d: hold ws -19.18 (+2.13) tns -%s viol 3355, +200 buffers (cap 200), 2448 s" % (k, t)]
    text += ["OT_HOLD_GUARD_GRT chunk 4: cap 200 buffers", hdr, row]
    res = W.extract("grt", "\n".join(text))
    assert res["name"] == "grt_hold_TNS" and [v for _i, v in res["series"]] == [68644.9, 30390.0, 27349.1, 27349.057]
    first = W.extract("grt", "\n".join(text[:1] + text[1:2] + ["OT_HOLD_GUARD_GRT chunk 1: cap 200 buffers", hdr, row]))
    assert first["series"] == [] and first["growth_idx"] >= 0
    lines = len(text)
    v = W.judge(first, [(0, 0), (30000, first["n"])], 30060, window=W.WINDOW_S)
    assert v[0] in ("PROGRESS", "YOUNG"), v


def test_failfast_keeps_a_low_flat_route():
    import failfast_rules as F
    c = F.config_values({}, "")
    low = [(str(i), 900) for i in range(9)] + [(str(i), 2) for i in range(9, 20)]
    assert F.drt_decide(low, c, resid=True) is None
    high = [(str(i), 900) for i in range(9)] + [(str(i), 200) for i in range(9, 20)]
    assert F.drt_decide(high, c, resid=True)["rule"] == "DRT_STALL"
    assert F.drt_decide(low, dict(c, OT_FF_DRT_KEEP_LOW=0), resid=True)["violations"] == 2


def test_an_earlier_apply_is_remembered(tmp_path):
    (tmp_path / "drt_end_early.json").write_text('{"applied": true, "pid": 7}')
    assert E.applied_before(str(tmp_path), [(7, 8)])
    assert E.applied_before(str(tmp_path), [(9, 8)]) is None
    assert E.applied_before(str(tmp_path), []) is None
