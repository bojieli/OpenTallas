"""AUTOLOOP/WIRE: enqueue selection, dedupe, launch, reconcile, ledger ownership, adoption bundle + row script."""
import hashlib
import json
import os
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import adopt as A  # noqa: E402
import autoloop_enqueue as E  # noqa: E402
import cutreq  # noqa: E402
import ledger as L  # noqa: E402
import row_autoloop as RA  # noqa: E402

COLS = ["die", "type", "kind", "stage", "blocker_stage", "cause_class", "cause", "host", "kit_dir", "fix_in_flight", "owner_lane"]
W = "/srv/opentallas-scratch2/claude/kw/runs/s81/kit-wave/s81/ev1/items"


def row(die="S81", type="col_a__t1", cause="TT setup -91.4 ps (limit -42)", cls="SETUP", stage="signoff", host="epyc8", fix="none seen", kit=None):
    return dict(die=die, type=type, kind="type", stage=stage, blocker_stage=stage, cause_class=cls, cause=cause, host=host,
                kit_dir=kit if kit is not None else "%s/%s/attempt_1/gen/%s" % (W, type, type), fix_in_flight=fix, owner_lane="x")


def families(tmp_path, entries):
    p = tmp_path / "families.json"
    p.write_text(json.dumps({"schema": "autoloop.families.v1", "families": entries}))
    return str(p)


def ctx(tmp_path, **kw):
    fam = kw.pop("fam", [{"type": "col_.*", "die": "S81", "family": "s81col", "adapter": ["x"]}])
    c = dict(redesign=[], noprog=[], wave=[], clients=[], watch=[], post_age_h=lambda lane: None, families=families(tmp_path, fam), fp="f1")
    c.update(kw)
    return c


CFG = dict(E.DEFAULTS, auto=["s81col"])


def test_setup_wns_forms():
    assert E.setup_wns("TT setup -91.4 ps (limit -42)") == -91.4
    assert E.setup_wns("TT setup -1456 ps at place (not routed)") == -1456
    assert E.setup_wns("TT setup estimate -210 ps after GRT: stopped by the pre-route triage (limit -150), not routed") == -210
    assert E.setup_wns("finish-stage TT setup -60 ps, no sign-off record") == -60
    assert E.setup_wns("TT setup not measured; also FF hold -3 ps") is None


def test_candidates_filter():
    rows = [row(), row(die="HBM"), row(type="b", cause="TT setup not measured"), row(type="c", cls="DRC"), row(type="d", kit="")]
    got, left = E.candidates(rows)
    assert [r["type"] for r in got] == ["col_a__t1"]
    assert sorted(w for _, w in left) == ["HBM parked", "no kit dir", "setup not measured"]


def one(tmp_path, r=None, ledger=None, **kw):
    return E.decide([r or row()], ctx(tmp_path, **kw), ledger or {}, CFG)[0]


def test_launch_and_noadapter(tmp_path):
    assert one(tmp_path)["action"] == "LAUNCH"
    assert one(tmp_path, row(die="KV", type="kv3_pv"))["action"] == "NOADAPTER"
    assert one(tmp_path, fam=[])["action"] == "NOADAPTER"


