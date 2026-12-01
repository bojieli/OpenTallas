"""KW-FIX-44 11-09 (COORD KW44-5): ot-run-sealed seals autopilot's route / finish submissions (signoff_chain.py: route,
sign-off, late ECO, routed LEC) with declared inputs: K (the sealed place output), the sha-pinned admission tool bundle
and the KWCHILD records.  Opt-in by conf "ap_goals", narrowed by "ap_pilot"; everything else passes through."""
import base64
import json
from importlib.machinery import SourceFileLoader
from pathlib import Path

import pytest

M = SourceFileLoader("ot_run_sealed_ap", str(Path(__file__).with_name("ot-run-sealed"))).load_module()

K = "/srv/opentallas-scratch2/claude/kw27-wave-1109/runs/s81/kit-wave/s81/e9/items/ot_s81sl_leaf__t25/attempt_3/gen/ot_s81sl_leaf__t25"
R = "/srv/opentallas-scratch2/claude/kw27-wave-1109/runs/s81/kit-wave/s81/e9/runner/run_kit.sh"
META = {"dir": "/srv/opentallas-scratch2/claude/autopilot/admission_tools/c5077de0f0a08fd1bc7c", "sha256": "c5077de0" * 8,
        "source_host": "hub", "chain": "x", "preflight": "y"}
BOOT = "import base64\nprint('ADMISSION_TOOLS READY '+meta['sha256'])\n"


def ap_argv(goal="route", kit=K, extra=(), late=True):
    enc = base64.b64encode(json.dumps(META).encode()).decode()
    return (["--mem", "48", "--threads", "16", "--dir", kit, "--stage", kit, "--stage", R] + list(extra)
            + ["--", "python3", "-c", BOOT, enc] + ([] if late else ["--no-late-eco"]) + [R, kit, goal, "48", "16"])


def conf(**kw):
    c = {"enabled": True, "dirs": ["/srv/opentallas-scratch2/claude/kw27-wave-1109/runs/"], "hosts": ["epyc2"],
         "backend": "/wave/ot-run", "sealed_backend": "/sb/ot-run", "capacity_passthru": False, "stages": ["place"]}
    c.update(kw)
    return c


def ok(h, runner, k, bundle=None):
    return True, ["/srv/x/child_rec"] + (["BUNDLE_OK"] if bundle else [])


def spec_of(argv):
    return json.load(open(argv[argv.index("--job") + 1]))


def test_ap_call_parses_the_bootstrap_shape():
    a = ap_argv()
    cmd = a[a.index("--") + 1:]
    runner, k, goal, meta = M.ap_call(cmd, ("route",))
    assert (runner, k, goal, meta["sha256"]) == (R, K, "route", META["sha256"])
    cmd2 = ap_argv(late=False)
    assert M.ap_call(cmd2[cmd2.index("--") + 1:], ("route",))[2] == "route"            # --no-late-eco skipped
    assert M.ap_call(cmd, ("finish",)) is None                                          # goal not opted in
    assert M.ap_call(["python3", "-c", "print(1)", "e30=", R, K, "route", "48", "16"], ("route",)) is None   # not the bootstrap
    assert M.ap_call(["bash", "-c", "bash r k place 48 16"], ("route",)) is None


def test_default_conf_passes_autopilot_through_unchanged(tmp_path, monkeypatch):
    out, why = M.decide(ap_argv(), conf(spec_dir=str(tmp_path)), check=ok)
    assert out[0] == "/wave/ot-run" and why == "not a place call"
    monkeypatch.setenv("OT_RUN_SEALED_BACKEND", "/ap/kw10/ot-run")                       # autopilot keeps its backend
    out, _ = M.decide(ap_argv(), conf(spec_dir=str(tmp_path)), check=ok)
    assert out == ["/ap/kw10/ot-run"] + ap_argv()


