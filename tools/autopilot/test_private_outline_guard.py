"""PLAN-RECONCILE 12-15: private-spec without --plan refuses a type whose wave-plan outline is not the counter's outline
(lanes/SLOT-OUTLINES.tsv, read by routed_tier.load_outlines); an explicit --plan, --allow-off-outline WHY, or a same-outline type proceed.
Every run records private.outline_check.  Host identity is the fleet alias (ot_hub.is_local), never the kernel hostname."""
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit_wave as KW  # noqa: E402

DIE = "qwen_kvsys"
SENTINEL = "SENTINEL: past the outline guard"
GOOD = "# die unit w h plan\nKV\tio_cor\t2160\t1278.72\tC5\nKV\tpc\t1080\t1278.72\tC5\n"


def ssh_fail(*a, **k):
    return {"error": "probe rc 255: ssh: connect to host: Connection timed out"}


def no_ssh(*a, **k):
    raise AssertionError("no ssh expected")


@pytest.fixture
def env(tmp_path, monkeypatch):
    """the hub is 'intel2' by fleet alias (OT_HUB_NAME, OT_HOST_ALIAS; the kernel hostname is something else), its ~/coord/lanes holds
    the counter's table (KV io_cor 2160 wide, pc 1080 wide); the wave plan gives io_cor 1080 wide.  rpy fails like a host with no ssh."""
    home = tmp_path / "home"
    lanes = home / "coord" / "lanes"
    lanes.mkdir(parents=True)
    (lanes / "SLOT-OUTLINES.tsv").write_text(GOOD)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    monkeypatch.setenv("OT_HOST_ALIAS", "intel2")
    wave_plan = tmp_path / "wave_plan.json"
    wave_plan.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1080, 1278.72]}, "pc": {"outline_um": [1080, 1278.72]},
                                                         "uncounted": {"outline_um": [5, 5]}}}))
    c5_plan = tmp_path / "c5_plan.json"
    c5_plan.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [2160, 1278.72]}}}))
    other_plan = tmp_path / "other_plan.json"
    other_plan.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [999, 1278.72]}}}))
    st = {"gen_host": "intel2", "rpy": ssh_fail, "hub": "intel2", "seen": {}}

    def fake_private_spec(cfg_, die, item, hub, plan=None, **k):        # the wave spec of the item: plan = --plan or the wave plan
        sp = {"die": die, "item": item, "kind": k.get("kind") or "type", "plan": plan or str(wave_plan), "gen_host": st["gen_host"],
              "src": "/t", "private": {"wave_plan": str(wave_plan)}}
        st["seen"]["sp"] = sp
        return sp

    monkeypatch.setattr(KW, "private_spec", fake_private_spec)
    monkeypatch.setattr(KW, "OT_RUN", "false")
    monkeypatch.setattr(KW, "tree_tools_refusal", lambda sp, plan, exempt: SENTINEL)     # stop right after the guard: rc 2 + SENTINEL
    import autopilot as AP
    monkeypatch.setattr(AP, "rpy", lambda *a, **k: st["rpy"](*a, **k))

    def run(*extra):
        st["seen"].clear()
        cfg = tmp_path / "kit_wave.json"
        cfg.write_text(json.dumps({"dies": {DIE: {"plan": str(wave_plan), "gen_host": st["gen_host"], "event": "e"}}}))
        rc = KW.main(["private-spec", DIE, *extra, "--config", str(cfg), "--hub", st["hub"], "--host", st["gen_host"], "--lane", "T",
                      "--out", str(tmp_path / "out")])
        return rc, st["seen"].get("sp")
    return {"run": run, "c5": c5_plan, "wave": wave_plan, "other": other_plan, "st": st, "home": home, "lanes": lanes}


def check(sp):
    return sp["private"]["outline_check"]


# ---------------------------------------------------------------- the four asked cases (on the hub, by fleet alias)
def test_mismatched_type_without_plan_is_refused(env, capsys):
    rc, sp = env["run"]("io_cor")
    err = capsys.readouterr().err
    assert rc == 3 and SENTINEL not in err
    assert "REFUSED qwen_kvsys/io_cor" in err and "1080x1278.72" in err and "2160x1278.72" in err and str(env["wave"]) in err
    assert "--plan" in err and "--allow-off-outline" in err and "SLOT-OUTLINES.tsv" in err
    assert check(sp)["verdict"] == "REFUSE" and check(sp)["counted"] == [2160, 1278.72] and check(sp)["plan_outline"] == [1080, 1278.72]


