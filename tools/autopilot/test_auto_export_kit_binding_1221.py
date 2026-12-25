"""TOOLFIX-E 12-21 (R94 item 25): a signed export archives constraint.sdc, sdc_lint.json, config.mk, kit_env_provenance.json (small, AGIdock record dir) and
kit_plan.json (rtx-only bulk; path, size and sha256 in the MANIFEST).  A missing one is LISTED and never blocks the export (OWNER: export never blocks waves);
OT_EXPORT_KIT_BINDING=1 (read on the hub, substituted into the probe by probe_script) makes it a loud failure.  The files are best effort after the INDEX row."""
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import auto_export as AE  # noqa: E402
from test_auto_export import rec  # noqa: E402

SMALL = ("constraint.sdc", "sdc_lint.json", "config.mk", "kit_env_provenance.json")
BINDING = SMALL + ("kit_plan.json",)
MB = 1 << 20


def put(path, size=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if size is None:
        path.write_text("{}" if path.suffix == ".json" else "x\n")
    else:
        with open(path, "wb") as f:
            f.truncate(size)


def plant(tmp_path, drop=None, keep_kit=True, where_lint="signoff", sizes=None, tier=False, only_in_signoff_dir=()):
    sizes = sizes or {}
    kit = tmp_path / "claude" / "k" / "work"
    base = kit / "base"
    base.mkdir(parents=True)
    odb = base / "6_final.odb"
    odb.write_bytes(b"\0" * (2 << 20))
    sod = tmp_path / "claude" / "k" / "signoff"
    sod.mkdir()
    for name in BINDING:
        if name == drop:
            continue
        put((sod if ((name == "sdc_lint.json" and where_lint == "signoff") or name in only_in_signoff_dir) else kit) / name, sizes.get(name))
    named = kit if keep_kit else tmp_path / "claude" / "gone"                 # the record names a kit directory that no longer exists
    r = rec(odb=str(odb), kit=str(named))
    if tier:
        sha = hashlib.sha256(odb.read_bytes()).hexdigest()
        pg = dict(verdict="PASS", macros_without_supply_pin=0, open_macro_supply_iterms=0)
        r.update(profile="stage1", stage=1, tier="ROUTED", verdict="NOT SIGNED", pg_connectivity=pg)
        r["inputs"]["odb_sha256"] = sha
        r["checks"] = dict(drc=dict(count=0, source="5_2_route.json"), short_scan=dict(verdict="PASS", shorts=0, odb_sha256=sha), pg_connectivity=pg)
    (sod / "signoff.json").write_text(json.dumps(r))
    return kit, sod


def probe(tmp_path, strict=False, via_env=None):
    """the real probe text through probe_script(): strict is the hub's OT_EXPORT_KIT_BINDING (via_env) or the explicit value"""
    script = AE.probe_script(lift={}, strict=None if via_env is not None else strict)
    env = dict(os.environ, HOME=str(tmp_path / "home"))
    env.pop("OT_EXPORT_KIT_BINDING", None)                    # the HOST environment never carries it: only the substituted line counts
    run_env = dict(os.environ)
    if via_env is not None:
        run_env["OT_EXPORT_KIT_BINDING"] = via_env
    if via_env is not None:                                    # read on the hub, as the drain does
        script = AE.probe_script(lift={}, strict=AE.kit_binding_strict(run_env))
    r = subprocess.run([sys.executable, "-I", "-", "scan", json.dumps(dict(hours=1, roots=[str(tmp_path / "claude")]))], input=script,
                       text=True, capture_output=True, env=env, check=True)
    return [json.loads(line) for line in r.stdout.splitlines() if line.startswith("{")][0]


def test_the_small_files_travel_to_agidock_and_the_plan_is_rtx_bulk(tmp_path):
    plant(tmp_path)
    u = probe(tmp_path)
    assert "err" not in u and u["kit_binding_missing"] == [] and u["kit_binding_over_cap"] == []
    files = [tuple(x) for x in u["files"]]
    got = {f for _, f in AE.meta_files(dict(files=files))}
    assert set(SMALL) <= got and "kit_plan.json" not in got                            # the plan never goes to the small AGIdock record
    assert "kit_plan.json" in {f for _, f in files} and AE.is_bulk("kit_plan.json")   # rtx-only bulk
    assert u["kit_plan"]["path"].endswith("work/kit_plan.json") and u["kit_plan"]["size"] == 2


def test_the_probe_names_the_binding_files_it_added_and_not_the_ones_main_already_carried(tmp_path):
    kit, sod = plant(tmp_path)
    r0 = json.loads((sod / "signoff.json").read_text())
    r0["inputs"]["sdc"] = str(kit / "constraint.sdc")                                  # a record file on main (VIEWS-DRC 11-30)
    (sod / "signoff.json").write_text(json.dumps(r0))
    put(sod / "kit_env_provenance.json")                                              # and a sign-off-dir json
    u = probe(tmp_path)
    assert sorted(u["kit_binding_files"]) == ["config.mk", "kit_plan.json"], u["kit_binding_files"]
    assert {"constraint.sdc", "sdc_lint.json", "kit_env_provenance.json"} <= {f for _, f in u["files"]}     # all travel, only the first two are best effort


def test_a_21_mb_kit_plan_is_present_not_missing_in_default_and_strict(tmp_path):
    plant(tmp_path, sizes={"kit_plan.json": 21 * MB})
    for strict in (False, True):
        u = probe(tmp_path, strict=strict)
        assert "err" not in u and u["kit_binding_missing"] == [] and u["kit_plan"]["size"] == 21 * MB
        assert "kit_plan.json" in {f for _, f in u["files"]}


def test_a_small_file_over_the_cap_is_over_cap_not_missing_and_not_shipped(tmp_path):
    plant(tmp_path, sizes={"config.mk": 21 * MB})
    for strict in (False, True):
        u = probe(tmp_path, strict=strict)
        assert u["kit_binding_over_cap"] == ["config.mk"] and u["kit_binding_missing"] == [] and "err" not in u
        assert "config.mk" not in {f for _, f in u["files"]}


@pytest.mark.parametrize("name", BINDING)
def test_strict_mode_a_planted_kit_missing_any_binding_file_fails_loudly(tmp_path, name):
    plant(tmp_path, drop=name)
    u = probe(tmp_path, strict=True)
    assert name in u.get("err", "") and "kit binding files missing" in u["err"] and u["kit_binding_fail"] is True
    assert not u.get("files") and "odb" not in u                      # the strict refusal returns at once: nothing of the unit is built
    assert u["kit_binding_missing"] == [name]


@pytest.mark.parametrize("name", BINDING)
def test_default_lists_the_missing_file_and_does_not_block_the_signed_export(tmp_path, name):
    plant(tmp_path, drop=name)
    u = probe(tmp_path)
    assert "err" not in u and not u.get("kit_binding_fail")
    assert u["kit_binding_missing"] == [name] and u["files"]


def test_strict_never_applies_to_a_routed_tier_export(tmp_path):
    plant(tmp_path, drop="config.mk", tier=True)
    u = probe(tmp_path, strict=True)
    assert u.get("tier") == "ROUTED", u
    assert "err" not in u and u["kit_binding_missing"] == ["config.mk"]


def test_sdc_lint_is_found_in_the_signoff_dir_and_in_the_kit(tmp_path):
    plant(tmp_path)                                                         # sign-off dir only
    assert "sdc_lint.json" in {f for _, f in probe(tmp_path)["files"]}


@pytest.mark.parametrize("name", ["constraint.sdc", "config.mk", "kit_env_provenance.json", "kit_plan.json"])
def test_a_binding_file_that_lives_only_in_the_signoff_dir_is_found(tmp_path, name):
    plant(tmp_path, only_in_signoff_dir=(name,))
    u = probe(tmp_path, strict=True)
    assert "err" not in u and u["kit_binding_missing"] == [] and name in {f for _, f in u["files"]}


def test_sdc_lint_in_the_kit_only(tmp_path):
    plant(tmp_path, where_lint="kit")
    u = probe(tmp_path)
    assert "err" not in u and "sdc_lint.json" in {f for _, f in u["files"]}


def test_strict_mode_a_kit_already_gone_lists_the_files_and_says_kit_gone_once(tmp_path):
    plant(tmp_path, keep_kit=False)
    u = probe(tmp_path, strict=True)
    assert u["kit_binding_missing"] and "config.mk" in u["kit_binding_missing"] and u["kit_gone"].endswith("claude/gone")
    assert "kit binding" not in u.get("err", "")
    L = {}
    first = AE.binding_note(L, dict(u, record="r" * 64), "S81", "e")
    assert first and "kit gone" in first and "missing:" not in first
    assert AE.binding_note(L, dict(u, record="r" * 64), "S81", "e") is None            # once per record, not per attempt


# ---- the strict switch is read on the hub and substituted into the probe (the build hosts never see the drain's environment)
@pytest.mark.parametrize("value,strict", [("1", True), ("true", True), ("TRUE", True), (" True ", True), ("0", False), ("", False), ("yes", False), ("on", False), ("2", False), (None, False)])
def test_hub_env_parse(value, strict):
    env = {} if value is None else {"OT_EXPORT_KIT_BINDING": value}
    assert AE.kit_binding_strict(env) is strict


def test_the_hub_env_reaches_the_probe_through_probe_script(tmp_path, monkeypatch):
    plant(tmp_path, drop="config.mk")
    assert "err" not in probe(tmp_path, via_env="0")
    assert "kit binding files missing" in probe(tmp_path, via_env="1")["err"]
    monkeypatch.setenv("OT_EXPORT_KIT_BINDING", "1")
    assert "KIT_BINDING_STRICT = True" in AE.probe_script(lift={}) and "KIT_BINDING_STRICT = False" not in AE.probe_script(lift={})
    monkeypatch.delenv("OT_EXPORT_KIT_BINDING")
    assert "KIT_BINDING_STRICT = False" in AE.probe_script(lift={})


# ---- the drain: a runtime log line, the strict failure is named for scan units, evidence mode is not closed for good
def test_the_listed_unit_gets_one_runtime_log_line(monkeypatch):
    said = []
    monkeypatch.setattr(AE, "say", lambda *a: said.append(" ".join(map(str, a))))
    L = {}
    u = dict(record="a" * 64, kit_binding_missing=["config.mk"], kit_binding_over_cap=["constraint.sdc"])
    assert AE.log_binding_note(L, u, "S81", "e1") and len(said) == 1 and said[0].startswith("KIT-BINDING S81/e1")
    assert AE.log_binding_note(L, u, "S81", "e1") is None and len(said) == 1            # once per record, not per attempt
    L = {}
    line = AE.binding_note(L, u, "S81", "e1")
    assert line.startswith("KIT-BINDING S81/e1") and "config.mk" in line and "constraint.sdc" in line and "not blocked" in line
    assert AE.binding_note(L, u, "S81", "e1") is None
    assert AE.binding_note({}, dict(record="b" * 64), "S81", "e1") is None             # nothing missing: no line


@pytest.mark.parametrize("via", ["scan", "counted", "stage1"])
def test_a_strict_failure_is_logged_for_scan_and_counted_units(via):
    u = dict(via=via, host="epyc8", signoff="/s/signoff.json", record="c" * 64, die="S81", element="e", err="kit binding files missing (x): config.mk",
             kit_binding_missing=["config.mk"], kit_binding_fail=True)
    L = {}
    line = AE.skip_note(L, u)
    assert line == "KIT-BINDING %s epyc8:/s/signoff.json skipped (strict, OT_EXPORT_KIT_BINDING): kit binding files missing (x): config.mk" % via     # host and path, not "-/-"
    assert AE.skip_note(L, u) is None                                          # once per record, not on every tick of the 72 h window
    assert AE.skip_note({}, dict(u, kit_binding_fail=False)) is None            # an ordinary scan / counted skip stays silent


def test_the_kit_binding_ledger_is_bounded():
    now = 10.0 * AE.LANE_HOLD_SAY_S
    L = {"kit_binding_said": {"expired": now - AE.LANE_HOLD_SAY_S - 1, "fresh": now - 5}}
    assert AE.said_once(L, "new", now) is True
    assert set(L["kit_binding_said"]) == {"fresh", "new"}                               # the expired entry is gone, the fresh one stays
    assert AE.said_once(L, "fresh", now) is False and AE.said_once(L, "new", now) is False
    assert AE.said_once(L, "expired", now) is True                                      # after expiry the record may be named again


def test_a_strict_refusal_does_not_close_the_evidence_backfill_for_good(tmp_path, monkeypatch):
    monkeypatch.setattr(AE, "STATE", str(tmp_path))
    monkeypatch.setattr(AE, "say", lambda *a: None)
    ev = dict(err="kit binding files missing (x): config.mk", kit_binding_fail=True, files=[])
    monkeypatch.setattr(AE, "probe", lambda host, mode, arg, timeout=0: [ev])
    L = dict(units={"k": dict(state="done", host="epyc8", signoff="/s/signoff.json", die="S81", unit="u")})
    AE.evidence_backfill(L)
    assert "ev_none" not in L["units"]["k"]                                          # retried on the next drain
    monkeypatch.setattr(AE, "probe", lambda host, mode, arg, timeout=0: [dict(err="no kit", files=[])])
    AE.evidence_backfill(L)
    assert L["units"]["k"]["ev_none"] == "no kit"                                    # a plain "nothing to copy" still closes it


# ---- the pull: binding files are best effort, whatever happened to the live kit
def test_edited_or_removed_binding_files_never_fail_the_pull_verification(tmp_path):
    check = tmp_path / "part"
    check.mkdir()
    (check / "signoff.json").write_text("{}")
    shas = {"signoff.json": hashlib.sha256(b"{}").hexdigest(), "6_final.odb": "a" * 64, **{n: "b" * 64 for n in BINDING}}
    bulk = {str(tmp_path): ["6_final.odb"] + list(BINDING)}
    assert AE.sha_mismatches(shas, bulk, str(check)) == []                       # removed: not there at all
    for n in BINDING:
        (check / n).write_text("edited")
    assert AE.sha_mismatches(shas, bulk, str(check)) == []                       # edited since the hub hashed them
    (check / "signoff.json").write_text("changed")
    assert AE.sha_mismatches(shas, bulk, str(check)) == ["signoff.json"]         # a core file of the record still counts


def test_unreadable_binding_files_are_dropped_and_listed_but_a_core_file_still_stops_the_unit():
    u = dict(files=[("/k", "6_final.odb"), ("/k", "signoff.json"), ("/k", "config.mk"), ("/k", "kit_plan.json")], kit_binding_missing=["sdc_lint.json"],
             kit_binding_files=["config.mk", "kit_plan.json"])
    hs = {"/k/6_final.odb": ["a", 1], "/k/signoff.json": ["b", 1], "/k/config.mk": [None, "Permission denied"], "/k/kit_plan.json": [None, "No such file"]}
    dropped = AE.drop_unreadable_binding(u, hs)
    assert [f for _, f in dropped] == ["config.mk", "kit_plan.json"]
    assert u["files"] == [("/k", "6_final.odb"), ("/k", "signoff.json")] and u["kit_binding_missing"] == ["config.mk", "kit_plan.json", "sdc_lint.json"]
    assert AE.unreadable(u["files"], hs) == ""                                       # the unit goes on
    already = dict(files=[("/k", "constraint.sdc")], kit_binding_files=[])                  # a record file on main (inputs.sdc): never dropped, still stops the unit
    assert AE.drop_unreadable_binding(already, {"/k/constraint.sdc": [None, "gone"]}) == [] and AE.unreadable(already["files"], {"/k/constraint.sdc": [None, "gone"]})
    core = dict(files=[("/k", "signoff.json")])
    assert AE.drop_unreadable_binding(core, {"/k/signoff.json": [None, "gone"]}) == [] and AE.unreadable(core["files"], {"/k/signoff.json": [None, "gone"]})


def test_the_export_path_calls_the_logging_helper():
    """the call site sits inside the drain's nested export function: its presence is checked on the syntax tree, the helper itself at runtime above"""
    import ast
    calls = [n for n in ast.walk(ast.parse(Path(AE.__file__).read_text())) if isinstance(n, ast.Call) and getattr(n.func, "id", "") == "log_binding_note"]
    assert len(calls) == 1 and [getattr(a, "id", None) for a in calls[0].args] == ["L", "u", "die", "el"]       # the unit and its names, not an empty stand-in