def test_opted_in_event_uses_preflight_backend_without_bypassing_sealing(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_RUN_EVENT_ENV", "/coord/events/c9.env")
    monkeypatch.setenv("OT_RUN_SEALED_BACKEND", "/ap/kw10/ot-run")

    out, _ = M.decide(ap_argv(), conf(spec_dir=str(tmp_path)), check=ok)
    assert out == [str(Path.home() / ".local/bin/ot-run")] + ap_argv()

    out, why = M.decide(ap_argv(), conf(spec_dir=str(tmp_path), ap_goals=["route"]), check=ok)
    assert out[0] == "/sb/ot-run" and "--job" in out
    assert why == f"SEALED on epyc2: {K}"


def test_route_is_sealed_with_declared_inputs(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_RUN_SEALED_BACKEND", "/ap/kw10/ot-run")
    out, why = M.decide(ap_argv(extra=["--priority", "die", "--crit"]),
                        conf(spec_dir=str(tmp_path), ap_goals=["route", "finish"]), check=ok)
    assert why == f"SEALED on epyc2: {K}"
    assert out[:9] == ["/sb/ot-run", "--mem", "48", "--threads", "16", "--hosts", "epyc2", "--job", out[8]]
    assert "--crit" in out and out[out.index("--priority") + 1] == "die"
    assert out[out.index("--") + 1:] == ap_argv()[ap_argv().index("--") + 1:]           # the command is unchanged
    s = spec_of(out)
    assert s["name"] == "ot_s81sl_leaf__t25-route" and s["work"] == {"at": K, "seed": [{"path": K}]}
    assert s["inputs"][0] == {"path": META["dir"], "at": META["dir"], "host": "hub"}      # read locally when present, else fetched from the hub
    assert {"path": R} in s["inputs"] and {"path": "/srv/x/child_rec"} in s["inputs"]
    assert "BUNDLE_OK" not in json.dumps(s["inputs"])
    assert s["tools_sha256"] == META["sha256"] and s["return"] == {"to": K, "paths": ["."]}
    assert [p["path"] for p in s["publish"]] == ["run", "signoff"]


def test_bundle_missing_on_host_is_fetched_from_the_hub(tmp_path):
    out, _ = M.decide(ap_argv(), conf(spec_dir=str(tmp_path), ap_goals=["route"]),
                      check=lambda h, r, k, b=None: (True, []))
    assert spec_of(out)["inputs"][0] == {"path": META["dir"], "at": META["dir"], "host": "hub"}


def test_pilot_list_narrows_and_dirs_still_apply(tmp_path):
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], ap_pilot=["kv3_pv_v8/attempt_11/"])
    out, why = M.decide(ap_argv(), c, check=ok)
    assert out[0] == "/wave/ot-run" and why == "not an ap pilot kit"
    c["ap_pilot"] = ["ot_s81sl_leaf__t25/attempt_3/"]
    assert M.decide(ap_argv(), c, check=ok)[1].startswith("SEALED on epyc2")
    other = "/srv/opentallas-scratch2/claude/lane/kit"
    out, why = M.decide(ap_argv(kit=other), conf(spec_dir=str(tmp_path), ap_goals=["route"]), check=ok)
    assert why == "not a pilot dir"


def test_not_ready_host_passes_through(tmp_path):
    out, why = M.decide(ap_argv(), conf(spec_dir=str(tmp_path), ap_goals=["route"]),
                        check=lambda h, r, k, b=None: (False, []))
    assert out[0] == "/wave/ot-run" and why.startswith("kit/runner/ot-job/bwrap not ready")


def test_place_calls_are_unchanged(tmp_path):
    a = ["--mem", "48", "--threads", "16", "--dir", K, "--", "bash", "-c", f"bash {R} {K} place 48 16"]
    out, why = M.decide(a, conf(spec_dir=str(tmp_path), ap_goals=["route"]), check=lambda h, r, k: (True, []))
    s = spec_of(out)
    assert why.startswith("SEALED") and s["name"].endswith("-place") and "tools_sha256" not in s


def test_gap_fallback_knows_the_ap_target():
    a = ap_argv()
    assert M.sealed_target(a[a.index("--") + 1:], conf(ap_goals=["route"])) == (K, "route")
    assert M.sealed_target(a[a.index("--") + 1:], conf()) is None


ROWS = {"epyc2": {"load": 90, "ncpu": 96, "admit": 20, "waiting_gb": 0, "ok": True},
        "intel1": {"load": 10, "ncpu": 112, "admit": 170, "waiting_gb": 0, "ok": True}}


