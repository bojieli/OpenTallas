"""STAGE1-PROFILE: the stage-1 record (signoff.py stage1) passes the exporter's tier ROUTED predicate and is spooled; run_kit.sh stage switch."""
import json
import subprocess
import sys
from pathlib import Path

import gen_phys
import signoff

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "autopilot"))
SHA = "ab" * 32


def _disc(tmp_path, drc=7):
    base = tmp_path / "run" / "results" / "asap7" / "d" / "base"
    base.mkdir(parents=True)
    (base / "6_final.odb").write_bytes(b"odb")
    m = tmp_path / "5_2_route.json"
    m.write_text(json.dumps({"detailedroute__route__drc_errors": drc}))
    return dict(base=str(base), odb=str(base / "6_final.odb"), kit=str(tmp_path), design="d", metrics={"5_2_route.json": str(m)}, record=None)


def _scan(shorts=0, verdict="PASS"):
    return lambda disc, out, image, docker: dict(verdict=verdict, shorts=shorts, odb_sha256=SHA, shapes=10)


def _pg(verdict="PASS"):
    return lambda disc, out, image, docker: dict(verdict=verdict, macros_without_supply_pin=0, open_macro_supply_iterms=0)


def test_routed_record_passes_export_predicate_and_is_never_signed(tmp_path):
    import auto_export
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "stage1", scan=_scan(), pg=_pg())
    assert rec["tier"] == "ROUTED" and rec["verdict"] == "NOT SIGNED" and rec["profile"] == "stage1"
    assert rec["checks"]["drc"] == dict(count=7, source="5_2_route.json", verdict="INFO")      # DRC open still exports as ROUTED
    assert rec["inputs"]["odb_sha256"] == SHA
    stored = json.loads((tmp_path / "stage1" / "signoff.json").read_text())
    assert auto_export.routed_tier_pass(stored) is True
    assert not auto_export.r_minimal_pass(stored) and not auto_export.metadata_only_pass(stored)


def test_shorts_or_unpowered_is_not_routed(tmp_path):
    import auto_export
    a = signoff.stage1_record(_disc(tmp_path), tmp_path / "a", scan=_scan(3, "FAIL"), pg=_pg())
    b = signoff.stage1_record(_disc(tmp_path / "x"), tmp_path / "b", scan=_scan(), pg=_pg("NOT RUN"))
    assert a["tier"] == b["tier"] == "NOT-ROUTED"
    assert any(r.startswith("short_scan:") for r in a["reasons"]) and any(r.startswith("pg_connectivity:") for r in b["reasons"])
    assert not auto_export.routed_tier_pass(a) and not auto_export.routed_tier_pass(b)


def test_backfill_carries_prior_drc_when_metrics_are_gone(tmp_path):
    d = _disc(tmp_path)
    d["metrics"] = {}
    prior = dict(name="t1", checks=dict(drc=dict(count=0, source="5_2_route.json")))
    rec = signoff.stage1_record(d, tmp_path / "s", prior=prior, scan=_scan(), pg=_pg())
    assert rec["tier"] == "ROUTED" and rec["name"] == "t1" and rec["checks"]["drc"]["count"] == 0
    assert signoff.stage1_record(d, tmp_path / "s2", scan=_scan(), pg=_pg())["tier"] == "NOT-ROUTED"      # no DRC count anywhere


def test_spool_takes_stage1_routed_only(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_AUTO_EXPORT_SPOOL", str(tmp_path / "spool"))
    monkeypatch.delenv("OT_AUTO_EXPORT", raising=False)
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "stage1", scan=_scan(), pg=_pg())
    p = signoff.auto_export_enqueue(tmp_path / "stage1" / "signoff.json", rec)
    assert p and json.loads(Path(p).read_text())["signoff"].endswith("stage1/signoff.json")
    bad = dict(rec, tier="NOT-ROUTED")
    assert signoff.auto_export_enqueue(tmp_path / "stage1" / "signoff.json", bad) is None


