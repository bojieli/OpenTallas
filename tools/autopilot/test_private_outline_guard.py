"""PLAN-RECONCILE 12-15: private-spec without --plan refuses a type whose wave-plan outline is not the counter's outline
(lanes/SLOT-OUTLINES.tsv, read by routed_tier.load_outlines); an explicit --plan, --allow-off-outline WHY, or a same-outline type proceed."""
import json
import socket
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

DIE = "qwen_kvsys"
ME = socket.gethostname()                   # the hub and the gen host are this machine: local reads, no ssh
SENTINEL = "SENTINEL: past the outline guard"


def no_ssh(*a, **k):
    raise AssertionError("no ssh expected: the plan and the outline table are local")


@pytest.fixture
def env(tmp_path, monkeypatch):
    """a hub-like HOME (~/coord/lanes/SLOT-OUTLINES.tsv: KV io_cor 2160 wide, pc 1080 wide) and a wave plan giving io_cor 1080 wide"""
    lanes = tmp_path / "home" / "coord" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "SLOT-OUTLINES.tsv").write_text("# die unit w h plan\nKV\tio_cor\t2160\t1278.72\tC5\nKV\tpc\t1080\t1278.72\tC5\n")
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    wave_plan = tmp_path / "wave_plan.json"
    wave_plan.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1080, 1278.72]}, "pc": {"outline_um": [1080, 1278.72]},
                                                         "uncounted": {"outline_um": [5, 5]}}}))
    c5_plan = tmp_path / "c5_plan.json"
    c5_plan.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [2160, 1278.72]}}}))
    cfg = tmp_path / "kit_wave.json"
    cfg.write_text(json.dumps({"dies": {DIE: {"plan": str(wave_plan), "gen_host": ME, "event": "e"}}}))
    seen = {}

    def fake_private_spec(cfg_, die, item, hub, plan=None, **k):        # the wave spec of the item: plan = --plan or the wave plan
        sp = {"die": die, "item": item, "kind": k.get("kind") or "type", "plan": plan or str(wave_plan), "gen_host": ME,
              "src": "/t", "private": {}}
        seen["sp"] = sp
        return sp

    monkeypatch.setattr(KW, "private_spec", fake_private_spec)
    monkeypatch.setattr(KW, "OT_RUN", "false")
    monkeypatch.setattr(KW, "tree_tools_refusal", lambda sp, plan, exempt: SENTINEL)     # stop right after the guard: rc 2 + SENTINEL
    import autopilot as AP
    monkeypatch.setattr(AP, "rpy", no_ssh)

    def run(*extra):
        seen.clear()
        rc = KW.main(["private-spec", DIE, *extra, "--config", str(cfg), "--hub", ME, "--host", ME, "--lane", "T", "--out", str(tmp_path / "out")])
        return rc, seen.get("sp")
    return run, c5_plan, wave_plan


def test_mismatched_type_without_plan_is_refused(env, capsys):
    run, _c5, wave = env
    rc, _ = run("io_cor")
    err = capsys.readouterr().err
    assert rc == 3 and SENTINEL not in err
    assert "REFUSED qwen_kvsys/io_cor" in err and "1080x1278.72" in err and "2160x1278.72" in err and str(wave) in err
    assert "--plan" in err and "--allow-off-outline" in err and "SLOT-OUTLINES.tsv" in err


def test_explicit_plan_proceeds(env, capsys):
    run, c5, _wave = env
    rc, sp = run("io_cor", "--plan", str(c5), "--no-plan-bundle")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err and "off_outline" not in sp["private"]


def test_acknowledged_off_outline_proceeds_with_a_warning(env, capsys):
    run, _c5, _wave = env
    rc, sp = run("io_cor", "--allow-off-outline", "A/B of the REFLOOR outline")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err
    assert "WARN qwen_kvsys/io_cor" in err and "2160x1278.72" in err and "A/B of the REFLOOR outline" in err
    assert sp["private"]["off_outline"]["why"] == "A/B of the REFLOOR outline"


@pytest.mark.parametrize("item", ["pc", "uncounted"])
def test_matching_or_uncounted_type_is_unchanged(env, capsys, item):
    run, _c5, _wave = env
    rc, sp = run(item)
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err and "WARN" not in err and "off_outline" not in sp["private"]


def test_agreed_outline_is_not_refused(env, capsys, tmp_path):
    """the counter's own verdict: an OUTLINE-AGREED row makes the plan's outline count, so the guard lets it through"""
    run, _c5, _wave = env
    (tmp_path / "home" / "coord" / "lanes" / "OUTLINE-AGREED.tsv").write_text("KV\tio_\t1080\t1278.72\tagreed\n")
    rc, _ = run("io_cor")
    assert rc == 2 and SENTINEL in capsys.readouterr().err