def test_cross_host_fetch_when_no_holder_admits(tmp_path, monkeypatch):
    """COORD 13:0x: K's holder (epyc2) cannot admit 48 GB, intel1 can -> sealed on intel1, every input fetched from
    epyc2 (bundle from the hub), K copied back to epyc2 after"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    seen = []
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], ap_fetch_hosts=["epyc2", "intel1"])
    out, why = M.decide(ap_argv(), c, check=lambda h, r, k, b=None: (True, ["/srv/x/child_rec"]),
                        fetch=lambda h, b, k: (seen.append((h, k)), (True, []))[1])
    assert why == f"SEALED on intel1: {K} (inputs fetched from epyc2)" and seen == [("intel1", K)]
    assert out[out.index("--hosts") + 1] == "intel1"
    s = spec_of(out)
    assert s["work"]["seed"] == [{"path": K, "host": "epyc2"}]
    assert s["inputs"][0]["host"] == "hub"                                               # bundle not on intel1
    assert {"path": R, "host": "epyc2"} in s["inputs"] and {"path": "/srv/x/child_rec", "host": "epyc2"} in s["inputs"]
    assert s["copy_back"] == {"from": "intel1", "to": "epyc2", "path": K}
    assert s["return"] == {"to": K, "paths": ["."]}


def test_place_uses_sealed_backend_disk_admission_before_fetch(tmp_path, monkeypatch):
    legacy = ("ot-run status: localhost admits 729 GB load 15/112 scratch 113 GB"
              " | epyc7 admits 180 GB load 85/96 scratch 290 GB")
    sealed = ("ot-run status: localhost REFUSED (scratch disk /srv/opentallas-scratch2 has 113 GB free < floor 150 GB)"
              " | epyc7 admits 180 GB load 85/96 scratch 290 GB"
              " | epyc10 REFUSED (scratch disk has 0 GB free < floor 50 GB) DRAINING (0 of 90 GB)")
    monkeypatch.setattr(M.subprocess, "run", lambda a, **kw: type("Result", (), {
        "stdout": sealed if a == ["/sb/ot-run", "--status"] else legacy})())
    c = conf(spec_dir=str(tmp_path), hosts=["intel2"], place_fetch=True, ap_fetch_hosts=["epyc7"])
    argv = ["--mem", "48", "--threads", "8", "--dir", K, "--", "bash", "-c", f"bash {R} {K} place 48 8"]
    out, why = M.decide(argv, c, check=lambda *a: (True, []), fetch=lambda *a: (True, []))
    assert out[out.index("--hosts") + 1] == "epyc7"
    assert "inputs fetched from intel2" in why
    assert M.status_rows("/sb/ot-run")["epyc10"]["draining"]


def test_drained_host_only_donates_inputs(tmp_path, monkeypatch):
    status = ("ot-run status: epyc10 admits 251 GB load 48/96 scratch 93 GB "
              "DRAINING (93 of 9999 GB, new job dirs refused) | "
              "intel1 admits 298 GB load 70/112 scratch 187 GB "
              "DRAINING (187 of 250 GB, new job dirs refused) | "
              "epyc8 admits 95 GB load 63/96 scratch 165 GB")
    monkeypatch.setattr(M.subprocess, "run", lambda *args, **kwargs: type("Result", (), {"stdout": status})())
    settings = conf(spec_dir=str(tmp_path), ap_goals=["route"], hosts=["epyc10"],
                    ap_fetch_hosts=["intel1", "epyc8"], capacity_passthru=True)
    probed = []

    def fetch(host, bundle, kit):
        probed.append(host)
        return True, []

    out, why = M.decide(ap_argv(), settings, check=ok, fetch=fetch)
    assert why == f"SEALED on epyc8: {K} (inputs fetched from epyc10)"
    assert probed == ["epyc8"]
    assert spec_of(out)["copy_back"]["to"] == "epyc10"

    settings["ap_fetch_hosts"] = ["intel1"]
    out, _ = M.decide(ap_argv(), settings, check=ok, fetch=fetch)
    assert out == ["/wave/ot-run"] + ap_argv()
    assert probed == ["epyc8"]


def test_no_fetch_when_holder_admits_or_not_configured(tmp_path, monkeypatch):
    rows = dict(ROWS, epyc2=dict(ROWS["epyc2"], admit=100))
    monkeypatch.setattr(M, "status_rows", lambda b: rows)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], ap_fetch_hosts=["intel1"])
    out, why = M.decide(ap_argv(), c, check=ok, fetch=lambda h, b, k: (True, []))
    assert why == f"SEALED on epyc2: {K}" and "copy_back" not in spec_of(out)
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    out, why = M.decide(ap_argv(), conf(spec_dir=str(tmp_path), ap_goals=["route"]), check=ok)
    assert why == f"SEALED on epyc2: {K}"                                                # opt-in only
    out, why = M.decide(ap_argv(), c, check=ok, fetch=lambda h, b, k: (False, []))       # fetch host not ready
    assert why == f"SEALED on epyc2: {K}"


def test_job_root_on_scratch3_when_scratch2_is_under_the_floor(tmp_path, monkeypatch):
    """COORD 14:3x: a sealed job's dir may sit on scratch3: spec root + ot-run --dir name it; opt-in by conf job_roots"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    r3 = "/srv/opentallas-scratch3/claude/ot-jobs"
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], ap_fetch_hosts=["intel1"], job_roots=True,
             job_root_of=lambda h: r3)
    out, why = M.decide(ap_argv(), c, check=lambda h, r, k, b=None: (True, []), fetch=lambda h, b, k: (True, []))
    assert out[out.index("--hosts") + 1] == "intel1" and out[out.index("--dir") + 1] == r3
    assert out.index("--dir") < out.index("--")
    assert spec_of(out)["root"] == r3
    c.pop("job_roots")
    out, _ = M.decide(ap_argv(), c, check=lambda h, r, k, b=None: (True, []), fetch=lambda h, b, k: (True, []))
    assert "root" not in spec_of(out) and "--dir" not in out[:out.index("--")]