def test_run_kit_stage_switch():
    rk = gen_phys.RUN_KIT
    assert subprocess.run(["bash", "-n"], input=rk, capture_output=True, text=True).returncode == 0
    assert 'S1=1; ST=$(head -1 "$K/stage" 2>/dev/null); ST=${OT_STAGE:-${ST:-1}}; case "$ST" in 2|3) S1=;; esac' in rk
    assert '-e OT_S1="$S1"' in rk and "$M grt SKIP_INCREMENTAL_REPAIR=1" in rk.replace("\\", "")
    # 7f2bd66e910 (early record beside the abstract steps) split the old one-liner; the record block itself is run below
    assert '"$K/signoff.py" stage1 --run-dir "$K/run" --kit "$K" --out "$S1O"' in rk and '  if [ -n "$S1" ]; then S1O=\n' in rk
    flat = rk.replace("\\", "")
    for step in ("/work/hold_gate.tcl", "/work/pregrt_ff_hold.tcl", "legacy_gate.py /work grt", "python3 -I /work/merged_gds_drc.py kit", "bash /work/lec_async.sh wait",
                 "print-OT_HOLD_FF_MARGIN"):
        lines = flat.splitlines()
        i = next(n for n, x in enumerate(lines) if step in x)
        assert any('[ -z "$OT_S1" ]' in x for x in lines[max(0, i - 8):i + 1]), step


def _switch(env_stage, kit_stage, tmp_path):
    k = tmp_path / "k"
    k.mkdir(exist_ok=True)
    if kit_stage:
        (k / "stage").write_text(kit_stage + "\n")
    elif (k / "stage").exists():
        (k / "stage").unlink()
    line = next(x for x in gen_phys.RUN_KIT.splitlines() if x.startswith("S1=1; ST="))
    env = {"PATH": "/usr/bin:/bin", "K": str(k)}
    if env_stage:
        env["OT_STAGE"] = env_stage
    return subprocess.run(["bash", "-c", line + '; echo "[$S1]"'], env=env, capture_output=True, text=True).stdout.strip()


def test_stage_switch_default_is_stage1(tmp_path):
    assert _switch(None, None, tmp_path) == "[1]"
    assert _switch(None, "1", tmp_path) == "[1]"
    assert _switch(None, "2", tmp_path) == "[]"
    assert _switch("2", None, tmp_path) == "[]"
    assert _switch("1", "2", tmp_path) == "[1]"        # env wins
    assert _switch("junk", None, tmp_path) == "[1]"


def test_env_provenance_and_triage_never_stop_stage1(tmp_path):
    rk = gen_phys.RUN_KIT
    lines = [x for x in rk.splitlines() if "if [ $EPR = 14 ]" in x]
    assert len(lines) == 2 and all("STAGE1-ADVISORY ENV-PROVENANCE" in x and "2|3) echo \"FAIL_PREFLOOR" in x for x in lines)
    k = tmp_path / "k"
    k.mkdir()
    def go(stage):
        env = {"PATH": "/usr/bin:/bin", "K": str(k), "EPR": "14", "EPV": "ENV-PROVENANCE FAIL: OT_X changed"}
        if stage:
            env["OT_STAGE"] = stage
        return subprocess.run(["bash", "-c", lines[0].strip() + "; echo WENT-ON"], env=env, capture_output=True, text=True)
    r = go(None)
    assert r.returncode == 0 and "WENT-ON" in r.stdout and "STAGE1-ADVISORY ENV-PROVENANCE" in r.stderr and not (k / "FAIL_PREFLOOR").exists()
    r = go("2")
    assert r.returncode == 14 and (k / "FAIL_PREFLOOR").exists()
    flat = rk.replace("\\", "")
    for step in ("SETUP_TRIAGE pre-route setup estimate", "/work/hop_census.py", "/work/postplace_setup_stop.py --log"):
        ls = flat.splitlines()
        i = next(n for n, x in enumerate(ls) if step in x)
        blk = "\n".join(ls[max(0, i - 12):i + 1])
        assert '[ -z "$OT_S1" ]' in blk or '[ -n "$HM" ]' in blk, step       # the triage runs only with a hold margin, which stage 1 never sets