def test_explicit_plan_proceeds(env, capsys):
    rc, sp = env["run"]("io_cor", "--plan", str(env["c5"]), "--no-plan-bundle")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err and "WARN" not in err
    assert check(sp)["verdict"] == "" and check(sp)["plan_given"] is True


def test_acknowledged_off_outline_proceeds_with_a_warning(env, capsys):
    rc, sp = env["run"]("io_cor", "--allow-off-outline", "A/B of the REFLOOR outline")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err
    assert "WARN qwen_kvsys/io_cor" in err and "2160x1278.72" in err and "A/B of the REFLOOR outline" in err
    assert check(sp)["verdict"] == "ACK" and check(sp)["off_outline_why"] == "A/B of the REFLOOR outline"


@pytest.mark.parametrize("item", ["pc", "uncounted"])
def test_matching_or_uncounted_type_is_unchanged_and_recorded(env, capsys, item):
    rc, sp = env["run"](item)
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "REFUSED" not in err and "WARN" not in err
    assert check(sp)["verdict"] == "" and "coord/lanes" in check(sp)["table"]


def test_agreed_outline_is_not_refused(env, capsys):
    """the counter's own verdict: an OUTLINE-AGREED row makes the plan's outline count, so the guard lets it through"""
    (env["lanes"] / "OUTLINE-AGREED.tsv").write_text("KV\tio_\t1080\t1278.72\tagreed\n")
    rc, _ = env["run"]("io_cor")
    assert rc == 2 and SENTINEL in capsys.readouterr().err


# ---------------------------------------------------------------- COORD review 1: fleet alias, not the kernel hostname
def test_hub_alias_reads_the_local_table_without_ssh(env, capsys):
    """the kernel hostname is not 'intel2'; ot_hub.is_local with the alias says local: the hub's own table, no ssh, refused"""
    env["st"]["rpy"] = no_ssh
    rc, sp = env["run"]("io_cor")
    assert rc == 3 and check(sp)["table"].startswith("intel2:")


def test_build_host_never_reads_its_own_coord_copy(env, monkeypatch):
    """on a build host (alias epyc9) a stale ~/coord/lanes copy is ignored: the hub's table is fetched"""
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc9")
    (env["lanes"] / "SLOT-OUTLINES.tsv").write_text("KV\tio_cor\t1080\t1278.72\tstale\n")
    calls = []

    def rpy(host, code, args, timeout=0):
        calls.append(host)
        return {"files": {"SLOT-OUTLINES.tsv": GOOD, "OUTLINE-AGREED.tsv": None}}
    outlines, _t, src = KW.counter_outlines("intel2", rpy)
    assert calls == ["intel2"] and outlines[0][("KV", "io_cor")] == (2160.0, 1278.72) and src == "intel2:~/coord/lanes"


# ---------------------------------------------------------------- COORD review 2: intel3 / epyc14 (no outward ssh)
def _no_ssh_host(env, monkeypatch, age_s=0):
    monkeypatch.setenv("OT_HOST_ALIAS", "intel3")
    env["st"].update(gen_host="intel3", rpy=ssh_fail)
    pushed = env["home"] / ".local" / "share" / "ot-wave" / "lanes"
    pushed.mkdir(parents=True)
    (pushed / "SLOT-OUTLINES.tsv").write_text(GOOD)
    t = time.time() - age_s
    os.utime(pushed / "SLOT-OUTLINES.tsv", (t, t))


def test_no_ssh_host_uses_the_pushed_table_and_reads_the_plan_locally(env, monkeypatch, capsys):
    _no_ssh_host(env, monkeypatch)
    rc, sp = env["run"]("io_cor")
    err = capsys.readouterr().err
    assert rc == 3 and "REFUSED" in err and "pushed copy" in check(sp)["table"]


def test_no_ssh_host_with_a_stale_push_is_unknown_loud_and_recorded(env, monkeypatch, capsys):
    _no_ssh_host(env, monkeypatch, age_s=KW.PUSHED_CFG_MAX_S + 60)
    rc, sp = env["run"]("io_cor")
    err = capsys.readouterr().err
    assert rc == 2 and "WARN qwen_kvsys/io_cor" in err and "stale" in err and "Connection timed out" in err
    assert check(sp)["verdict"] == "UNKNOWN"