def test_holder_that_admits_is_preferred_over_the_first_host(tmp_path, monkeypatch):
    rows = dict(ROWS, epyc7={"load": 120, "ncpu": 96, "admit": 5, "waiting_gb": 400, "ok": True},
                epyc2=dict(ROWS["epyc2"], admit=200))
    monkeypatch.setattr(M, "status_rows", lambda b: rows)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], hosts=["epyc7", "epyc2"], ap_fetch_hosts=["intel1"])
    out, why = M.decide(ap_argv(), c, check=ok, fetch=lambda h, b, k: (True, []))
    assert why == f"SEALED on epyc2: {K}" and "copy_back" not in spec_of(out)


def test_job_root_shell_picks_root_with_most_usable_space():
    assert M.JOB_ROOTS[0].startswith("/srv/opentallas-scratch2/") and M.JOB_ROOTS[1].startswith("/srv/opentallas-scratch3/")
    assert "-ge 60" in M.JOB_ROOT_SH and "JOBROOT=" in M.JOB_ROOT_SH and "bf+20" in M.JOB_ROOT_SH      # JOBROOT-S3 11-18: most usable space, scratch2 kept unless scratch3 is 20 GB larger


def test_not_admitted_signature():
    assert M.not_admitted(["ot-run: -> epyc7 (will queue)\n", "ot-run: NOT RUN on epyc7: ot-heavy exit 75\n"])
    assert not M.not_admitted(["ot-heavy: admitted on x\n", "ot-run: NOT RUN on epyc7: ot-heavy exit 75\n"])
    assert not M.not_admitted(["ot-run: RAN on epyc7 (unit u): exit 1\n"])
    assert M.with_max_wait(["b", "--max-wait", "9", "--hosts", "h", "--", "x"], 600) == ["b", "--hosts", "h", "--max-wait", "600", "--", "x"]


def test_rehand_moves_a_waiter_that_was_not_admitted(tmp_path, monkeypatch):
    """COORD 15:5x: a sealed job not admitted in rehand_after_s on its host is placed again with that host excluded"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    monkeypatch.setattr(M, "log", lambda c, m: None)
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], hosts=["epyc2", "intel1"], rehand_after_s=600)
    monkeypatch.setattr(M.sys, "argv", ["ot-run-sealed"] + ap_argv())
    first, _ = M.decide(ap_argv(), dict(c, hosts=["epyc2"]), check=ok)
    assert first[first.index("--hosts") + 1] == "epyc2"
    calls = []

    def fake_run(a, conf_, orig):
        calls.append(a)
        if len(calls) == 1:
            M.LAST_OUT[:] = ["ot-run: NOT RUN on epyc2: ot-heavy exit 75\n"]
            return 75
        M.LAST_OUT[:] = ["ot-heavy: admitted on x\n"]
        return 0
    monkeypatch.setattr(M, "run_sealed", fake_run)
    real = M.decide
    monkeypatch.setattr(M, "decide", lambda a, cf, exclude=(): real(a, cf, check=ok, exclude=exclude))
    rc, last = M.rehand(first, c, "SEALED")
    assert rc == 0 and len(calls) == 2
    assert calls[0][calls[0].index("--max-wait") + 1] == "600"
    assert last[last.index("--hosts") + 1] == "intel1"


def test_rehand_off_by_default_and_never_unsealed(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "log", lambda c, m: None)
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"])
    first, _ = M.decide(ap_argv(), c, check=ok)
    seen = []
    monkeypatch.setattr(M, "run_sealed", lambda a, cf, o: (seen.append(a), 0)[1])
    rc, _ = M.rehand(first, c, "SEALED")
    assert rc == 0 and "--max-wait" not in seen[0][:seen[0].index("--")]


def test_rehand_keeps_probing_when_no_other_host_qualifies_then_moves(tmp_path, monkeypatch):
    """REPROBE_1114: with no other holder the job used to wait unbounded; it now re-probes every 3 x rehand_after_s and moves when a holder appears"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    monkeypatch.setattr(M, "log", lambda c, m: None)
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], hosts=["epyc2", "intel1"], rehand_after_s=600, rehand_max=1)
    monkeypatch.setattr(M.sys, "argv", ["ot-run-sealed"] + ap_argv())
    first, _ = M.decide(ap_argv(), dict(c, hosts=["epyc2"]), check=ok)
    calls = []

    def fake_run(a, conf_, orig):
        calls.append(a)
        if len(calls) < 4:
            M.LAST_OUT[:] = ["ot-run: NOT RUN on x: ot-heavy exit 75\n"]
            return 75
        M.LAST_OUT[:] = ["ot-heavy: admitted on x\n"]
        return 0
    monkeypatch.setattr(M, "run_sealed", fake_run)
    real = M.decide
    holders = {"n": 0}

    def fake_decide(a, cf, exclude=()):
        holders["n"] += 1
        hosts = ["epyc2"] if holders["n"] < 3 else ["epyc2", "intel1"]        # intel1 holds the kit only from the 3rd probe on
        return real(a, dict(cf, hosts=hosts), check=ok, exclude=exclude)
    monkeypatch.setattr(M, "decide", fake_decide)
    rc, last = M.rehand(first, c, "SEALED")
    assert rc == 0 and len(calls) == 4                         # more rounds than rehand_max=1: it kept probing
    assert calls[1][calls[1].index("--max-wait") + 1] == "1800"  # slow round after a probe that found no other holder
    assert last[last.index("--hosts") + 1] == "intel1"