def _record_block(tmp_path, early):
    """run the post-route stage-1 record block of RUN_KIT with a stub signoff.py; -> (kit, calls, S1O)"""
    k = tmp_path / "k"
    (k / "run").mkdir(parents=True, exist_ok=True)
    (k / "signoff.py").write_text("import sys, pathlib\n"
                                  "o = pathlib.Path(sys.argv[sys.argv.index('--out') + 1]); o.mkdir(parents=True, exist_ok=True)\n"
                                  "(o / 'signoff.json').write_text('{}')\n"
                                  "open(pathlib.Path(__file__).parent / 'calls', 'a').write(str(o) + '\\n')\n")
    rk = gen_phys.RUN_KIT
    a = rk.index('  if [ -n "$S1" ]; then S1O=\n')
    block = rk[a:rk.index("    grep -E '^STAGE1", a)] + '    echo "S1O=$S1O"\n  fi\n'
    pre = 'K=%s; IMAGE=x; S1=1; S1BG=\n' % k
    if early:
        (k / "early").mkdir(exist_ok=True)
        (k / "early" / "signoff.json").write_text("{}")
        pre += 'touch "$K/route_done"; echo "$K/early" > "$K/stage1.early"; true & S1BG=$!\n'
    r = subprocess.run(["bash", "-c", pre + block], capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    calls = (k / "calls").read_text().split() if (k / "calls").exists() else []
    return k, calls, r.stdout.split("S1O=")[1].strip()


def test_stage1_record_is_written_once_and_never_overwritten(tmp_path):
    k, calls, out = _record_block(tmp_path / "a", early=False)
    assert calls == [str(k / "stage1")] and out == str(k / "stage1")
    k, calls, out = _record_block(tmp_path / "a", early=False)             # a record exists: a new directory, the old one kept
    assert len(calls) == 2 and out.startswith(str(k / "stage1_")) and (k / "stage1" / "signoff.json").is_file()
    k, calls, out = _record_block(tmp_path / "b", early=True)              # the early writer's record is used, not rewritten
    assert calls == [] and out == str(k / "early")


# TOOLFIX-A 12-21: PASS-WITH-DIE-OBLIGATION bound to the record's database sha is ROUTED (as routed_tier_pass), unbound is not, never retried
def _pg_die(bound=True, odb=SHA):
    ev = dict(file="/kit/o.json", sha256="d" * 64,
              content=dict(schema="opentallas.pg_die_obligation.v1", die_plan_sha256="e" * 64, record_odb_sha256=SHA)) if bound else None
    def f(disc, out, image, docker):
        p = dict(verdict="PASS-WITH-DIE-OBLIGATION", macros_without_supply_pin=0, open_macro_supply_iterms=0, odb_sha256=odb)
        if ev:
            p["die_obligation_evidence"] = ev
        return p
    return f


def test_die_obligation_bound_is_routed_and_matches_export_predicate(tmp_path):
    import auto_export
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "s", scan=_scan(), pg=_pg_die())
    assert rec["tier"] == "ROUTED"
    assert auto_export.routed_tier_pass(json.loads((tmp_path / "s" / "signoff.json").read_text())) is True


def test_die_obligation_unbound_is_not_routed(tmp_path):
    a = signoff.stage1_record(_disc(tmp_path), tmp_path / "a", scan=_scan(), pg=_pg_die(bound=False))
    b = signoff.stage1_record(_disc(tmp_path / "x"), tmp_path / "b", scan=_scan(), pg=_pg_die(odb="0" * 64))
    assert a["tier"] == b["tier"] == "NOT-ROUTED"
    assert any(r.startswith("pg_connectivity:") for r in a["reasons"] + b["reasons"])


def test_no_retry_on_measured_die_obligation_verdict():
    ss = dict(verdict="PASS")
    assert signoff.stage1_scan_died(dict(checks=dict(short_scan=ss, pg_connectivity=dict(verdict="PASS-WITH-DIE-OBLIGATION")))) is False
    assert signoff.stage1_scan_died(dict(checks=dict(short_scan=ss, pg_connectivity=dict(verdict="NOT RUN")))) is True
    assert signoff.stage1_scan_died(dict(checks=dict(short_scan=dict(verdict="NOT RUN"), pg_connectivity=dict(verdict="PASS")))) is True