def test_watch_sources(tmp_path):
    assert one(tmp_path, row(fix="live: epyc9 5_1_grt (KIT-WAVE)"))["action"] == "WATCH"
    assert one(tmp_path, noprog=[{"host": "epyc9", "stage": "4_1_cts", "kit": W + "/col_a__t1/attempt_2/gen/col_a__t1"}])["action"] == "WATCH"
    assert one(tmp_path, wave=[{"die": "s81", "item": "col_a__t1", "status": "ENQUEUED", "q_status": "QUEUED"}])["action"] == "WATCH"
    assert one(tmp_path, wave=[{"die": "s81", "item": "col_a__t1", "status": "ENQUEUED", "q_status": "FAIL"}])["action"] == "LAUNCH"
    assert one(tmp_path, wave=[{"die": "qwen_compute", "item": "col_a__t1", "status": "RUNNING"}])["action"] == "LAUNCH"
    q = "python3 /x/ot-run --mem 48 --dir %s/col_a__t1/attempt_3/gen/col_a__t1 -- x" % W
    assert one(tmp_path, clients=[q])["action"] == "WATCH"
    assert one(tmp_path, clients=["ot-run --dir /srv/c/private/L/col_a__t1_1201120804/gen -- x"])["action"] == "WATCH"
    # a longer sibling name and the loop's own client are not a hit
    assert one(tmp_path, clients=["ot-run --dir %s/col_a__t1__cl1/attempt_1 -- x" % W])["action"] == "LAUNCH"
    assert one(tmp_path, clients=["ot-run --dir /srv/c/private/AUTOLOOP/col_a__t1_1201120804 -- x"])["action"] == "LAUNCH"
    watch = E.watch_rows(["S81\tcol_a.*\tTF\t12\tproof\n"])
    assert one(tmp_path, watch=watch, post_age_h=lambda lane: 1.0)["action"] == "WATCH"
    assert one(tmp_path, watch=watch, post_age_h=lambda lane: 13.0)["action"] == "LAUNCH"
    assert one(tmp_path, row(host="epyc4"))["action"] == "WATCH"


def test_seed_watch_list_parses():
    w = E.watch_rows([open(os.path.join(HERE, "watch_seed.tsv")).read()])
    assert E.watch_hit("S81", "col_h9_r0_p1__t1", w, lambda lane: 0.5).startswith("TIMING-FUNDAMENTAL")
    assert E.watch_hit("S81", "svc_lo_dsdv_svc_rs__t5", w, lambda lane: 0.5).startswith("SVC-SCHED")
    assert E.watch_hit("S81", "col_h10_r1__t1", w, lambda lane: 0.5) == ""


def test_previous_verdicts(tmp_path):
    k = ("S81", "col_a__t1")
    kit = row()["kit_dir"]
    assert one(tmp_path, ledger={k: {"verdict": "RUNNING"}})["action"] == "ACTIVE"
    assert one(tmp_path, ledger={k: {"verdict": "ADOPTED"}})["action"] == "DONE"
    assert one(tmp_path, ledger={k: {"verdict": "STUCK", "fp": "f1", "kit": kit}})["action"] == "STUCK"
    assert one(tmp_path, ledger={k: {"verdict": "STUCK", "fp": "f0", "kit": kit}})["action"] == "LAUNCH"
    assert one(tmp_path, ledger={k: {"verdict": "STUCK", "fp": "f1", "kit": "/other"}})["action"] == "LAUNCH"
    own = row(kit="/srv/x/kit-wave/s81/e/private/AUTOLOOP/col_a__t1_1/gen/col_a__t1")
    assert one(tmp_path, own, ledger={k: {"verdict": "STUCK", "fp": "f1", "kit": kit}})["action"] == "STUCK"
    assert one(tmp_path, ledger={k: {"verdict": "ERROR", "fp": "f1", "kit": kit, "attempts": "1"}})["action"] == "LAUNCH"
    assert one(tmp_path, ledger={k: {"verdict": "ERROR", "fp": "f1", "kit": kit, "attempts": "3"}})["action"] == "ERROR-OUT"


def test_order_and_caps(tmp_path):
    rows = [row(type="col_far", cause="TT setup -900 ps at place", stage="place"), row(type="col_near", cause="TT setup -50 ps"),
            row(type="col_mid", cause="TT setup -300 ps")]
    d = E.decide(rows, ctx(tmp_path), {}, CFG)
    assert [x["type"] for x in d] == ["col_near", "col_mid", "col_far"]
    assert len(E.pick(d, dict(CFG, max_per_tick=2), 0)) == 2
    assert len(E.pick(d, dict(CFG, max_per_tick=5, max_live=4), 3)) == 1


