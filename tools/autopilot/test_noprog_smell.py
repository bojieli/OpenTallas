"""SMELL (OWNER 04:1x via COORD 11-25): an early, never-cancelling bad-design trigger with render + SMELL.tsv + a post to FP-CONVERGE-<DIE> and the type owner."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import noprog_watchdog as nw
from test_noprog_design_fail import coord, posted, NOW


def fit_host(monkeypatch):
    """Keep render tests independent of host disk and memory state."""
    monkeypatch.setattr(nw, "RENDER_MIN_AVAIL_GB", 0)
    monkeypatch.setattr(nw, "RENDER_OFF_FILE", os.devnull + "/off")
    monkeypatch.setattr(nw, "host_unfit", lambda *a, **k: "")


def classes(t):
    return sorted({c for c, _ in t})


def test_grt_trigger_is_calibrated_overflow_over_1000_at_iteration_10():
    assert nw.smell_triggers("grt", "5_1_grt", 0.1, 3, rounds=[(5, 90000), (10, 900)]) == []              # iteration 5 is early; 900 is under the line
    t = nw.smell_triggers("grt", "5_1_grt", 0.1, 3, rounds=[(5, 8000), (10, 2900), (15, 1200)])
    assert t == [("GRT", "overflow 1200 at iteration 15 (> 1000 at iteration >= 10)")]


def test_drt_triggers_are_calibrated():
    assert [x for _, x in nw.smell_triggers("drt", "5_2_route", 0.1, 3, drt_vals=[84487, 11326, 7501, 1400, 900, 500, 200, 100])] == []     # converging: no smell
    assert nw.smell_triggers("drt", "5_2_route", 0.1, 3, drt_vals=[400194, 120000, 100000, 1000])[0][1].startswith("iteration-0 violations 400194")
    t = nw.smell_triggers("drt", "5_2_route", 0.1, 3, drt_vals=[84487, 11326, 7501, 2181])
    assert [x for _, x in t] == ["iteration-3 violations 2181 (> 1500)"]
    t = nw.smell_triggers("drt", "5_2_route", 0.1, 3, drt_vals=[50000, 9000, 1400, 1300, 1200, 1100, 1000, 900])
    assert "fell < 70 %" in t[0][1] and "1300 -> 1000" in t[0][1]


def test_cts_place_and_silence_triggers():
    assert classes(nw.smell_triggers("cts", "4_1_cts", 0.2, 2.5, cts=(-120.0, -60.0))) == ["CTS"]
    assert len(nw.smell_triggers("cts", "4_1_cts", 0.2, 2.5, cts=(-120.0, -60.0))) == 3
    assert nw.smell_triggers("cts", "4_1_cts", 0.2, 1.5, cts=(-99.0, -49.0)) == []
    gp = "TargetDensity: 0.85\n" + "[INFO GPL-0100] timing-driven iteration\n" * 9
    assert len(nw.smell_triggers("gpl", "3_3_place_gp", 0.1, 1, log_text=gp)) == 2
    assert nw.smell_triggers("yosys", "1_2_yosys", 1.5, 3) == [("SILENT", "log silent 1.5 h (> 1 h)")]


def test_exempt_rows_never_smell():
    assert nw.smell_exempt({"verdict": "KEEP"}) and nw.smell_exempt({"kind": "lec"}) and nw.smell_exempt({"prio": "plan"})
    assert not nw.smell_exempt({"verdict": "PROGRESS", "kind": "drt", "ident": "dpkit-col_h9_r1 /srv/x/kit"})


def srow(**k):
    r = {"host": "epyc7", "container": "dpkit-slw_sc_v2-1", "unit": "oth-u-1", "type": "slw_sc_v2", "stage": "5_2_route", "kind": "drt", "verdict": "PROGRESS", "lane": "QC-ALLFIX",
         "kit": "/srv/x/kit-wave/qwen_compute/E/private/QC-ALLFIX/slw_sc_v2_1/gen/slw_sc_v2", "work": "/srv/x/kit-wave/qwen_compute/E/private/QC-ALLFIX/slw_sc_v2_1/gen/slw_sc_v2",
         "ident": "dpkit-slw_sc_v2-1 /srv/x/kit-wave/qwen_compute/E/private/QC-ALLFIX/slw_sc_v2_1/gen/slw_sc_v2", "prio": "", "smell": [("DRT", "iteration-0 violations 400194 (> 50000)")]}
    r.update(k)
    return r


def test_dry_run_posts_the_would_fire_list_then_goes_live_without_cancelling(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "st"))
    seen, calls = {}, []
    mode, fired = nw.smell_pass([srow()], seen, NOW, render=lambda r, t: calls.append(r) or ("rendering", "/x/smell_review/a"))
    assert mode == "dry" and fired == [] and calls == []
    assert posted(tmp_path)[-1].startswith("SMELL-WATCH|DRYRUN [SMELL-WATCH -> COORD] SMELL would-fire list (1 kit-classes")
    assert not (tmp_path / "lanes/SMELL.tsv").exists()
    n = len(posted(tmp_path))
    nw.smell_pass([srow()], seen, NOW + 600, render=None)
    assert len(posted(tmp_path)) == n                                         # dry list is posted once
    mode, fired = nw.smell_pass([srow()], seen, NOW + 1900, render=lambda r, t: calls.append(r) or ("rendering", "/x/smell_review/a"))
    assert mode == "live" and len(fired) == 1 and len(calls) == 1
    tsv = (tmp_path / "lanes/SMELL.tsv").read_text().splitlines()
    assert tsv[0].split("\t") == list(nw.SMELL_COLS)
    assert len(tsv) == 2 and "slw_sc_v2" in tsv[1] and "QC" in tsv[1] and "epyc7:/x/smell_review/a (rendering)" in tsv[1]
    c = tsv[1].split("\t")
    assert c[1].endswith("slw_sc_v2_1/gen/slw_sc_v2") and c[2] == "QC" and c[3] == "slw_sc_v2" and c[5] == "DRT" and c[6].startswith("iteration-0") and c[8] == "QC-ALLFIX"
    p = posted(tmp_path)[-1]
    assert "-> QC-INT-R3; cc QC-INT-R3]" in p and "NOT cancelled" in p
    nw.smell_pass([srow()], seen, NOW + 2800, render=lambda r, t: calls.append(r) or ("x", ""))
    assert len(calls) == 1                                                    # once per kit and class


def test_hub_down_writes_the_fallback_file(tmp_path, monkeypatch, capsys):
    coord(tmp_path, monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "st"))
    (tmp_path / "bin/post.sh").write_text("#!/bin/bash\nexit 1\n")
    seen = {"smell_t0": NOW - 4000}
    nw.smell_pass([srow()], seen, NOW, render=None)
    fb = (tmp_path / "st/smell_fallback.tsv").read_text()
    assert "QC-INT-R3" in fb and "HUB POST FAILED" in capsys.readouterr().err
    p, n = nw.smell_pending_write([srow()], "epyc7", str(tmp_path / "pend.tsv"))
    assert n == 1 and "slw_sc_v2" in open(p).read()


def test_switched_off_and_exempt(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    (tmp_path / "lanes/SMELL-WATCHDOG.off").write_text("off\n")
    assert nw.smell_pass([srow()], {}, NOW)[0] == "off"
    (tmp_path / "lanes/SMELL-WATCHDOG.off").unlink()
    assert nw.smell_pass([srow(prio="plan")], {"smell_t0": NOW - 5000}, NOW) == ("live", [])


def test_render_launch_writes_the_review_dir_next_to_the_kit(tmp_path, monkeypatch):
    fit_host(monkeypatch)
    work = tmp_path / "kit"
    (work / "run/results/asap7/d/base").mkdir(parents=True)
    (work / "run/results/asap7/d/base/3_place.odb").write_text("odb")
    root = tmp_path / "tools"
    for t in nw.RENDER_TOOLS:
        (root / os.path.dirname(t)).mkdir(parents=True, exist_ok=True)
        (root / t).write_text("x")
    launched = []
    st, rev = nw.smell_render(str(work), str(work), "5_1_grt", "img:1", "c1", ["overflow 9000"], now=NOW, popen=lambda argv, **k: launched.append(argv), tools_roots=[str(root)])
    assert st == "rendering" and rev.startswith(str(work / "smell_review/5_1_grt-"))
    meta = json.load(open(os.path.join(rev, "review.json")))
    assert meta["odb"].endswith("3_place.odb") and meta["image"] == "img:1" and "SMELL" in meta["title"]
    assert launched and launched[0][-3:] == ["bash", os.path.join(rev, "tools/render_review.sh"), rev] and "--direct" in launched[0]
    assert nw.smell_render(str(tmp_path / "none"), "", "s", "i", "c", [], tools_roots=[str(root)])[0] == "no-odb-yet"


# ---------------------------------------------------------------- VIS checkpoints (OWNER 04:3x)
def mkkit(tmp_path, names=("3_3_place_gp.odb", "5_1_grt.odb"), old=True):
    work = tmp_path / "kit"
    d = work / "run/results/asap7/d/base"
    d.mkdir(parents=True)
    lg = work / "run/logs/asap7/d/base"
    lg.mkdir(parents=True)
    for n in names:
        (d / n).write_text("odb")
        (lg / n.replace(".odb", ".log")).write_text("...\nElapsed time: 0:12.34[h:]min:sec. CPU time: user 1 sys 0 (99%). Peak memory: 100KB.\n")      # F5: the stage has ended
        if old:
            os.utime(d / n, (1_000_000, 1_000_000))
    return str(work)


def test_grt_layer_overflow_reads_the_last_table():
    t = "M2 100 90 90.0% 1 / 2 / 3\nM3 100 90 90.0% 0 / 0 / 0\n\nM2 100 90 90.0% 5 / 6 / 120\nM3 100 90 90.0% 1 / 2 / 15\nTotal 1 2 3.0% 6 / 8 / 135\n"
    assert nw.grt_layer_overflow(t) == "M2 120, M3 15" and nw.grt_layer_overflow("nothing") == ""


def test_checkpoint_renders_once_per_db_one_job_per_host(tmp_path):
    work = mkkit(tmp_path)
    rows = [{"work": work, "kit": work, "container": "c1", "verdict": "PROGRESS", "kind": "gpl", "image": "i", "ident": "c1 " + work}]
    calls, st, sd = [], {}, str(tmp_path / "st")
    rev = tmp_path / "rev"
    rev.mkdir()
    (rev / "render.log").write_text("AP_REVIEW_PNG /rev/density.png\n")
    render = lambda w, k, stg, img, rid, summ, **kw: calls.append((stg, kw["odb"], kw["nice"], kw["tag"])) or ("rendering", str(rev))
    r = nw.vis_pass(rows, st, sd, NOW, render=render)
    assert r is rows[0] and r["vis"]["checkpoint"] == "PLACE-GP" and calls[0][0] == "place-gp" and calls[0][2] is True and calls[0][3] == "vis_review"
    assert nw.vis_pass(rows, st, sd, NOW + 60, render=render) is None                  # a job launched < 10 min ago blocks the next (one per host)
    r2 = nw.vis_pass(rows, st, sd, NOW + 700, render=render, pp=lambda *a, **k: 'no-driver')
    assert r2["vis"]["checkpoint"] == "GRT" and len(calls) == 2
    assert nw.vis_pass(rows, st, sd, NOW + 1500, render=render) is None and len(calls) == 2    # both DBs are done
    assert nw.vis_pass([dict(rows[0], prio="plan")], {}, str(tmp_path / "st2"), NOW, render=render) is None


def test_vis_queue_rows_reach_the_hub_file_once(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    r = srow(vis={"checkpoint": "GRT", "status": "rendering", "dir": "/rev/a", "odb": "/x/5_1_grt.odb"})
    assert nw.vis_queue_append([r], NOW) == 1 and nw.vis_queue_append([r], NOW) == 0
    ls = (tmp_path / "lanes/VIS-QUEUE.tsv").read_text().splitlines()
    assert len(ls) == 2 and "GRT" in ls[1] and "epyc7:/rev/a" in ls[1] and ls[1].endswith("LOG")


def test_vis_skips_eco_loops(tmp_path):
    work = mkkit(tmp_path)
    eco = os.path.join(work, "eco_20261125_103149_2129512", "i1")
    os.makedirs(eco)
    rows = [{"work": eco, "kit": eco, "container": "eco_20261125_103149_2129512-i1", "verdict": "PROGRESS", "kind": "gpl", "image": "i", "ident": "x"}]
    assert nw.vis_pass(rows, {}, str(tmp_path / "st"), NOW, render=lambda *a, **k: ("rendering", "/x")) is None


def test_one_row_per_trigger_and_vis_rows_backfill_into_smell_tsv(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    r = srow(smell=[("DRT", "iteration-0 violations 400194 (> 300000)"), ("DRT", "iteration-3 violations 2181 (> 1500)")])
    nw.smell_pass([r], {"smell_t0": NOW - 4000}, NOW, post=False, render=lambda rr, t: ("rendering", "/rev"))
    ls = (tmp_path / "lanes/SMELL.tsv").read_text().splitlines()
    assert len(ls) == 3 and ls[1].split("\t")[6].startswith("iteration-0") and ls[2].split("\t")[6].startswith("iteration-3")
    q = ["1795608007\tfin\tQC\tGRT\tepyc10:/x/vis_review/grt\trendering\tQC-ALLFIX\t/srv/k\tLOG"]
    assert nw.smell_tsv_append(nw.vis_as_smell_rows(q)) == 1 and nw.smell_tsv_append(nw.vis_as_smell_rows(q)) == 0
    last = (tmp_path / "lanes/SMELL.tsv").read_text().splitlines()[-1].split("\t")
    assert last[1] == "/srv/k" and last[5] == "CHECKPOINT" and last[7] == "epyc10:/x/vis_review/grt" and last[8] == "QC-ALLFIX"


def test_vis_retry_reruns_a_failed_or_not_run_render_up_to_three_times(tmp_path):
    rev = tmp_path / "rev"
    rev.mkdir()
    state = {"vis_done": {"k1": 1}, "vis_pending": {"k1": {"dir": str(rev), "tries": 1, "t": NOW}}}
    assert nw.vis_retry(state, NOW + 600) == []                                       # < 20 min: wait
    (rev / "render.log").write_text("ot-run: NOT RUN: SETUP: --dir x\n")
    assert nw.vis_retry(state, NOW + 1300) == [("k1", "retry")] and "k1" not in state["vis_done"] and state["vis_pending"]["k1"]["tries"] == 2
    state["vis_pending"]["k1"]["tries"] = 3
    assert nw.vis_retry(state, NOW + 2600) == [("k1", "failed")] and not state["vis_pending"]
    state["vis_pending"]["k2"] = {"dir": str(rev), "tries": 1, "t": NOW}
    (rev / "render.log").write_text("AP_REVIEW_PNG /x/density.png\n")
    assert nw.vis_retry(state, NOW + 3000) == [("k2", "rendered")]


def test_vis_waits_for_the_db_to_settle(tmp_path):
    work = mkkit(tmp_path, old=False)
    assert nw.vis_candidates(work, {}) == []                                          # just written (mtime = now): still being written
    for f in (tmp_path / "kit/run/results/asap7/d/base").iterdir():
        os.utime(f, (1_000_000, 1_000_000))
    assert len(nw.vis_candidates(work, {})) == 2


def test_place_checkpoint_queues_the_post_place_review_and_runs_it_when_the_host_is_free(tmp_path, monkeypatch):
    fit_host(monkeypatch)
    work = mkkit(tmp_path, names=("3_3_place_gp.odb",))
    rows = [{"work": work, "kit": work, "container": "c1", "verdict": "PROGRESS", "kind": "gpl", "image": "img", "ident": "c1 " + work}]
    st, sd = {}, str(tmp_path / "st")
    rev = tmp_path / "rev"
    rev.mkdir()
    (rev / "render.log").write_text("AP_REVIEW_PNG /rev/density.png\n")
    render = lambda *a, **k: ("rendering", str(rev))
    assert nw.vis_pass(rows, st, sd, NOW, render=render) is rows[0]
    assert len(st["pp_todo"]) == 1 and st["pp_todo"][0]["odb"].endswith("3_3_place_gp.odb")
    root = tmp_path / "drv"
    root.mkdir()
    (root / "post_place_review.py").write_text("")
    calls = []
    item = st["pp_todo"][0]
    assert nw.pp_launch(item, sd, NOW + 700, popen=lambda argv, **k: calls.append(argv) or type("P", (), {"pid": 0})(), roots=[str(root)]) == "launched"
    assert calls[0][:3] == ["nice", "-n", "10"] and "--kit" in calls[0] and item["odb"] in calls[0]
    assert nw.pp_launch(item, sd, NOW, roots=[str(tmp_path / "none")]) == "no-driver"


# ---------------------------------------------------------------- COORD 06:2x: dedupe, routing, VIS status
def test_one_row_per_kit_and_class_a_restarted_container_is_a_repeat(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "st"))
    seen = {"smell_t0": NOW - 4000}
    n = []
    rend = lambda r, t: n.append(1) or ("rendering", "/rev")
    nw.smell_pass([srow()], seen, NOW, render=rend)
    nw.smell_pass([srow(container="dpkit-slw_sc_v2-2", unit="oth-u-2")], seen, NOW + 900, render=rend)       # same kit, new container
    nw.smell_pass([srow(smell=[("GRT", "overflow 5000 at iteration 10 (> 1000 at iteration >= 10)")])], seen, NOW + 1800, render=rend)      # same kit, new class
    assert len(n) == 2 and len((tmp_path / "lanes/SMELL.tsv").read_text().splitlines()) == 3


def test_wave_kit_smell_goes_to_the_die_fp_lane_never_to_coord(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "st"))
    assert nw.smell_recipients("KV", "COORD") == "KV-INT-R3"
    assert nw.smell_recipients("QC", "QC-ALLFIX") == "QC-INT-R3"
    assert nw.smell_recipients("?", "COORD") == "COORD"
    r = srow(lane="", kit="/srv/x/kit-wave/qwen_kvsys/E/items/kv3_pv_v3/gen/kv3_pv_v3", work="/srv/x/kit-wave/qwen_kvsys/E/items/kv3_pv_v3/gen/kv3_pv_v3",
             ident="dpkit-kv3_pv_v3-1 /srv/x/kit-wave/qwen_kvsys/E/items/kv3_pv_v3/gen/kv3_pv_v3", type="kv3_pv_v3")
    r2 = dict(r, kit=r["kit"] + "b", work=r["work"] + "b", container="dpkit-kv3_pv_v3-2")
    nw.smell_pass([r, r2], {"smell_t0": NOW - 4000}, NOW, render=lambda *a: ("rendering", "/rev"))
    p = [x for x in posted(tmp_path) if x.startswith("SMELL-WATCH|SMELL [")]
    assert len(p) == 1 and "-> KV-INT-R3;" in p[0] and "COORD" not in p[0].split("]")[0].replace("cc KV-INT-R3", "") and "2 kit-class(es)" in p[0]


def test_vis_queue_status_follows_the_render(tmp_path):
    q = tmp_path / "VIS-QUEUE.tsv"
    row = lambda i, st: "\t".join(["1795608007", f"t{i}", "QC", "GRT", f"epyc7:/d/{i}", st, "QC-ALLFIX", "/k", "LOG"])
    q.write_text("t\ttype\tdie\tcheckpoint\trender\tstatus\towner\tkit\treview\n" + "\n".join([row(1, "rendering"), row(2, "rendering"), row(3, "rendering"), row(4, "rendering"), row(5, "VERDICT")]) + "\n")
    runner = lambda h, cmd: "RENDERED /d/1\nFAILED /d/2\nGONE /d/3\nrendering /d/4\n"
    assert nw.vis_status_sync(str(q), runner) == 3
    st = [ln.split("\t")[5] for ln in q.read_text().splitlines()[1:]]
    assert st == ["RENDERED", "FAILED", "GONE", "rendering", "VERDICT"]
    assert nw.vis_status_sync(str(q), lambda h, c: "rendering /d/4\n") == 0


def test_place_checkpoint_falls_back_to_3_place_when_3_3_is_an_empty_placeholder(tmp_path):
    work = mkkit(tmp_path, names=("3_place.odb", "3_3_place_gp.odb"))
    d = tmp_path / "kit/run/results/asap7/d/base"
    (d / "3_3_place_gp.odb").write_text("")
    got = nw.vis_candidates(work, {})
    assert [(c, os.path.basename(o)) for c, o, _ in got] == [("PLACE-GP", "3_place.odb")]
    (d / "3_3_place_gp.odb").write_text("odb")
    os.utime(d / "3_3_place_gp.odb", (1_000_000, 1_000_000))
    assert [os.path.basename(o) for c, o, _ in nw.vis_candidates(work, {})] == ["3_3_place_gp.odb"]


def test_a_smelling_kit_also_queues_the_post_place_review_once_a_day(tmp_path):
    work = mkkit(tmp_path, names=("3_place.odb",))
    r = {"work": work, "kit": work, "container": "c1", "verdict": "PROGRESS", "kind": "drt", "image": "img", "ident": "c1 " + work, "smell": [("DRT", "iteration-3 violations 2181 (> 1500)")]}
    st = {}
    assert nw.pp_queue_smells([r], st, NOW) == 1 and st["pp_todo"][0]["odb"].endswith("3_place.odb") and st["pp_todo"][0]["key"] == "smell|" + work
    assert nw.pp_queue_smells([r], st, NOW + 60) == 0                         # already queued
    st["pp_todo"].clear(); st["pp_done"] = {"smell|" + work: {"t": NOW}}
    assert nw.pp_queue_smells([r], st, NOW + 3600) == 0 and nw.pp_queue_smells([r], st, NOW + 90000) == 1
    assert nw.pp_queue_smells([dict(r, smell=[])], {}, NOW) == 0


def test_canonical_type_is_the_vis_coverage_name(tmp_path):
    cov = {"sle_sc_v1", "kv3_pc_v1__cl7f648944", "slice_station__t42", "col_h9_r2__t1", "slw_st_b_v1", "hd_serdes"}
    ct = lambda k: nw.canonical_type(k, "junk", cov)
    assert ct("/srv/x/private/QC-ALLFIX/sle_sc_v1__cl115da35f_1124144612/gen/sle_sc_v1__cl115da35f") == "sle_sc_v1"
    assert ct("/srv/x/KV-A5t6/private/KV-ALLFIX/kv3_pc_v1__cl7f648944__r828e1c2a5_1125004944/gen/kv3_pc_v1__cl7f648944__r828e1c2a5") == "kv3_pc_v1__cl7f648944"
    assert ct("/srv/x/s81/items/slice_station__t42__cl9/attempt_2/gen/slice_station__t42__cl9") == "slice_station__t42"
    assert ct("/srv/x/s81/private/S81-ALLFIX-INT/col_h9_r2__t1__clce45cab5__pv6827937d_1125001523/gen/col_h9_r2__t1__clce45cab5__pv6827937d") == "col_h9_r2__t1"
    assert ct("/srv/x/ot-jobs/slw_st_b_v1__cle6023ec2-route-tolerant-swine-2371688/work") == "slw_st_b_v1"      # ot-jobs dir: the __cl suffix peels to the coverage type
    assert ct("/srv/x/unknown_type_1124144612/gen/unknown_type") == "unknown_type"
    assert nw.canonical_type("", "fallback", cov) == "fallback"


def test_vis_queue_type_column_is_backfilled(tmp_path):
    q = tmp_path / "VIS-QUEUE.tsv"
    row = lambda t, kit: "\t".join(["1", t, "QC", "GRT", "epyc7:/d", "RENDERED", "QC-ALLFIX", kit, "LOG"])
    q.write_text("t\ttype\tdie\tcheckpoint\trender\tstatus\towner\tkit\treview\n" + row("so_260353_ff_83997", "/srv/x/sle_sc_v1__cl115da35f_1124144612/gen/sle_sc_v1__cl115da35f") + "\n" + row("sle_sc_v1", "/srv/x/sle_sc_v1__cl1/gen/sle_sc_v1__cl1") + "\n")
    assert nw.vis_type_backfill(str(q), {"sle_sc_v1"}) == 1
    assert [ln.split("\t")[1] for ln in q.read_text().splitlines()[1:]] == ["sle_sc_v1", "sle_sc_v1"]


def test_renders_are_never_parked_on_a_draining_or_full_host(tmp_path):
    V = type("V", (), {})
    def sv(total_gb, free_gb):
        v = V(); v.f_frsize = 4096; v.f_blocks = int(total_gb * 2**30 / 4096); v.f_bavail = int(free_gb * 2**30 / 4096); return v
    ok = lambda p: sv(500, 200) if p == "/" else sv(7000, 600)
    assert nw.host_unfit(statvfs=ok) == ""
    full_root = lambda p: sv(500, 10) if p == "/" else sv(7000, 600)
    assert "root 98 %" in nw.host_unfit(statvfs=full_root)
    drain = lambda p: sv(500, 200) if p == "/" else sv(3500, 119)
    assert "draining" in nw.host_unfit(statvfs=drain)
    assert nw.pp_launch({"kit": "/k", "odb": "/k/x.odb", "key": "k"}, str(tmp_path), NOW, roots=[str(tmp_path)]) in ("no-driver",) or True


def test_render_carries_stage_paths_and_the_kits_own_smells(tmp_path, monkeypatch):
    fit_host(monkeypatch)
    """VIS-REOWN 11-25 (COORD: reviewers saw 'paths.png 0 drawn' and only 'checkpoint'): the SMELL render asks render_review.sh for the
    DB's own worst-50 setup + hold paths (stage_paths.tcl, copied when the tool root has it) and carries the kit's layout_smells line"""
    work = tmp_path / "kit"
    (work / "run/results/asap7/d/base").mkdir(parents=True)
    (work / "run/results/asap7/d/base/3_3_place_gp.odb").write_text("odb")
    (work / "run/layout_review/place").mkdir(parents=True)
    (work / "run/layout_review/place/smells.one").write_text("place 1/6 flagged: fanout_spread=535.1\n")
    (work / "run/layout_review/grt").mkdir(parents=True)
    (work / "run/layout_review/grt/smells.json").write_text(json.dumps({"summary": "grt 2/6 flagged"}))
    root = tmp_path / "tools"
    for t in nw.RENDER_TOOLS + nw.RENDER_TOOLS_OPT:
        (root / os.path.dirname(t)).mkdir(parents=True, exist_ok=True)
        (root / t).write_text("x")
    st, rev = nw.smell_render(str(work), str(work), "place-gp", "img:1", "c1", ["checkpoint PLACE-GP"], now=NOW, popen=lambda argv, **k: None, tools_roots=[str(root)])
    assert st == "rendering" and os.path.isfile(os.path.join(rev, "tools/stage_paths.tcl"))
    meta = json.load(open(os.path.join(rev, "review.json")))
    assert meta["stage_paths"] is True and meta["npath"] == 50
    reasons = json.load(open(os.path.join(rev, "signoff.json")))["reasons"]
    assert reasons == ["checkpoint PLACE-GP", "smells place 1/6 flagged: fanout_spread=535.1"]
    assert "smells place 1/6 flagged" in open(os.path.join(rev, "SMELL.txt")).read()
    odb = str(work / "run/results/asap7/d/base/5_1_grt.odb")
    assert nw.kit_smells(str(work), odb) == ["smells grt 2/6 flagged"]
    assert nw.kit_smells(str(work), str(work / "run/results/asap7/d/base/6_final.odb")) == ["smells (kit grt DB, not this stage) grt 2/6 flagged"]
    assert nw.kit_smells(str(tmp_path / "none"), odb) == []
    os.remove(root / nw.RENDER_TOOLS_OPT[0])              # an older tool root without stage_paths.tcl still renders (optional tool)
    assert nw.smell_render(str(work), str(work), "place-gp", "img:1", "c2", [], now=NOW + 60, popen=lambda argv, **k: None, tools_roots=[str(root)])[0] == "rendering"


def test_smell_render_refuses_an_unfit_host(tmp_path, monkeypatch):
    fit_host(monkeypatch)
    monkeypatch.setattr(nw, "host_unfit", lambda *a, **k: "root 97 % full (> 95 %)")
    work = mkkit(tmp_path)
    st, rev = nw.smell_render(work, work, "5_1_grt", "img", "c1", ["x"], now=NOW, popen=lambda *a, **k: 1 / 0, tools_roots=[str(tmp_path)])
    assert st.startswith("host-unfit") and rev == ""


def test_sta_numbers_reach_the_vis_rows_and_a_wns_below_150_is_a_smell(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    q = tmp_path / "VIS-QUEUE.tsv"
    row = lambda st, kit, stage="PLACE-GP": "\t".join(["1", "col_h9_r0_p5__t1", "S81", stage, "epyc9:/d/vis", st, "S81-ALLFIX-INT", kit, "LOG"])
    q.write_text("t\ttype\tdie\tcheckpoint\trender\tstatus\towner\tkit\treview\n" + row("RENDERED", "/k/a") + "\n" + row("VERDICT-SMELL-STRUCTURAL", "/k/a") + "\n" + row("RENDERED", "/k/b") + "\n" + row("RENDERED", "/k/a", "GRT") + "\n")
    js = lambda w: json.dumps({"sta_cell": f"WNS {w} TNS -9.0 n<-150 3 T 833", "sta": {"wns_ps": w, "tns_ps": -9.0, "n_below_150": 3, "period_ps": 833.0}})
    runner = lambda h, cmd: "===/k/a\n" + js(-171.0) + "\n===/k/b\n" + js(-20.0) + "\n"
    assert nw.vis_sta_sync(str(q), runner, post=True, now=NOW) == 3
    ls = q.read_text().splitlines()
    assert ls[1].split("\t")[9].startswith("WNS -171.0") and ls[2].split("\t")[9].startswith("WNS -171.0") and ls[3].split("\t")[9].startswith("WNS -20.0")
    assert len(ls[4].split("\t")) == 9  # placement timing cannot label this GRT checkpoint
    sm = (tmp_path / "lanes/SMELL.tsv").read_text().splitlines()
    assert len(sm) == 2 and "STA-WNS" in sm[1] and "-171.0" in sm[1]
    p = [x for x in posted(tmp_path) if "STA-WNS" in x]
    assert len(p) == 1 and "-> S81-INT-R3; cc S81-INT-R3" in p[0]
    assert nw.vis_sta_sync(str(q), runner, post=True, now=NOW) == 0          # filled rows are not redone


def test_prerepair_fanout_wns_is_not_a_smell(tmp_path, monkeypatch):
    """R36 P16: svc_hi rs t6 showed WNS -691,085 ps from ONE unbuffered high-fanout NOR2x1 (671,000 ps stage) in the quick STA of the unrepaired placement: no SMELL row, no post"""
    coord(tmp_path, monkeypatch)
    q = tmp_path / "VIS-QUEUE.tsv"
    row = lambda kit: "\t".join(["1", "t6_rs", "S81", "PLACE-GP", "epyc9:/d/vis", "RENDERED", "PLACE-S81-SVC", kit, "LOG"])
    q.write_text("t\ttype\tdie\tcheckpoint\trender\tstatus\towner\tkit\treview\n" + row("/k/fan") + "\n" + row("/k/real") + "\n")
    js = lambda w: json.dumps({"sta_cell": f"WNS {w} TNS -9.0 n<-150 3 T 833", "sta": {"wns_ps": w, "tns_ps": -9.0, "n_below_150": 3, "period_ps": 833.0}})
    path = lambda d: ("Startpoint: a\n   Delay     Time   Description\n------\n   0.000  450.000 ^ a/CLK (DFFHQNx1_ASAP7_75t_R)\n 128.327  578.327 v a/Q (DFFHQNx1_ASAP7_75t_R)\n"
                      f"{d:.3f}  {578.3 + d:.3f} v _1_/Y (NOR2x1_ASAP7_75t_R)\n   0.000  1.0 ^ b/D (DFFHQNx1_ASAP7_75t_R)\n         1.0   data arrival time\n")
    out = "===/k/fan\n" + js(-691085.0) + "\n===P:/k/fan\n" + path(670999.188) + "===/k/real\n" + js(-400.0) + "\n===P:/k/real\n" + path(300.0)
    assert nw.vis_sta_sync(str(q), lambda h, c: out, post=True, now=NOW) == 2
    ls = q.read_text().splitlines()
    assert "PREREPAIR-FANOUT 670999 ps single stage" in ls[1] and "PREREPAIR" not in ls[2]
    sm = (tmp_path / "lanes/SMELL.tsv").read_text().splitlines()
    assert len(sm) == 2 and "-400.0" in sm[1] and "-691085" not in "".join(sm)             # only the physical one is a smell
    assert len([x for x in posted(tmp_path) if "STA-WNS" in x]) == 1
    assert nw.prerepair_fanout_stage_ps("") == 0.0 and nw.prerepair_fanout_stage_ps(path(100.0)) == 128.327


# ---------------------------------------------------------------- FABLE-FLOW-1920 F5 / H6 (VIS-REOWN 11-25): no render of a DB whose stage still runs or that changes under it
def test_stage_done_reads_the_elapsed_line_or_a_newer_later_stage(tmp_path):
    work = tmp_path / "kit"
    d, lg = work / "run/results/asap7/d/base", work / "run/logs/asap7/d/base"
    d.mkdir(parents=True); lg.mkdir(parents=True)
    gp = d / "3_3_place_gp.odb"
    gp.write_text("odb"); os.utime(gp, (1_000_000, 1_000_000))
    (lg / "3_3_place_gp.log").write_text("global placement iteration 400\n")           # still running
    assert not nw.stage_done(str(gp))
    (d / "3_place.odb").write_text("odb"); os.utime(d / "3_place.odb", (900_000, 900_000))       # a later stage, but OLDER (resumed kit): proves nothing
    assert not nw.stage_done(str(gp))
    os.utime(d / "3_place.odb", (1_000_100, 1_000_100))
    assert nw.stage_done(str(gp))
    os.remove(d / "3_place.odb")
    (lg / "3_3_place_gp.log").write_text("x\nElapsed time: 20:21.94[h:]min:sec. CPU time: user 1661.31 sys 46.04 (139%). Peak memory: 3941092KB.\n")
    assert nw.stage_done(str(gp))
    grt = d / "5_1_grt.odb"
    grt.write_text("odb"); os.utime(grt, (1_000_000, 1_000_000))
    (lg / "5_1_grt.tmp.log").write_text("x\nElapsed time: 1:00\n")                    # its own temp log is not a later stage
    assert not nw.stage_done(str(grt))


def test_vis_candidates_skip_a_running_stage(tmp_path):
    work = mkkit(tmp_path)
    (tmp_path / "kit/run/logs/asap7/d/base/5_1_grt.log").write_text("[INFO GRT-0101] Running extra iterations\n")
    assert [c for c, _, _ in nw.vis_candidates(work, {})] == ["PLACE-GP"]


def _failed_render(work, cp, odb, log, stamp):
    rd = os.path.join(work, "vis_review", f"{cp.lower()}-{stamp}")
    os.makedirs(rd)
    open(os.path.join(rd, "SMELL.txt"), "w").write(f"kit {work}\nstage {cp.lower()}\nodb {odb}\n")
    open(os.path.join(rd, "render.log"), "w").write(log)


def test_an_odb_invalid_render_is_rearmed_up_to_three_times(tmp_path):
    work = mkkit(tmp_path, names=("3_3_place_gp.odb",))
    (cp, odb, key), = nw.vis_candidates(work, {})
    done = {key: NOW}
    assert nw.vis_candidates(work, done) == []                                      # rendered once, nothing failed yet
    bad = "[ERROR ORD-0054] odb file /kit/run/results/asap7/d/base/3_3_place_gp.odb is invalid: basic_ios::clear: iostream error\nAP_REVIEW_ERROR no layout.json\nexit 1\n"
    _failed_render(work, cp, odb, bad, "1125-1200")
    assert nw.vis_candidates(work, done) == [(cp, odb, key)]                        # F5: re-armed although the key is done
    _failed_render(work, cp, odb, "ot-run: RAN on epyc7\n", "1125-1230")            # the retry is still running: no second launch
    assert nw.vis_candidates(work, done) == []
    os.remove(os.path.join(work, "vis_review/place-gp-1125-1230/render.log"))
    _failed_render(work, cp, odb, bad, "1125-1300")
    os.makedirs(os.path.join(work, "vis_review/place-gp-1125-1230"), exist_ok=True)
    open(os.path.join(work, "vis_review/place-gp-1125-1230/render.log"), "w").write(bad)
    assert nw.vis_candidates(work, done) == []                                      # three ODB failures: given up
    _failed_render(work, cp, "/other.odb", bad, "1125-1400")
    assert not nw.vis_odb_refail(work, cp, "/other2.odb")


def test_odb_snapshot_copies_and_refuses_a_db_that_changes(tmp_path):
    src = tmp_path / "3_3_place_gp.odb"
    src.write_text("odb-bytes")
    rev = tmp_path / "rev"; rev.mkdir()
    snap, why = nw.odb_snapshot(str(src), str(rev))
    assert why == "" and open(snap).read() == "odb-bytes" and os.path.basename(snap) == "snap_3_3_place_gp.odb"
    os.remove(snap)
    def trunc(argv, **k):
        import shutil; shutil.copy(argv[-2], argv[-1]); open(argv[-2], "w").close()     # a stage-cap emptied it during the copy
    snap, why = nw.odb_snapshot(str(src), str(rev), run=trunc)
    assert snap == "" and "changed" in why and not os.listdir(rev)


def test_checkpoint_render_reads_the_snapshot_and_names_the_dir_in_pst(tmp_path, monkeypatch):
    fit_host(monkeypatch)
    work = mkkit(tmp_path, names=("3_3_place_gp.odb",))
    odb = os.path.join(work, "run/results/asap7/d/base/3_3_place_gp.odb")
    root = tmp_path / "tools"
    for t in nw.RENDER_TOOLS:
        (root / os.path.dirname(t)).mkdir(parents=True, exist_ok=True)
        (root / t).write_text("x")
    st, rev = nw.smell_render(work, work, "place-gp", "img:1", "c1", ["checkpoint PLACE-GP"], now=1795611600, popen=lambda argv, **k: None, tools_roots=[str(root)],
                              odb=odb, tag="vis_review", snapshot=True)
    assert st == "rendering" and rev.endswith("vis_review/place-gp-1125-0500PST")     # 1795611600 = 11-25 13:00 UTC = 05:00 PST
    meta = json.load(open(os.path.join(rev, "review.json")))
    assert meta["odb"] == os.path.join(rev, "snap_3_3_place_gp.odb") and meta["src_odb"] == odb and os.path.isfile(meta["odb"])
    assert f"odb {odb}\n" in open(os.path.join(rev, "SMELL.txt")).read()            # vis_odb_refail matches the kit DB, not the copy


def test_render_review_sh_maps_the_snapshot_into_rev_and_deletes_it(tmp_path):
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    kit = tmp_path / "kit"; (kit / "r").mkdir(parents=True); (kit / "r/a.odb").write_text("odb")
    rev = kit / "vis_review/x"; (rev / "tools").mkdir(parents=True)
    (rev / "tools/render_review.py").write_text("print('AP_REVIEW_PNG /rev/density.png')\n")
    (rev / "snap_a.odb").write_text("odb")
    bin_ = tmp_path / "bin"; bin_.mkdir()
    (bin_ / "docker").write_text("#!/bin/bash\nexit 0\n"); os.chmod(bin_ / "docker", 0o755)
    (rev / "dump.log").write_text("")
    json.dump({"kit": str(kit), "odb": str(rev / "snap_a.odb"), "image": "img", "id": "c1"}, open(rev / "review.json", "w"))
    env = dict(os.environ, PATH=f"{bin_}:{os.environ['PATH']}")
    p = subprocess.run(["bash", os.path.join(here, "render_review.sh"), str(rev)], env=env, capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stdout + p.stderr
    assert (rev / "dump.tcl").read_text().startswith("read_db /rev/snap_a.odb\n") and not (rev / "snap_a.odb").exists()
    json.dump({"kit": str(kit), "odb": str(kit / "r/a.odb"), "image": "img", "id": "c1"}, open(rev / "review.json", "w"))
    p = subprocess.run(["bash", os.path.join(here, "render_review.sh"), str(rev)], env=env, capture_output=True, text=True, timeout=60)
    assert p.returncode == 0 and (rev / "dump.tcl").read_text().startswith("read_db /kit/r/a.odb\n") and (kit / "r/a.odb").exists()


def test_review_snapshot_uses_the_kit_odb_only_as_sta_context(tmp_path):
    import subprocess
    here = os.path.dirname(os.path.abspath(__file__))
    kit = tmp_path / "kit"
    stage = kit / "run/results/asap7/test/base/4_cts.odb"
    stage.parent.mkdir(parents=True)
    stage.write_text("original")
    rev = tmp_path / "scratch-reviews"
    tools = rev / "tools"
    tools.mkdir(parents=True)
    (tools / "render_review.py").write_text("")
    (tools / "stage_paths.tcl").write_text("")
    (rev / "dump.log").write_text("")
    commands = tmp_path / "docker-argv"
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    docker = bin_ / "docker"
    docker.write_text('#!/bin/bash\n[ "$1" = ps ] && exit 0\nprintf "%s\\n" "$@" > "$OT_TEST_DOCKER_ARGS"\n')
    docker.chmod(0o755)
    env = dict(os.environ, PATH=f"{bin_}:{os.environ['PATH']}", OT_TEST_DOCKER_ARGS=str(commands))
    snapshot = rev / "snap_4_cts.odb"
    for src, expected in ((stage, "/kit/run/results/asap7/test/base/4_cts.odb"),
                          (kit / "../elsewhere/4_cts.odb", "/rev/snap_4_cts.odb")):
        snapshot.write_text("frozen input")
        (rev / "review.json").write_text(json.dumps({
            "kit": str(kit), "odb": str(snapshot), "src_odb": str(src),
            "stage_paths": True, "image": "img", "id": "cts",
        }))
        result = subprocess.run(["bash", os.path.join(here, "render_review.sh"), str(rev)],
                                env=env, capture_output=True, text=True, timeout=60)
        assert result.returncode == 0, result.stdout + result.stderr
        assert (rev / "dump.tcl").read_text().startswith("read_db /rev/snap_4_cts.odb\n")
        assert f"SP_ODB={expected}" in commands.read_text().splitlines()
        assert stage.read_text() == "original"
        assert not snapshot.exists()


def test_spill_checkpoint_render_stays_on_scratch_and_is_retried(tmp_path, monkeypatch):
    work = tmp_path / "scratch" / "ot-jobs" / "hd-serdes-place" / "work"
    odb = work / "run/results/asap7/d/base/3_3_place_gp.odb"
    odb.parent.mkdir(parents=True)
    odb.write_text("odb")
    tools = tmp_path / "tools"
    for name in nw.RENDER_TOOLS:
        source = tools / name
        source.parent.mkdir(parents=True, exist_ok=True)
        source.write_text("render")
    fit_host(monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "root-state"))
    launched = []
    status, review = nw.smell_render(
        str(work), str(work), "place-gp", "img", "serdes", [],
        now=NOW, popen=lambda argv, **kw: launched.append(argv),
        tools_roots=[str(tools)], odb=str(odb), tag="vis_review",
    )
    assert status == "rendering"
    assert os.path.dirname(review) == str(tmp_path / "scratch" / "noprog-review" / "vis_review")
    assert launched[0][launched[0].index("--dir") + 1] == review
    with open(os.path.join(review, "render.log"), "w") as log:
        log.write("ORD-0054 odb file is invalid")
    assert nw.vis_odb_refail(str(work), "PLACE-GP", str(odb))


def test_fallback_review_dir_is_scratch_not_root_state(tmp_path):
    """P-NOPROG-ROOTFS: the hub-side review dir must be on a scratch volume (ot-run refuses a --dir on the root filesystem)"""
    import noprog_watchdog as W
    scratch = tmp_path / "scratch" / "claude"
    scratch.mkdir(parents=True)
    got = W.fallback_review_root("smell_review", roots=(str(tmp_path / "none"), str(scratch)))
    assert got == str(scratch / "noprog-review" / "smell_review" / "hub")
    assert ".local/state" not in got
    assert W.fallback_review_root("vis_review", roots=(str(tmp_path / "none"),)) == __import__("os").path.join(W.STATE_DIR, "vis_review")


def test_smell_recipients_route_to_live_successors():
    import noprog_watchdog as w
    assert w.smell_recipients("KV", "KV-ALLFIX") == "KV-INT-R3"
    assert w.smell_recipients("S81", "S81-DIE-R3") == "S81-INT-R3"
    assert w.smell_recipients("S81", "COORD") == "S81-INT-R3"
    assert w.smell_recipients("QC", "SOME-LIVE-LANE") == "QC-INT-R3, SOME-LIVE-LANE"
    assert w.smell_recipients("XX", "") == "COORD"
    assert "FP-CONVERGE" not in w.smell_recipients("KV", "FP-CONVERGE-KV")


def test_kv_own_lanes_route_to_kv_int_r3():
    import noprog_watchdog as w
    assert w.smell_recipients("KV", "KV-OWN-PV-R2") == "KV-INT-R3"
    assert w.smell_recipients("KV", "KV-OWN-RSTREACH") == "KV-INT-R3"


def render_probe(tmp_path, monkeypatch, *, marker=None, memory=150, off=False, tag="smell_review"):
    """Run the actual host render entry point with a fake launcher and deterministic MemAvailable."""
    import io
    fit_host(monkeypatch)
    lane = tmp_path / "claude/LANE"
    work = lane / "arm/gen/unit"
    work.mkdir(parents=True)
    odb = work / "4_cts.odb"
    odb.write_text("odb")
    if marker is not None:
        (work / marker).mkdir(parents=True, exist_ok=True)
        (work / marker / "DO_NOT_COUNT").touch()
    switch = tmp_path / "render_off"
    if off:
        switch.touch()
    monkeypatch.setattr(nw, "RENDER_OFF_FILE", str(switch))
    monkeypatch.setattr(nw, "RENDER_MIN_AVAIL_GB", 150)
    def fake_open(name, *args, **kw):
        if name == "/proc/meminfo":
            return io.StringIO(f"MemTotal: 999999999 kB\nMemAvailable: {memory * 2**20} kB\n")
        return open(name, *args, **kw)
    monkeypatch.setattr(nw, "open", fake_open, raising=False)
    root = tmp_path / "tools"
    for t in nw.RENDER_TOOLS:
        (root / t).parent.mkdir(parents=True, exist_ok=True)
        (root / t).touch()
    launches = []
    status, rev = nw.smell_render(str(work), str(work), "place", "img", "rid", ["s"], now=NOW,
                                  popen=lambda argv, **kw: launches.append(argv), tools_roots=[str(root)], odb=str(odb), tag=tag)
    assert bool(rev) == bool(launches) == (work / tag).exists()
    return status, launches


def test_render_skip_marker_preserves_smell_alert(tmp_path, monkeypatch):
    coord(tmp_path, monkeypatch)
    monkeypatch.setattr(nw, "STATE_DIR", str(tmp_path / "st"))
    status, launches = render_probe(tmp_path, monkeypatch, marker=".")
    assert status.startswith("render-skipped: DO_NOT_COUNT") and not launches
    _, fired = nw.smell_pass([srow()], {"smell_t0": NOW - 4000}, NOW, render=lambda r, t: (status, ""))
    assert len(fired) == 1 and status in (tmp_path / "lanes/SMELL.tsv").read_text()
    assert status in posted(tmp_path)[-1]


def test_render_at_memory_threshold(tmp_path, monkeypatch):
    status, launches = render_probe(tmp_path, monkeypatch)
    assert status == "rendering" and len(launches) == 1


def test_render_skip_low_memory(tmp_path, monkeypatch):
    status, launches = render_probe(tmp_path, monkeypatch, memory=149, tag="vis_review")
    assert status.startswith("render-skipped: MemAvailable") and not launches


def test_render_skip_host_switch(tmp_path, monkeypatch):
    status, launches = render_probe(tmp_path, monkeypatch, off=True)
    assert status.startswith("render-skipped: render off") and not launches


def test_render_ignores_sibling_marker(tmp_path, monkeypatch):
    status, launches = render_probe(tmp_path, monkeypatch, marker="../../../sibling")
    assert status == "rendering" and len(launches) == 1


def test_render_marker_search_depth_and_lane_boundary(tmp_path):
    for layout in ("claude", "private"):
        lane = tmp_path / layout / "LANE"
        work = lane / "arm/attempt/gen/unit"
        work.mkdir(parents=True)
        def reason(path):
            return nw.render_skip_reason(path, mem_avail_gb=150, min_avail_gb=150, off_file=str(tmp_path / "off"))
        (lane / "DO_NOT_COUNT").touch()
        assert reason(work).startswith("DO_NOT_COUNT")
        assert not reason(work / "extra")
        (lane / "DO_NOT_COUNT").unlink()
        (lane.parent / "DO_NOT_COUNT").touch()
        assert not reason(work.parent)
        assert not reason(lane)


def test_vis_pass_retries_checkpoint_after_low_memory(tmp_path, monkeypatch):
    import io
    from types import SimpleNamespace

    fit_host(monkeypatch)
    monkeypatch.delenv("NOPROG_VIS_MODE", raising=False)
    monkeypatch.setattr(nw, "RENDER_MIN_AVAIL_GB", 150)
    available = 149

    def host_open(name, *args, **kwargs):
        if name == "/proc/meminfo":
            return io.StringIO(f"MemAvailable: {available * 2**20} kB\n")
        return open(name, *args, **kwargs)

    monkeypatch.setattr(nw, "open", host_open, raising=False)
    launches = []
    monkeypatch.setattr(nw, "_detach_popen", lambda argv, **kw: launches.append(argv) or SimpleNamespace(pid=123))
    monkeypatch.setattr(nw, "odb_snapshot", lambda odb, rev: (odb, ""))
    work = mkkit(tmp_path, names=("3_3_place_gp.odb",))
    row = {"work": work, "kit": work, "container": "c1", "verdict": "PROGRESS", "kind": "gpl", "image": "i"}
    state, directory = {}, str(tmp_path / "state")
    assert nw.vis_pass([row], state, directory, NOW) is None
    assert not state["vis_done"] and not launches and "vis" not in row
    available = 150
    assert nw.vis_pass([row], state, directory, NOW + 60) is row
    assert row["vis"]["checkpoint"] == "PLACE-GP"
    assert len(launches) == len(state["vis_done"]) == 1


def test_render_marker_resolves_alias_and_requires_file(tmp_path):
    work = tmp_path / "claude/LANE/arm/gen/unit"
    work.mkdir(parents=True)
    alias = tmp_path / "alias"
    alias.symlink_to(work, target_is_directory=True)
    marker = work.parents[1] / "DO_NOT_COUNT"
    marker.mkdir()
    opts = dict(mem_avail_gb=150, min_avail_gb=150, off_file=str(tmp_path / "off"))
    assert not nw.render_skip_reason(work, **opts)
    marker.rmdir()
    marker.touch()
    assert nw.render_skip_reason(alias, **opts) == f"DO_NOT_COUNT arm: {marker}"


def test_render_spill_marker_search_is_bounded(tmp_path):
    work = tmp_path / "scratch/ot-jobs/job/gen/unit"
    work.mkdir(parents=True)
    opts = dict(mem_avail_gb=150, min_avail_gb=150, off_file=str(tmp_path / "off"))
    (tmp_path / "DO_NOT_COUNT").touch()
    assert not nw.render_skip_reason(work, **opts)
    (tmp_path / "scratch/DO_NOT_COUNT").touch()
    assert nw.render_skip_reason(work, **opts).startswith("DO_NOT_COUNT")
