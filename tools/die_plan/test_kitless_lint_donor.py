"""Plan-backed lint donors must agree with independently archived evidence before writing anything."""
import hashlib
import json
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kitless_lint_donor as donor


def save(path, obj):
    path.write_text(json.dumps(obj) + "\n")
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.fixture
def case(tmp_path, monkeypatch):
    archive = tmp_path / "archive"
    display = archive / "display"
    display.mkdir(parents=True)
    plan = tmp_path / "plan.json"
    plan_hash = save(plan, {"clock": {}, "partition_types": {"u": {"module": "top"}}})
    sdc = b"golden\n"
    (archive / "constraint.sdc").write_bytes(sdc)
    pins = [dict(bus="x", bit=0, layer="M3", x=1, y=2, face="N")]
    rows = [dict(name="x[0]", layer="M3", x=1, y=1.9)]
    name = "u__ax_" + "a" * 10
    sha = "a" * 64
    rec = dict(inputs={}, verdict="SIGNED", sdc_lint=dict(verdict="PASS"),
               policy=dict(period_ps=833, uncertainty_setup_ps=0, uncertainty_hold_ps=25,
                           insertion_bound=dict(tt=450, ff=342, tol=40)),
               corners={c: dict(design="top", overlay="applied vclk in_min -90 out_min 44") for c in ("tt", "ff")})
    record = save(archive / "signoff.json", rec)
    manifest = dict(schema="opentallas.auto_export.manifest.v1", element="u", unit=name, die="test",
                    record=record, odb_sha256=sha,
                    files={"6_final.odb": sha, "signoff.json": record, "constraint.sdc": hashlib.sha256(sdc).hexdigest()},
                    display={"pins.json": save(display / "pins.json", pins),
                             "plan_pins.json": save(display / "plan_pins.json",
                                                    dict(schema="opentallas.die_plan.partition_plan_pins.v1",
                                                         die="test", type="u", pins=rows))})
    ctx = dict(period_ps=833, unc_setup_ps=0, unc_hold_ps=25, insertion_ps=450, insertion_ff_ps=342,
               insertion_tol_ps=40, tap_window_ps=44, hold_in_min_ps=-90, hold_out_min_ps=0)
    monkeypatch.setattr(donor.schema, "Plan", lambda *a, **kw: SimpleNamespace(name="test"))
    monkeypatch.setattr(donor.gen_phys, "type_pins", lambda *a: [tuple(pins[0].values())])
    monkeypatch.setattr(donor.gen_phys, "plan_pin_records", lambda *a: rows)
    monkeypatch.setattr(donor.gen_phys, "sdc", lambda *a: sdc.decode())
    monkeypatch.setattr(donor.sdc_lint, "kit_context", lambda *a: ctx)
    monkeypatch.setattr(donor.sdc_lint, "lint", lambda *a, **kw: [])
    args = dict(archive=archive, unit="u", sha=sha, plan=plan, plan_sha256=plan_hash,
                manifest_sha256=save(archive / "MANIFEST.json", manifest), out=tmp_path / "out")
    return args, ctx, pins, rows


def test_split_window(case):
    args, ctx, _, _ = case
    path = donor.generate(**args)
    assert json.loads((path / "sdc_lint.json").read_text()) == ctx
    assert (path / "constraint.sdc").read_bytes() == b"golden\n"
    assert set(f.name for f in path.iterdir()) == {"constraint.sdc", "lint_source.json", "sdc_lint.json"}
    with pytest.raises(FileExistsError):
        donor.generate(**args)


@pytest.mark.parametrize("key", ["period_ps", "unc_setup_ps", "unc_hold_ps", "insertion_ps", "insertion_ff_ps",
                                 "insertion_tol_ps", "hold_in_min_ps", "hold_out_min_ps", "tap_window_ps"])
def test_contract_changes_fail(case, key):
    args, ctx, _, _ = case
    ctx[key] += 1
    with pytest.raises(ValueError):
        donor.generate(**args)
    assert not args["out"].exists()


@pytest.mark.parametrize("change", ["sha", "plan_sha256", "manifest_sha256", "unit", "pins", "plan pins", "sdc",
                                    "archive sdc", "signoff", "lint", "overlay", "escaping path"])
def test_identity_and_generated_outputs(case, change, monkeypatch):
    args, _, pins, rows = case
    archive = args["archive"]
    if change in args:
        args[change] = "b" * 64
    elif change == "pins":
        pins[0]["y"] += 1
    elif change == "plan pins":
        rows[0]["layer"] = "M4"
    elif change == "sdc":
        monkeypatch.setattr(donor.gen_phys, "sdc", lambda *a: "golden\r\n")
    elif change == "archive sdc":
        (archive / "constraint.sdc").write_bytes(b"other\n")
    elif change == "signoff":
        save(archive / "signoff.json", {})
    elif change == "lint":
        monkeypatch.setattr(donor.sdc_lint, "lint", lambda *a, **kw: ["error"])
    elif change == "overlay":
        record = json.loads((archive / "signoff.json").read_bytes())
        record["corners"]["ff"]["overlay"] = "applied vclk in_min -90 out_min 43"
        manifest = json.loads((archive / "MANIFEST.json").read_bytes())
        manifest["files"]["signoff.json"] = manifest["record"] = save(archive / "signoff.json", record)
        args["manifest_sha256"] = save(archive / "MANIFEST.json", manifest)
    elif change == "escaping path":
        raw = json.loads(args["plan"].read_bytes())
        raw["partition_types"]["u"]["clock"] = {"sink_bins_file": "../bins.json"}
        args["plan_sha256"] = save(args["plan"], raw)
    with pytest.raises(ValueError):
        donor.generate(**args)
    assert not args["out"].exists()


def test_unmatched_seed_kit_cannot_choose_golden(case):
    args, *_ = case
    path = donor.generate(**args)
    assert donor.kitless.sha_dir_ok(path, args["sha"])
    assert not donor.kitless.sha_dir_ok(path, "b" * 64)