K2 = "/srv/opentallas-scratch2/claude/codex-s81-wave-1345/kit-wave/qwen_kvsys/e1/items/kv3_x/attempt_2/gen/kv3_x"


def ap_argv2():
    return [a.replace(K, K2) for a in ap_argv()]


def test_widened_every_ap_kit_is_sealed_without_a_pilot_list(tmp_path, monkeypatch):
    """COORD 17:3x step 1: no ap_pilot list -> every autopilot route/finish kit under a claude scratch root is sealed;
    a non-autopilot call still passes through"""
    c = conf(spec_dir=str(tmp_path), ap_goals=["route", "finish"],
             dirs=["/srv/opentallas-scratch2/claude/", "/srv/opentallas-scratch3/claude/"])
    out, why = M.decide(ap_argv2(), c, check=ok)
    assert why == f"SEALED on epyc2: {K2}" and out[0] == "/sb/ot-run"
    assert spec_of(out)["work"]["seed"][0]["path"] == K2
    out, why = M.decide(["--mem", "8", "--", "bash", "-c", "true"], c, check=ok)
    assert out[0] == "/wave/ot-run"
    piloted = dict(c, ap_pilot=["/items/other/"])                     # the old pilot narrowing still works when set
    assert M.decide(ap_argv2(), piloted, check=ok)[1] == "not an ap pilot kit"


def test_hub_only_kit_is_fetched_to_a_sealed_host(tmp_path, monkeypatch):
    """the hub holds K but has no ot-job: K + runner + child records are fetched from it to a fetch host that admits,
    and K is copied back to the hub; no fetch host admits -> unsealed pass-through, never a sealed run on the hub"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    c = conf(spec_dir=str(tmp_path), ap_goals=["route"], ap_fetch_hosts=["epyc2", "intel1"], ap_source_hosts=["hub"])
    no = lambda h, r, k, b=None: (False, [])
    src = lambda h, r, k: (h == "hub", ["/srv/x/child_rec"])
    out, why = M.decide(ap_argv(), c, check=no, fetch=lambda h, b, k: (True, []), source=src)
    assert why == f"SEALED on intel1: {K} (inputs fetched from hub)"
    s = spec_of(out)
    assert s["work"]["seed"] == [{"path": K, "host": "hub"}] and s["copy_back"] == {"from": "intel1", "to": "hub", "path": K}
    assert {"path": "/srv/x/child_rec", "host": "hub"} in s["inputs"]
    out, why = M.decide(ap_argv(), c, check=no, fetch=lambda h, b, k: (False, []), source=src)
    assert out[0] == "/wave/ot-run" and "held only on hub" in why
    out, why = M.decide(ap_argv(), dict(c, ap_source_hosts=[]), check=no, fetch=lambda h, b, k: (True, []), source=src)
    assert out[0] == "/wave/ot-run" and "not ready" in why


def place_argv(kit=K):
    return ["--mem", "48", "--threads", "8", "--dir", kit, "--stage", kit, "--", "bash", "-c", f"bash {R} {kit} place 48 8"]


def test_scan_finds_flow_paths_not_comments_or_globs(tmp_path):
    """step 2: the submit scan reads the kit's flow files; a comment, a glob pattern and json records are not inputs"""
    k = tmp_path / "kit"
    (k / "run").mkdir(parents=True)
    (k / "config.mk").write_text("export X = /srv/opentallas-scratch2/claude/other_lane/gen/split_clean.json\n"
                                 "# export Y = /srv/opentallas-scratch2/claude/comment_only/x\n"
                                 "set g [glob /srv/opentallas*/claude/a/*]\n")
    (k / "prov.json").write_text('{"src": "/srv/opentallas-scratch2/claude/record_only/x"}')
    (k / "run" / "x.tcl").write_text("source /srv/opentallas-scratch2/claude/in_run/x.tcl\n")
    import subprocess, sys
    p = subprocess.run([sys.executable, "-I", "-c", M.SCAN_PY, str(k)], capture_output=True, text=True)
    refs = json.loads(p.stdout.split("SCAN ", 1)[1])
    assert refs == {"/srv/opentallas-scratch2/claude/other_lane/gen/split_clean.json": ["config.mk", False]}