def test_push_script_copies_the_outline_files(tmp_path):
    """ot-push-wave-config sends kit_wave.json and the two outline files; a file gone on the hub is removed on the host"""
    home = tmp_path / "hub"
    coord = home / "coord"
    (coord / "autopilot").mkdir(parents=True)
    (coord / "autopilot" / "kit_wave.json").write_text("{}")
    subprocess.run(["git", "init", "-q", str(coord)], check=True)
    subprocess.run(["git", "-C", str(coord), "add", "autopilot/kit_wave.json"], check=True)
    subprocess.run(["git", "-C", str(coord), "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c"], check=True)
    (coord / "lanes").mkdir()
    (coord / "lanes" / "SLOT-OUTLINES.tsv").write_text(GOOD)
    host = tmp_path / "hosthome"
    stale = host / ".local" / "share" / "ot-wave" / "lanes"
    stale.mkdir(parents=True)
    (stale / "OUTLINE-AGREED.tsv").write_text("old\n")
    bin_ = tmp_path / "bin"
    bin_.mkdir()
    (bin_ / "ssh").write_text(f'#!/bin/bash\nwhile [ "${{1#-}}" != "$1" ]; do case "$1" in -o) shift 2;; *) shift;; esac; done\n'
                              f'shift\nHOME={host} exec bash -c "$*"\n')
    (bin_ / "ssh").chmod(0o755)
    script = Path(__file__).resolve().parents[1] / "fleet" / "ot-push-wave-config"
    p = subprocess.run(["bash", str(script)], env=dict(os.environ, HOME=str(home), PATH=f"{bin_}:{os.environ['PATH']}", OT_PUSH_CFG_HOSTS="h1"),
                       capture_output=True, text=True, timeout=60)
    assert p.returncode == 0, p.stdout + p.stderr
    assert (stale / "SLOT-OUTLINES.tsv").read_text() == GOOD and not (stale / "OUTLINE-AGREED.tsv").exists()
    assert (host / ".local" / "share" / "ot-wave" / "kit_wave.json").read_text().strip() == "{}"


# ---------------------------------------------------------------- COORD review 3: a table that cannot answer is loud, never a silent pass
@pytest.mark.parametrize("table", ["", "# die unit w h plan\n", "KV io_cor 2160 1278.72 C5\n", "kv\tio_cor\t2160\t1278.72\tC5\n",
                                   "KV\tio_cor \t2160\t1278.72\tC5\n", "KV\tio_cor\t2160\n", "S81\tleaf\t10\t10\tp\n"])
def test_degenerate_table_is_unknown_and_loud(env, capsys, table):
    (env["lanes"] / "SLOT-OUTLINES.tsv").write_text(table)
    rc, sp = env["run"]("io_cor")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "WARN qwen_kvsys/io_cor" in err and check(sp)["verdict"] == "UNKNOWN"


def test_degenerate_remote_table_is_unknown(env, monkeypatch, capsys):
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc9")
    env["st"]["rpy"] = lambda *a, **k: {"files": {"SLOT-OUTLINES.tsv": "# die unit w h plan\n"}}
    rc, sp = env["run"]("io_cor")
    assert rc == 2 and "no outline rows" in capsys.readouterr().err and check(sp)["verdict"] == "UNKNOWN"


def test_bad_number_is_unknown_not_a_crash(env, capsys):
    (env["lanes"] / "SLOT-OUTLINES.tsv").write_text("KV\tio_cor\t2160um\t1278.72\tC5\n")
    rc, sp = env["run"]("io_cor", "--allow-off-outline", "why")
    err = capsys.readouterr().err
    assert rc == 2 and "WARN qwen_kvsys/io_cor: outline check failed (ValueError" in err
    assert check(sp)["verdict"] == "UNKNOWN" and check(sp)["off_outline_why"] == "why"


# ---------------------------------------------------------------- COORD review 4: a broken tools tree is not "not checkable"
def test_import_error_raises():
    def broken():
        raise ImportError("No module named 'record_meta'")
    with pytest.raises(ImportError):
        KW.private_outline_guard({"kind": "type", "plan": "/p"}, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=broken)