def test_launch_lease_and_argv(tmp_path):
    coord = str(tmp_path / "coord")
    os.environ["HOME"] = str(tmp_path)
    d = one(tmp_path)
    calls = []

    def run(argv, **kw):
        calls.append(argv)
        return subprocess.CompletedProcess(argv, 0, "", "")

    rows = {}
    assert E.launch(coord, CFG, d, rows, "f1", 1000, run=run, active=lambda u: True).startswith("LAUNCHED")
    sh = calls[0][-1]
    for want in ("OT_LANE=AUTOLOOP", "tools/autoloop/autoloop.py run --die S81 --type col_a__t1 --kit %s --host epyc8" % d["kit"]):
        assert want in sh
    assert L.owned(coord)[("S81", "col_a__t1")]["verdict"] == "LAUNCHING"
    # a live lease blocks a second launch; a dead one is replaced
    assert E.launch(coord, CFG, d, rows, "f1", 1001, run=run, active=lambda u: True) == ""
    assert E.launch(coord, CFG, d, rows, "f1", 1002, run=run, active=lambda u: False).startswith("LAUNCHED")
    assert len(calls) == 2


def test_judge():
    assert E.judge(True, "")[0] == "RUNNING"
    for rc, v in (("0", "PASS"), ("10", "WAIT"), ("20", "STUCK"), ("1", "ERROR")):
        assert E.judge(False, "x\nAL_RC=" + rc)[0] == v
    assert E.judge(False, "")[0] == "ERROR"


def put_log(unit, rc):
    os.makedirs(os.path.dirname(E.log_path(unit)), exist_ok=True)
    open(E.log_path(unit), "w").write("AL_RC=%s\n" % rc)


def running(**kw):
    return dict({c: "" for c in L.COLS}, die="S81", type="t", verdict="RUNNING", unit="al-x", host="epyc8", kit="/k", **kw)


def test_reconcile_pass_and_adopt(tmp_path):
    os.environ["HOME"] = str(tmp_path)
    rows = {("S81", "t"): running()}
    put_log("al-x", 0)
    st = {"iter": 2, "step": "REBUILD", "summary": {"wns_ps": -50, "by_family": {"FF": 3, "PORT": 0}}}
    ev, again = E.reconcile(str(tmp_path / "c"), dict(CFG), rows, 1000, active=lambda u: False, state=lambda *a: (st, "s"),
                            adopt=lambda *a: (True, "ROW-READY x"))
    r = rows[("S81", "t")]
    assert r["verdict"] == "ADOPTED" and r["families"] == "FF=3" and r["iter"] == 2 and len(ev) == 2 and again == []


def test_in_progress_is_called_again(tmp_path):
    os.environ["HOME"] = str(tmp_path)
    coord, rows = str(tmp_path / "c"), {("S81", "t"): running(attempts="1")}
    put_log("al-x", 10)
    ev, again = E.reconcile(coord, CFG, rows, 1000, active=lambda u: False, state=lambda *a: (None, ""))
    assert again == [("S81", "t")] and rows[("S81", "t")]["verdict"] == "RUNNING" and ev == []
    calls = []
    ok = lambda argv, **kw: calls.append(argv) or subprocess.CompletedProcess(argv, 0, "", "")
    reg = families(tmp_path, [{"type": "t", "die": "S81", "family": "s81col", "adapter": ["x"]}])
    base = dict(CFG, families_path=reg)
    assert E.call_again(coord, dict(base, auto=[]), rows, ("S81", "t"), 1500, run=ok, active=lambda u: False) == "" and not calls
    assert E.call_again(coord, base, rows, ("S81", "t"), 2000, run=ok, active=lambda u: False) == ""
    assert "--type t --kit /k --host epyc8" in calls[0][-1] and rows[("S81", "t")]["unit"] != "al-x" and rows[("S81", "t")]["attempts"] == "1"
    # a type that came under the redesign hold in the meantime is not continued
    cfg = dict(base, redesign_rows=[{"die": "S81", "rx": "t", "family": "f"}])
    assert E.call_again(coord, cfg, rows, ("S81", "t"), 3000, run=ok, active=lambda u: False).startswith("HELD-REDESIGN")
    assert len(calls) == 1 and L.OWNED.count(rows[("S81", "t")]["verdict"]) == 0