def test_declared_inputs_split():
    refs = {R: ["config.mk", True], "/srv/c/rec/a.lib": ["x.tcl", True], "/srv/tools/t.py": ["x.sh", True],
            "/srv/opentallas-scratch2/claude/other/gen/split_clean.json": ["config.mk", True], "/srv/gone/x": ["y.tcl", False]}
    extra, bad = M.declared_inputs(refs, R, ["/srv/c/rec"], {"declared_roots": ["/srv/tools"]})
    assert extra == [{"path": "/srv/tools/t.py"}]
    assert sorted(b[0] for b in bad) == ["/srv/gone/x", "/srv/opentallas-scratch2/claude/other/gen/split_clean.json"]


def test_place_with_undeclared_path_fails_closed_at_submit(tmp_path, monkeypatch):
    """MUTANT (step 2): a kit naming another lane's file is REFUSED at submit, with the path in the reason; nothing runs.
    declare=warn seals it anyway (bwrap then hides the path) and reports it; a declared tool path becomes an input"""
    other = "/srv/opentallas-scratch2/claude/other_lane/gen/split_clean.json"
    c = conf(spec_dir=str(tmp_path), declare="enforce", declared_roots=["/srv/tools"])
    scan = {other: ["config.mk", True], "/srv/tools/t.py": ["run_x.sh", True]}
    c["scan_of"] = lambda h, k: scan
    out, why = M.decide(place_argv(), c, check=ok)
    assert out[0] == M.REFUSE and other in why and "config.mk" in why
    M.DECLARE_WARN[:] = []
    out, why = M.decide(place_argv(), dict(c, declare="warn"), check=ok)
    assert out[0] == "/sb/ot-run" and [b[0] for b in M.DECLARE_WARN] == [other]
    assert {"path": "/srv/tools/t.py"} in spec_of(out)["inputs"]
    M.DECLARE_WARN[:] = []
    del scan[other]
    out, why = M.decide(place_argv(), c, check=ok)
    assert out[0] == "/sb/ot-run" and {"path": "/srv/tools/t.py"} in spec_of(out)["inputs"]
    c["scan_of"] = lambda h, k: None                                     # no scan -> closed, not open
    assert M.decide(place_argv(), c, check=ok)[0][0] == M.REFUSE


def test_place_fetch_and_wave_roots(tmp_path, monkeypatch):
    """a sealed place whose holder cannot admit runs on a fetch host (place_fetch), scanned on the holder; the wave's
    declared die inputs (src tree, plan dir, item dir) are declared roots"""
    monkeypatch.setattr(M, "status_rows", lambda b: ROWS)
    monkeypatch.setattr(M, "row_admits", lambda r, mem: bool(r) and r["admit"] >= int(mem))
    wc = tmp_path / "kit_wave.json"
    wc.write_text(json.dumps({"dies": {"s81": {"src": "/srv/s/src_x", "plan": "/srv/p/plan_c.json", "note": "/srv/no"}}}))
    roots = M.wave_roots(K, str(wc))
    assert "/srv/s/src_x" in roots and "/srv/p" in roots and "/srv/no" not in roots
    assert K.split("/attempt_")[0] in roots
    seen = []
    c = conf(spec_dir=str(tmp_path), declare="enforce", wave_conf=str(wc), ap_fetch_hosts=["epyc2", "intel1"], place_fetch=True,
             scan_of=lambda h, k: (seen.append(h), {"/srv/s/src_x/physical/a.lef": ["pdn.tcl", True]})[1])
    out, why = M.decide(place_argv(), c, check=ok, fetch=lambda h, b, k: (True, []))
    assert why == f"SEALED on intel1: {K} (inputs fetched from epyc2)" and seen == ["epyc2"]
    s = spec_of(out)
    assert {"path": "/srv/s/src_x/physical/a.lef", "host": "epyc2"} in s["inputs"]
    assert s["copy_back"] == {"from": "intel1", "to": "epyc2", "path": K}
    assert M.sealed_ap(out, c)                                     # re-hand applies to sealed place jobs too