# ---------------------------------------------------------------- COORD review 5
def test_plan_equal_to_the_wave_plan_is_no_explicit_choice(env, capsys):
    rc, sp = env["run"]("io_cor", "--plan", str(env["wave"]), "--no-plan-bundle")
    assert rc == 3 and "REFUSED" in capsys.readouterr().err and check(sp)["plan_given"] is False


def test_explicit_other_mismatching_plan_warns(env, capsys):
    rc, sp = env["run"]("io_cor", "--plan", str(env["other"]), "--no-plan-bundle")
    err = capsys.readouterr().err
    assert rc == 2 and SENTINEL in err and "WARN qwen_kvsys/io_cor" in err and "999x1278.72" in err and check(sp)["verdict"] == "PLAN"


@pytest.mark.parametrize("why", ["", " "])
def test_blank_acknowledgement_is_refused(env, capsys, why):
    rc, _ = env["run"]("io_cor", "--allow-off-outline", why)
    assert rc == 2 and "needs a reason" in capsys.readouterr().err


# ---------------------------------------------------------------- earlier review: fork, plan host, key fallback, tolerance
def test_fork_reads_the_source_copy_of_the_plan(tmp_path, monkeypatch):
    """--fork: sp['plan'] points into the tree the fork makes later; the guard reads read_plan (its source copy) and still refuses"""
    monkeypatch.delenv("OT_HOST_ALIAS", raising=False)
    src = tmp_path / "src"
    src.mkdir()
    (src / "plan.json").write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1080, 1278.72]}}}))
    sp = {"kind": "type", "plan": str(tmp_path / "fork_not_yet" / "plan.json"), "gen_host": "localhost"}
    outl = lambda: (({("KV", "io_cor"): (2160.0, 1278.72)}, {}, []), GOOD, "t")  # noqa: E731
    assert KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=outl)["verdict"] == "UNKNOWN"
    r = KW.private_outline_guard(sp, DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=outl, read_plan=str(src / "plan.json"))
    assert r["verdict"] == "REFUSE" and "1080x1278.72" in r["why"]


def test_plan_read_on_the_gen_host_and_key_fallback(tmp_path, monkeypatch):
    """another gen host: its copy is read there (the probe), never a same-path local copy; a key without outline_um falls through"""
    monkeypatch.setenv("OT_HOST_ALIAS", "epyc9")
    monkeypatch.setenv("OT_HUB_NAME", "intel2")
    local = tmp_path / "plan.json"
    local.write_text(json.dumps({"partition_types": {"io_cor": {"outline_um": [1, 1]}}}))
    seen = []

    def rpy(host, code, args, timeout=0):
        seen.append((host, args))
        return {"outline_um": [2160, 5]}
    assert KW.plan_outline({"plan": str(local), "gen_host": "epyc10"}, "io_cor", rpy) == ((2160.0, 5.0), "")
    assert seen[0][0] == "epyc10" and seen[0][1]["plan"] == str(local)
    local.write_text(json.dumps({"partition_types": {"io_cor#core": {"hard_cores": []}, "io_cor": {"outline_um": [1080, 5]}}}))
    assert KW.plan_outline({"plan": str(local), "gen_host": "epyc9"}, "io_cor#core", no_ssh) == ((1080.0, 5.0), "")
    p = subprocess.run([sys.executable, "-I", "-c", KW.PROBE_PLAN_OUTLINE, json.dumps({"plan": str(local), "keys": KW.outline_keys("io_cor#core")})],
                       capture_output=True, text=True, timeout=60)
    assert json.loads(p.stdout.split("AP_JSON ", 1)[1]) == {"outline_um": [1080, 5]}


def test_swap_tolerance_and_core_kind():
    o = lambda: (({("KV", "io_cor"): (2160.0, 1278.72)}, {}, []), GOOD, "t")  # noqa: E731
    sp = {"kind": "type", "plan": "/p", "gen_host": "h"}

    def g(wh, **k):
        return KW.private_outline_guard(dict(sp, **k), DIE, "io_cor", False, "", "hub", no_ssh, outlines_fn=o, plan_outline_fn=lambda: (wh, ""))["verdict"]
    assert g((1278.72, 2160.0)) == "REFUSE"
    assert g((2160.009, 1278.72)) == "" and g((2160.011, 1278.72)) == "REFUSE"
    assert g((1080.0, 1.0), kind="core") == ""