def test_ledger_ownership(tmp_path):
    coord = str(tmp_path)
    L.update("qwen_kvsys", "kv3_pv", coord, verdict="RUNNING", unit="al-1", host="epyc9")
    L.update("S81", "w", coord, verdict="WATCH")
    assert set(L.owned(coord)) == {("KV", "kv3_pv")}
    o = [dict(die="qwen_kvsys", item="kv3_pv_rep", members="kv3_pv,other", state="NEEDS-KIT", owner="a", live_job="none", next_step=""),
         dict(die="s81", item="w", members="", state="NEEDS-KIT", owner="b", live_job="none", next_step="")]
    assert L.overlay_owners(o, coord) == 1
    assert o[0]["owner"] == "AUTOLOOP" and "al-1" in o[0]["live_job"] and o[1]["owner"] == "b"
    with pytest.raises(ValueError):
        L.update("S81", "w", coord, verdict="nonsense")
    assert L.is_autoloop_kit("/a/kit-wave/s81/e/private/AUTOLOOP/t_1") and not L.is_autoloop_kit("/a/private/OTHER/t")


def sha(b):
    return hashlib.sha256(b).hexdigest()


def response(files, it=0, die="S81", t="col_a__t1"):
    return {"schema": cutreq.RESPONSE_SCHEMA, "die": die, "type": t, "iter": it, "request_sha": "ab", "new_plan": "p",
            "results": [{"id": "r001", "status": "APPLIED", "reason": "", "generator": {"tool": "g.py", "args": ["--x"]},
                         "cut": {"bundles": [{"name": "b", "bits": 1}], "instances": "all"},
                         "lag": [{"scope": "s", "delta_cycles": 1, "rate": 1, "access_cycles": 1}], "price": {"tok_s_pct": -0.1, "basis": "DERIVED"}}],
            "outputs": [{"path": p, "sha_before": sha(a) if a else "", "sha_after": sha(b)} for p, a, b in files],
            "exact": {"bench_off": ["a"], "bench_on": ["b"], "mutations": [{"name": "m", "argv": ["c"], "expect": "FAIL"}], "lag_table": "t"},
            "rebuild": {"types": [t], "spec": "s"}}


def test_bundle_and_row_script(tmp_path):
    tree = tmp_path / "priv"
    (tree / "rtl").mkdir(parents=True)
    (tree / "rtl/a.sv").write_bytes(b"v2")
    (tmp_path / "base.json").write_text("{}")
    (tmp_path / "new.json").write_text('{"a":1}')
    spec = {"src": str(tree), "plan": str(tmp_path / "new.json"), "private": {"wave_plan": str(tmp_path / "base.json")}}
    r0 = response([("rtl/a.sv", b"v0", b"v1")], 0)
    r1 = response([(str(tree / "rtl/a.sv"), b"v1", b"v2")], 1)
    r1["outputs"][0]["path"] = "rtl/a.sv"
    out = str(tmp_path / "bundle")
    man = A.build_bundle(spec, [r0, r1], out, A.fetcher(""))
    assert man["plan_delta"] and man["files"] == [{"path": "rtl/a.sv", "sha_before": sha(b"v0"), "sha_after": sha(b"v2")}]
    assert len(man["lag_entries"]) == 2
    die_tree = tmp_path / "die"
    pdir = die_tree / "physical/die_plan/s81"
    pdir.mkdir(parents=True)
    (pdir / "plan.json").write_text('{"p":0}')
    (die_tree / "rtl").mkdir()
    (die_tree / "rtl/a.sv").write_bytes(b"other")
    argv = [str(pdir / "plan.json"), str(tmp_path / "out.json"), str(tmp_path / "rep.json"), out]
    assert RA.main(argv) == 1 and (die_tree / "rtl/a.sv").read_bytes() == b"other" and not (pdir / "autoloop_lag.json").exists()
    (die_tree / "rtl/a.sv").write_bytes(b"v0")
    os.link(die_tree / "rtl/a.sv", tmp_path / "hardlink")
    os.chmod(die_tree / "rtl/a.sv", 0o444)
    assert RA.main(argv) == 0
    assert (die_tree / "rtl/a.sv").read_bytes() == b"v2" and (tmp_path / "hardlink").read_bytes() == b"v0"
    assert len(cutreq.load_lag(str(pdir / "autoloop_lag.json"))["entries"]) == 2
    assert (tmp_path / "out.json").read_text() == '{"p":0}'
    assert RA.main(argv) == 0                                # idempotent
    gate = A.gate_argv("/rt", "s81", ("/src", "physical/p.json", "physical/ab.json"), man, out, "/led")
    assert gate.index("--row") < gate.index("merge:%s/rowbase.json:%s/rowplan.json" % (out, out))
    assert "--ledger" in gate and "col_a__t1" in gate