W = K.split("/gen/")[0]
SRC = "/srv/opentallas-scratch2/claude/kw27/src_02909"
PLAN = "/srv/opentallas-scratch2/claude/kw27/plan_s81/plan.json"


def gen_argv(hosts="epyc2,epyc7"):
    cmd = (f"cd {SRC} && OT_FLOW_TAG=x python3 tools/die_plan/gen.py phys {PLAN} --out {W}/gen --types ot_s81sl_leaf__t25 "
           f"--bind /srv/opentallas-scratch2/claude/kw27/bind_s81/bind.f")
    return ["--mem", "24", "--threads", "2", "--dir", W, "--hosts", hosts, "--", "bash", "-c", cmd]


def test_gen_sealed_with_declared_inputs(tmp_path, monkeypatch):
    """step 2b: the wave's gen call runs as an ot-job on a gen host: src + every named path + wave roots read-only,
    work = W returned to W; the gen host order of the wave is kept"""
    monkeypatch.setattr(M, "status_rows", lambda b: None)
    seen = {}

    def chk(h, src, w, paths):
        seen[h] = paths
        return True, [p for p in paths if "bind_s81" in p or "plan_s81" in p]
    c = conf(spec_dir=str(tmp_path), gen=True, hosts=["epyc7", "epyc2"])
    o, flags, cmd = M.parse(gen_argv())
    out, why = M.decide_gen(o, flags, cmd, M.gen_call(cmd), c, ["/wave/ot-run"], check=chk)
    assert why == f"SEALED gen on epyc2: {W}"
    s = spec_of(out)
    assert s["work"] == {"at": W, "seed": [{"path": W}]} and s["return"] == {"to": W, "paths": ["."]}
    assert {"path": SRC} in s["inputs"] and {"path": PLAN} in s["inputs"]
    assert {"path": "/srv/opentallas-scratch2/claude/kw27/bind_s81/bind.f"} in s["inputs"]
    assert not any(i["path"].startswith(W) for i in s["inputs"])          # W is the work dir, never an input
    assert out[out.index("--hosts") + 1] == "epyc2" and out[-3:-1] == ["bash", "-c"]
    assert M.sealed_target(M.parse(gen_argv())[2], c) == (W, "gen")


def test_gen_via_decide_and_off_by_default(tmp_path, monkeypatch):
    monkeypatch.setattr(M, "status_rows", lambda b: None)
    c = conf(spec_dir=str(tmp_path), gen=True, hosts=["epyc2"], gen_check=lambda h, s, w, p: (True, []))
    out, why = M.decide(gen_argv(), c)
    assert why.startswith("SEALED gen on epyc2")
    out, why = M.decide(gen_argv(), conf(spec_dir=str(tmp_path)))
    assert out[0] == "/wave/ot-run" and why == "not a place call"                      # no conf gen: unchanged
    out, why = M.decide(gen_argv(hosts="intel1"), c)
    assert out[0] == "/wave/ot-run" and "none of the gen hosts" in why                  # not a sealed host: unchanged


def test_gen_sealed_failure_reruns_unsealed_once(tmp_path, monkeypatch):
    """a mutant gen that reads an undeclared path fails inside the job; the shim logs the gap and reruns unsealed once"""
    calls = []
    gaps = tmp_path / "gaps.tsv"
    c = conf(gen=True, gaps=str(gaps), log=str(tmp_path / "l.log"))
    monkeypatch.setattr(M.sys, "argv", ["ot-run-sealed"] + gen_argv())
    monkeypatch.setattr(M.subprocess, "call", lambda a: (calls.append(a), 0)[1])
    sealed = ["/bin/sh", "-c", "echo 'cat: /srv/other-job/secret.v: Permission denied' >&2; exit 1"]
    rc = M.run_sealed(sealed, c, gen_argv())
    assert rc == 0 and calls == [["/wave/ot-run"] + gen_argv()]
    assert "gen" in gaps.read_text()


def test_gen_waits_sealed_when_no_gen_host_admits(tmp_path, monkeypatch):
    rows = {"epyc2": dict(admit=-1, waiting_gb=100.0, load=1, ncpu=1, capped=False, held=False),
            "epyc7": dict(admit=10, waiting_gb=0.0, load=1, ncpu=1, capped=False, held=False)}
    monkeypatch.setattr(M, "status_rows", lambda b: rows)
    c = conf(spec_dir=str(tmp_path), gen=True, hosts=["epyc2", "epyc7"], gen_check=lambda h, s, w, p: (True, []))
    out, why = M.decide(gen_argv(), c)
    assert why == f"SEALED gen on epyc7: {W}"                   # 24 GB fits nowhere now: the shorter queue, sealed
    out, why = M.decide(gen_argv(), dict(c, gen_capacity_passthru=True))
    assert out[0] == "/wave/ot-run" and why.startswith("capacity")