def test_standalone_bundle_stage1_die_binding(tmp_path):
    """Use run_kit's isolated Python layout, without any adjacent repository."""
    kit = tmp_path / "kit"
    signoff.copy_signoff_bundle(kit)
    disc = _disc(kit)
    code = """
import json, os, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import signoff
assert Path(signoff.__file__).parent == Path(sys.argv[1])
disc, ss, pg = json.loads(sys.argv[2])
os.environ["OT_STAGE1_DRC_TRUTH"] = "0"
rec = signoff.stage1_record(disc, Path(sys.argv[1]) / "out", docker="/bin/false",
                             scan=lambda *args: ss, pg=lambda *args: pg)
assert rec["verdict"] == "NOT SIGNED"
assert rec["tier"] == sys.argv[3], rec["reasons"]
assert not signoff.stage1_scan_died(rec)
"""
    def isolated(pg, tier):
        payload = json.dumps([disc, _scan()(None, None, None, None), pg])
        result = subprocess.run([sys.executable, "-IB", "-c", code, str(kit), payload, tier],
                                cwd=kit, capture_output=True, text=True, timeout=30)
        assert result.returncode == 0, result.stderr

    proof = _pg_die()(None, None, None, None)
    isolated(proof, "ROUTED")
    isolated(dict(proof, odb_sha256="0" * 64), "NOT-ROUTED")
    mixed = dict(proof, finding_verdict="PASS-WITH-BLOCK-RAIL-OBLIGATION",
                 block_rail_obligation=dict(accepted=1, rejected=0))
    isolated(mixed, "NOT-ROUTED")
    isolated(dict(mixed, odb_sha256="0" * 64, die_obligation_evidence=None), "NOT-ROUTED")
    # An older standalone bundle must fail closed on this verdict.
    (kit / "routed_tier_check.py").unlink()
    isolated(proof, "NOT-ROUTED")
    isolated(_pg()(None, None, None, None), "ROUTED")


def test_mixed_rail_finding_cannot_stand_in_for_die_proof(tmp_path):
    import auto_export
    pg = dict(_pg_die(False)(None, None, None, None), finding_verdict="PASS-WITH-BLOCK-RAIL-OBLIGATION",
              block_rail_obligation=dict(accepted=1, rejected=0))
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "s", docker="/bin/false",
                                scan=_scan(), pg=lambda *args: pg)
    assert rec["tier"] == "NOT-ROUTED"
    assert not auto_export.routed_tier_pass(rec)
    assert not signoff.stage1_scan_died(rec)


def test_stage1_requires_current_die_proof_and_matching_scan():
    # The exporter's historical kv3_sys_c ruling is not a fresh measurement.
    legacy = "f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a"
    pg = _pg_die(False, legacy)(None, None, None, None)
    ss = dict(verdict="PASS", shorts=0, odb_sha256=legacy)
    assert not signoff.stage1_pg_die_bound(pg, ss, legacy, 5, "5_2_route.json")[0]
    pg = _pg_die()(None, None, None, None)
    ss["odb_sha256"] = SHA
    for key in ("record_odb_sha256", "odb_sha256"):
        ev = pg["die_obligation_evidence"]
        wrong = dict(pg, die_obligation_evidence=dict(ev, content=dict(ev["content"], **{key: "0" * 64})))
        assert not signoff.stage1_pg_die_bound(wrong, ss, SHA, 5, "5_2_route.json")[0]
    assert not signoff.stage1_pg_die_bound(dict(pg, macros=3), ss, SHA, 5, "5_2_route.json")[0]
    assert not signoff.stage1_pg_die_bound(dict(pg, open_macro_supply_iterms=1), ss, SHA, 5, "5_2_route.json")[0]
    assert not signoff.stage1_pg_die_bound(pg, ss, SHA, 5, "unrelated")[0]
    assert signoff.stage1_scan_died(dict(checks=dict(short_scan=dict(verdict="NOT RUN"), pg_connectivity=pg)))


# TOOLFIX-A 12-21 review: an unavailable bound check is loud, and only the die verdict reaches the predicate
def test_unavailable_bound_check_fails_loudly(tmp_path, monkeypatch, capsys):
    monkeypatch.setitem(sys.modules, "routed_tier_check", None)          # import raises ImportError (a kit copy without the member)
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "s", docker="/bin/false", scan=_scan(), pg=_pg_die())
    assert rec["tier"] == "NOT-ROUTED"
    assert any(r.startswith("pg_connectivity:") and "bound-check unavailable" in r for r in rec["reasons"])
    assert "bound-check unavailable" in capsys.readouterr().err
    assert not signoff.stage1_scan_died(rec)                              # still a measured verdict: not retried