def test_count_requirements():
    good = {"goal": "route", "src": "/p", "src_manifest": "seal", "private": {"lane": "AUTOLOOP", "wave_env": {"A": "1"}, "wave_src": "/w"}}
    assert A.check_kit(good) == []
    assert len(A.check_kit(dict(good, goal="place", src_manifest="off", private={"lane": "X", "wave_src": "/w"}))) == 4
    cmd = A.rebuild_argv("/rt", "KV", "kv3_pv", "/t", "/p.json", "/o")
    assert cmd[0][2:5] == ["private-spec", "qwen_kvsys", "kv3_pv"] and "route" in cmd[0] and cmd[1][-1] == "/o/spec.json"


def test_publisher(tmp_path):
    (tmp_path / "lanes").mkdir()
    (tmp_path / "lanes/LIVE-LANES.tsv").write_text("lane\tdie\tc\ta\tlast\tstatus\nS81-INT-R3\tS81\t-\t-\t2026-12-01\tlive\n"
                                                    "S81-PUB-R5\tS81\t-\t-\t2026-12-03\tlive\n")
    assert A.publisher(str(tmp_path), "S81") == "S81-PUB-R5"
    assert A.publisher(str(tmp_path), "QC") == "COORD"


def hub(tmp_path, monkeypatch, auto):
    coord = tmp_path / "coord"
    (coord / "lanes/posts").mkdir(parents=True)
    (coord / "autopilot").mkdir()
    (coord / "autopilot/kit_wave_state.json").write_text('{"items":{}}')
    rows = [row(die="QC", type="cbn_q", host="epyc8", kit="/q/kit-wave/qwen_compute/e/items/cbn_q/attempt_1/gen/cbn_q"),
            row(die="HEAD", type="hd_x", kit="/h/kit-wave/s81_head/e/items/hd_x/attempt_1/gen/hd_x")]
    (coord / "lanes/TYPE-STATUS.tsv").write_text("# h\n" + "\t".join(COLS) + "\n" + "".join("\t".join(r[c] for c in COLS) + "\n" for r in rows))
    rt = tmp_path / "rt/tools/autoloop"
    rt.mkdir(parents=True)
    (rt / "families.json").write_text(json.dumps({"schema": "autoloop.families.v1", "families": [
        {"type": "cbn_.*", "die": "QC", "family": "qc", "adapter": ["x"]}, {"type": "hd_.*", "die": "HEAD", "family": "head", "adapter": ["x"]}]}))
    (rt / "autoloop.py").write_text("print('--die --type --kit')\n")
    (coord / "autopilot/autoloop.json").write_text(json.dumps({"rt": str(tmp_path / "rt"), "auto": auto}))
    monkeypatch.setattr(E, "hub_clients", lambda: [])
    monkeypatch.setattr(E, "post", lambda *a: None)
    launched = []
    monkeypatch.setattr(E, "launch", lambda coord, cfg, d, *a, **kw: launched.append(d["type"]) or "LAUNCHED " + d["type"])
    return str(coord), launched


def test_tick_empty_auto_list_only_shows(tmp_path, monkeypatch):
    coord, launched = hub(tmp_path, monkeypatch, [])
    assert E.tick(coord, plan_only=True) == 0 and not os.path.exists(L.path(coord))      # plan: list only
    assert E.tick(coord) == 0 and launched == []
    assert {k: r["verdict"] for k, r in L.read(coord).items()} == {("QC", "cbn_q"): "NOT-AUTO", ("HEAD", "hd_x"): "NOT-AUTO"}
    assert L.owned(coord) == {} and "cbn_q" in open(os.path.join(coord, "lanes/AUTOLOOP-DRY.tsv")).read()