def test_gen_ok_splits_trees_with_escaping_symlinks(tmp_path):
    """ot_store refuses an input tree holding a symlink that leaves it: GEN_OK_PY declares such a tree child by child and
    binds each escaping link's resolved target at the link's own path (chains followed)"""
    import subprocess, sys as _s
    a, b, c = tmp_path / "plan", tmp_path / "other", tmp_path / "third"
    for d in (a, b, c):
        d.mkdir()
    (c / "x.md").write_text("y")
    (b / "real.md").symlink_to(c / "x.md")
    (a / "README.md").symlink_to(b / "real.md")
    (a / "plan.json").write_text("{}")
    (a / "sub").mkdir()
    (a / "sub" / "ok").write_text("1")
    (a / "rel").symlink_to("plan.json")
    clean = tmp_path / "clean"
    clean.mkdir()
    (clean / "f").write_text("z")
    out = subprocess.run([_s.executable, "-I", "-c", M.GEN_OK_PY, json.dumps([str(a), str(clean), str(tmp_path / "missing")])],
                         capture_output=True, text=True).stdout
    got = json.loads(out.split("INPUTS ", 1)[1])
    assert {"path": str(c / "x.md"), "at": str(a / "README.md")} in got
    assert {"path": str(a / "plan.json")} in got and {"path": str(a / "sub")} in got and {"path": str(clean)} in got
    assert {"path": str(a / "plan.json"), "at": str(a / "rel")} in got          # an inside link is fine but split with its tree
    assert not any(i.get("path") == str(a) for i in got)


def test_gen_work_with_escaping_link_is_seeded_by_child(tmp_path):
    """the work seed obeys the store rule: a link leaving W becomes an input at its own path, and its top-level name is not returned"""
    import json as _j, subprocess as _sp, sys as _s
    W = tmp_path / "W"; (W / "prov" / "plan").mkdir(parents=True); (W / "rtl").mkdir(); (W / "rtl" / "a.f").write_text("x")
    ext = tmp_path / "ext"; ext.mkdir(); (ext / "p.json").write_text("{}")
    (W / "prov" / "plan" / "p.json").symlink_to(ext / "p.json"); (W / "prov" / "v.py").write_text("y")
    (W / "plandir").mkdir(); (W / "plandir" / "self").symlink_to(W / "plandir" / "t"); (W / "plandir" / "t").write_text("z")
    out = _sp.run([_s.executable, "-I", "-c", M.GEN_OK_PY, _j.dumps([]), str(W)], capture_output=True, text=True, check=True).stdout
    inp = _j.loads(out.split("INPUTS ", 1)[1])
    s = M.gen_spec("/src", str(W), inp)
    assert {"path": str(ext / "p.json"), "at": str(W / "prov/plan/p.json")} in s["inputs"]
    seeds = {x["into"]: x["path"] for x in s["work"]["seed"]}
    assert seeds == {"plandir": str(W / "plandir"), "prov/v.py": str(W / "prov/v.py"), "rtl": str(W / "rtl")}
    assert s["return"]["paths"] == ["gen", "plandir", "rtl"]
    clean = tmp_path / "C"; clean.mkdir(); (clean / "f").write_text("1")
    out = _sp.run([_s.executable, "-I", "-c", M.GEN_OK_PY, _j.dumps([]), str(clean)], capture_output=True, text=True, check=True).stdout
    s = M.gen_spec("/src", str(clean), _j.loads(out.split("INPUTS ", 1)[1]))
    assert s["work"]["seed"] == [{"path": str(clean)}] and s["return"]["paths"] == ["."]


def test_gen_items_limits_sealed_gen_to_named_rows():
    src, base = "/w/src", "/srv/opentallas-scratch2/claude/r/items"
    call = lambda item: ["bash", "-c", f"cd {src} && python3 tools/die_plan/gen.py phys /p.json --out {base}/{item}/attempt_1/gen --types t"]
    assert M.conf_gen_call(call("a"), {}) is None
    assert M.conf_gen_call(call("a"), {"gen": True}) == (src, f"{base}/a/attempt_1")
    assert M.conf_gen_call(call("a"), {"gen": True, "gen_items": ["a"]}) == (src, f"{base}/a/attempt_1")
    assert M.conf_gen_call(call("b"), {"gen": True, "gen_items": ["a"]}) is None
    assert M.conf_gen_call(call("a"), {"gen": True, "gen_items": []}) is None