def test_off_hub_reads_the_hub_table_through_the_same_loader(tmp_path):
    """not on the hub: the two plan-side files come from the hub and go through routed_tier.load_outlines"""
    calls = []

    def rpy(host, code, args, timeout=0):
        calls.append((host, args))
        return {"files": {"SLOT-OUTLINES.tsv": "KV\tio_cor\t2160\t1278.72\tC5\n", "OUTLINE-AGREED.tsv": None}}
    o = KW.counter_outlines("hubx", rpy)
    assert calls[0][0] == "hubx" and set(calls[0][1]["files"]) == {"SLOT-OUTLINES.tsv", "OUTLINE-AGREED.tsv"}
    assert o == ({("KV", "io_cor"): (2160.0, 1278.72)}, {}, [])
    assert KW.counter_outlines("hubx", lambda *a, **k: {"error": "ssh"}) is None


def test_unreadable_is_warned_not_refused():
    sp = {"kind": "type", "plan": "/p.json", "gen_host": "h"}
    v, why = KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=lambda: None)
    assert v == "UNKNOWN" and "SLOT-OUTLINES.tsv" in why
    v, why = KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh,
                                      outlines_fn=lambda: ({("KV", "io_cor"): (2160.0, 10.0)}, {}, []), plan_outline_fn=lambda: (None, "plan gone"))
    assert v == "UNKNOWN" and "plan gone" in why and "2160x10" in why
    assert KW.private_outline_guard(dict(sp, kind="core"), DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=no_ssh) == ("", "")


def test_bad_table_row_is_unknown_not_a_crash(env, capsys, tmp_path):
    run, _c5, _wave = env
    (tmp_path / "home" / "coord" / "lanes" / "SLOT-OUTLINES.tsv").write_text("KV\tio_cor\t2160um\t1278.72\tC5\n")
    rc, sp = run("io_cor", "--allow-off-outline", "why")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "WARN qwen_kvsys/io_cor: outline check failed (ValueError" in err
    assert sp["private"]["off_outline"]["why"] == "why" and sp["private"]["off_outline"]["verdict"] == "UNKNOWN"


def test_non_hub_ignores_a_local_table_and_reads_the_hub(tmp_path, monkeypatch):
    lanes = tmp_path / "coord" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "SLOT-OUTLINES.tsv").write_text("KV\tio_cor\t1080\t1\tstale\n")
    monkeypatch.setenv("HOME", str(tmp_path))
    o = KW.counter_outlines("not-this-host", lambda *a, **k: {"files": {"SLOT-OUTLINES.tsv": "KV\tio_cor\t2160\t1\tC5\n"}})
    assert o[0] == {("KV", "io_cor"): (2160.0, 1.0)}


def test_plan_read_on_the_gen_host_and_key_fallback(tmp_path):
    """another gen host: its copy is read there (the probe), never a same-path local copy; a key without outline_um falls through"""
    local = tmp_path / "plan.json"
    local.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1, 1]}}}))
    seen = []

    def rpy(host, code, args, timeout=0):
        seen.append((host, args))
        return {"outline_um": [2160, 5]}
    assert KW.plan_outline({"plan": str(local), "gen_host": "other-host"}, "io_cor", rpy) == ((2160.0, 5.0), "")
    assert seen[0][0] == "other-host" and seen[0][1]["plan"] == str(local)
    local.write_text(json.dumps({"partition_types": {"io_cor#core": {"hard_cores": []}, "io_cor": {"outline_um": [1080, 5]}}}))
    assert KW.plan_outline({"plan": str(local), "gen_host": "localhost"}, "io_cor#core", no_ssh) == ((1080.0, 5.0), "")
    import subprocess
    p = subprocess.run([sys.executable, "-I", "-c", KW.PROBE_PLAN_OUTLINE, json.dumps({"plan": str(local), "keys": KW.outline_keys("io_cor#core")})],
                       capture_output=True, text=True, timeout=60)
    assert json.loads(p.stdout.split("AP_JSON ", 1)[1]) == {"outline_um": [1080, 5]}


def test_fork_reads_the_source_copy_of_the_plan(tmp_path):
    """--fork: sp['plan'] points into the tree the fork makes later; the guard reads read_plan (its source copy) and still refuses"""
    src = tmp_path / "src"
    src.mkdir()
    (src / "plan.json").write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1080, 1278.72]}}}))
    sp = {"kind": "type", "plan": str(tmp_path / "fork_not_yet" / "plan.json"), "gen_host": "localhost"}
    outl = lambda: ({("KV", "io_cor"): (2160.0, 1278.72)}, {}, [])  # noqa: E731
    v, why = KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=outl)
    assert v == "UNKNOWN"
    v, why = KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=outl, read_plan=str(src / "plan.json"))
    assert v == "REFUSE" and "1080x1278.72" in why