def test_tick_auto_is_per_family(tmp_path, monkeypatch):
    coord, launched = hub(tmp_path, monkeypatch, ["QC/qc"])
    assert E.tick(coord) == 0 and launched == ["cbn_q"]
    assert L.read(coord)[("HEAD", "hd_x")]["verdict"] == "NOT-AUTO"
    del launched[:]
    assert E.tick(coord, mode="dry") == 0 and launched == []                              # dry overrides the list


def test_auto_list_does_not_lift_the_redesign_hold(tmp_path):
    d = E.decide([row()], ctx(tmp_path, redesign=REDESIGN), {}, dict(CFG, driver_holds=True))[0]
    assert d["action"] == "HELD-REDESIGN" and d["analyse"]
    d = E.decide([row()], ctx(tmp_path, redesign=REDESIGN), {}, dict(CFG, driver_holds=True, auto=[]))[0]
    assert d["action"] == "HELD-REDESIGN" and not d["analyse"]


REDESIGN = E.redesign_rows(open(os.path.join(HERE, "redesign.tsv")).read())


def test_redesign_families():
    f = lambda die, t: E.redesign_family(die, t, REDESIGN, CFG)
    assert f("S81", "col_h10_r1__t1") == "s81-column" and f("S81", "ot_s81sl_leaf__t12") == "s81-leaf"
    assert f("S81", "ot_s81sl_kv_leaf__t3") == "s81-leaf" and f("KV", "kv3_pv") == "kv"
    assert f("S81", "svc_hi_dsdv_svc_rs__t5") == "s81-svc" and f("S81", "dsdv_slice_c1x_C__t1") == "s81-dsdv" and f("S81", "serdes__t13") == "s81-serdes"
    assert f("S81", "seqhost__t1") == "" and f("S81", "gunit__t1") == "" and f("QC", "cbn_q00") == "" and f("HEAD", "hd_host_e") == ""
    assert E.redesign_family("KV", "kv3_pv", REDESIGN, dict(CFG, redesign_released=["kv"])) == ""


def test_held_redesign(tmp_path):
    os.environ["HOME"] = str(tmp_path)
    c = ctx(tmp_path, redesign=REDESIGN)
    d = E.decide([row()], c, {}, CFG)[0]
    assert d["action"] == "HELD-REDESIGN" and not d["analyse"] and E.pick([d], CFG, 0) == []     # driver has no hold yet: ledger only
    with pytest.raises(ValueError):
        E.launch_argv(d, CFG, "u", "/l")
    cfg = dict(CFG, driver_holds=True)
    d = E.decide([row()], c, {}, cfg)[0]
    assert d["analyse"] and E.pick([d], cfg, 0) == [d] and "autoloop.py run" in E.launch_argv(d, cfg, "u", "/l")[-1]
    assert not E.decide([row(fix="live: epyc9 5_1_grt (KIT-WAVE)")], c, {}, cfg)[0]["analyse"]
    coord, rows = str(tmp_path / "c"), {}
    ok = lambda argv, **kw: subprocess.CompletedProcess(argv, 0, "", "")
    k = ("S81", "col_a__t1")
    assert E.launch(coord, cfg, d, rows, "f1", 1000, run=ok, active=lambda u: True).startswith("ANALYSE-HELD")
    assert rows[k]["verdict"] == "HELD-REDESIGN" and L.owned(coord) == {}
    assert not E.decide([row()], c, rows, cfg)[0]["analyse"]                      # a call is outstanding
    put_log(rows[k]["unit"], 10)
    ev, again = E.reconcile(coord, cfg, rows, 1100, active=lambda u: False, state=lambda *a: (None, ""))
    assert again == [k] and rows[k]["step"] == "waiting"
    cfg.update(redesign_rows=REDESIGN, families_path=c["families"])
    assert E.call_again(coord, cfg, rows, k, 1200, run=ok, active=lambda u: False) == ""
    put_log(rows[k]["unit"], 30)
    ev, again = E.reconcile(coord, cfg, rows, 1300, active=lambda u: False, state=lambda *a: ({"families": {"FF": 2}}, "s"))
    assert rows[k]["verdict"] == "HELD-REDESIGN" and rows[k]["step"] == "held" and rows[k]["families"] == "FF=2" and again == []
    assert ev[0].startswith("HELD-REDESIGN")
    assert not E.decide([row()], c, rows, cfg)[0]["analyse"]                      # final for this kit
    assert E.decide([row(kit="/new/kit")], c, rows, cfg)[0]["analyse"]
    listed = dict(cfg, representatives={"s81-column": ["col_a__t1"]})
    assert E.decide([row()], c, rows, listed)[0]["action"] == "LAUNCH"