def test_only_the_die_obligation_verdict_reaches_the_predicate():
    import routed_tier_check
    ss = dict(verdict="PASS", shorts=0, odb_sha256=SHA)
    rail = dict(verdict="PASS-WITH-BLOCK-RAIL-OBLIGATION", macros_without_supply_pin=0, open_macro_supply_iterms=0, odb_sha256=SHA,
                block_rail_obligation=dict(accepted=1, rejected=0))
    cand = dict(inputs=dict(odb_sha256=SHA), pg_connectivity=rail, checks=dict(drc=dict(count=0, source="5_2_route.json"), short_scan=ss, pg_connectivity=rail))
    assert routed_tier_check.routed_tier_check(cand)                      # the exporter accepts a rail verdict ...
    assert signoff.stage1_pg_die_bound(rail, ss, SHA, 0, "5_2_route.json") == (False, "")      # ... this gate must not
    assert signoff.stage1_pg_die_bound(dict(rail, verdict="PASS"), ss, SHA, 0, "5_2_route.json") == (False, "")


def test_other_verdicts_never_report_an_unavailable_bound_check(tmp_path, monkeypatch, capsys):
    """the verdict gate: a FAIL / NOT RUN PG result is not a die obligation, so a kit copy without the member says nothing about it"""
    monkeypatch.setitem(sys.modules, "routed_tier_check", None)
    rec = signoff.stage1_record(_disc(tmp_path), tmp_path / "s", docker="/bin/false", scan=_scan(), pg=_pg("FAIL"))
    assert rec["tier"] == "NOT-ROUTED" and not any("unavailable" in r for r in rec["reasons"])
    assert "unavailable" not in capsys.readouterr().err


def test_other_database_pg_verdict_with_evidence_naming_no_database_is_not_bound():
    """#589 gap: the PG result measured ANOTHER database (odb_sha256 differs from the short scan), and the evidence content names no database at all, so
    the content check alone would pass: only the PG result's own sha ties it to this database"""
    ss = dict(verdict="PASS", shorts=0, odb_sha256=SHA)
    pg = _pg_die()(None, None, None, None)
    pg["die_obligation_evidence"]["content"].pop("record_odb_sha256")
    assert signoff.stage1_pg_die_bound(pg, ss, SHA, 5, "5_2_route.json") == (True, "")                  # same database, evidence without a sha: bound
    assert not signoff.stage1_pg_die_bound(dict(pg, odb_sha256="0" * 64), ss, SHA, 5, "5_2_route.json")[0]
    assert not signoff.stage1_pg_die_bound({k: v for k, v in pg.items() if k != "odb_sha256"}, ss, SHA, 5, "5_2_route.json")[0]


def test_a_routed_record_carries_the_mark_of_a_partly_judged_plan(tmp_path):
    """GATE-SCOPE 12-25: the stage-1 record too; the tier does not change"""
    import json

    import bind_gate_scope as GSC
    d = _disc(tmp_path)
    kit = tmp_path / "gskit"
    kit.mkdir()
    d["kit"] = str(kit)
    GSC.write_note(kit, dict(schema=GSC.SCHEMA, state="done", plan_sha256="ab" * 32, bound=["ta"], not_judged={}))
    clean = signoff.stage1_record(d, tmp_path / "a", scan=_scan(), pg=_pg())
    GSC.write_note(kit, dict(schema=GSC.SCHEMA, state="done", plan_sha256="ab" * 32, bound=["ta"], not_judged={"glue": ["FAIL X glue"]}))
    signoff.stage1_record(d, tmp_path / "b", scan=_scan(), pg=_pg())
    rec = json.loads((tmp_path / "b" / "signoff.json").read_text())
    assert "plan_gate_scope" not in clean["checks"] and rec["checks"]["plan_gate_scope"]["types"] == ["glue"]
    assert rec["tier"] == clean["tier"] == "ROUTED" and rec["reasons"] == clean["reasons"]