def test_representative_may_loop(tmp_path):
    os.environ["HOME"] = str(tmp_path)
    c = ctx(tmp_path, redesign=REDESIGN, remote_active=lambda h, u: u == "busy")
    rep = {"type": "col_a__t1", "host": "epyc10", "kit": "/rep/private/X/col_a__t1_1/gen/col_a__t1"}
    cfg = dict(CFG, representatives={"s81-column": [rep]})
    # production jobs of the type do not block the representative: only its own kit does.  --kit is the failing kit; the driver adopts the entry's
    d = E.decide([row(fix="live: epyc9 5_1_grt (KIT-WAVE)")], c, {}, cfg)[0]
    assert d["action"] == "LAUNCH" and d["kit"] == row()["kit_dir"]
    coord, rows, k = str(tmp_path / "c"), {}, ("S81", "col_a__t1")
    ok = lambda argv, **kw: subprocess.CompletedProcess(argv, 0, "", "")
    E.launch(coord, dict(cfg, driver_holds=True), d, rows, "f1", 1000, run=ok, active=lambda u: True)
    put_log(rows[k]["unit"], 30)
    E.reconcile(coord, cfg, rows, 1100, active=lambda u: False, state=lambda *a: (None, ""))
    again = E.decide([row()], c, rows, cfg)[0]
    assert again["action"] == "HELD-REDESIGN" and not again["analyse"]             # exit 30 is final for this kit and entry
    moved = dict(cfg, representatives={"s81-column": [dict(rep, kit="/rep/new")]})
    assert E.decide([row()], c, rows, moved)[0]["action"] == "LAUNCH"
    busy = dict(cfg, representatives={"s81-column": [dict(rep, unit="busy")]})
    assert E.decide([row()], c, {}, busy)[0]["action"] == "WATCH"
    run = dict(c, noprog=[{"host": "epyc10", "stage": "4_1_cts", "kit": rep["kit"]}])
    assert E.decide([row()], run, {}, cfg)[0]["action"] == "WATCH"
    assert E.decide([row(type="col_b")], c, {}, cfg)[0]["action"] == "HELD-REDESIGN"




def test_watchers_credit_the_loop(tmp_path):
    ap = os.path.join(HERE, "..", "autopilot")
    sys.path.insert(0, ap)
    import fail_route as FR
    import noprog_watchdog as NW
    import orphan_scan as OS
    kit = "/srv/opentallas-scratch2/claude/kw/runs/s81/kit-wave/s81/ev/private/AUTOLOOP/t_1/gen/t"
    assert NW.owner_of([{"kit": kit}]) == "AUTOLOOP"
    assert NW.unsignable_exempt(kit, "", "route") == ""          # a loop rebuild kit is still cancelled when measured unable to sign
    assert NW.lane_own_kit(kit) == "AUTOLOOP"                  # NO-PROGRESS / GRT-STUCK: report only
    assert NW.unsignable_exempt("/srv/opentallas-scratch2/claude/AUTOLOOP/measure/t", "", "route")
    assert OS.classify({"origin": kit}, {}, [], 0.0)[0] == "LANE"
    coord = str(tmp_path)
    L.update("S81", "t", coord, verdict="RUNNING")
    st = {"fail_sigs": {"s81|t": {"last": 100, "cls": "PLAN", "stage": "place", "reason": "PLACE-SETUP-STOP"},
                        "s81|u": {"last": 100, "cls": "PLAN", "stage": "place", "reason": "PLACE-SETUP-STOP"}},
          "items": {"s81|t|e": {"status": "FAIL"}, "s81|u|e": {"status": "FAIL"}}}
    assert [x[1] for x in FR.kit_failures(st, 200, 1, FR.autoloop_owned(coord))] == ["u"]
