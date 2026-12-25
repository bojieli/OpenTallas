import hashlib
import json
import subprocess
import sys
from pathlib import Path

import pytest

from test_ring_hop_census import _tree


HERE = Path(__file__).resolve().parent
TYPE = "col_h9_r0_t"


def run(*args, check=True):
    return subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, check=check)


def inputs(tmp_path, *, alias=False, unrelated=False):
    _tree(tmp_path)
    plan = tmp_path / "plan.json"
    geom = tmp_path / "geom.tsv"
    wrapper = tmp_path / "rtl" / f"{TYPE}.sv"
    checkpoint = tmp_path / "3_place.odb"
    checkpoint.write_bytes(b"test checkpoint")
    runtime = tmp_path / ".rt_pin_run.json"
    runtime.write_text(json.dumps({"sha": "b" * 40}))
    manifest = tmp_path / ".kw_inputs.json"
    manifest.write_text(json.dumps({"schema": "opentallas.kw_stage_resume.v1",
                                    "files": {f"rtl/{wrapper.name}": hashlib.sha256(wrapper.read_bytes()).hexdigest()}}))
    rows = tmp_path / "placed_scan_rows.json"
    out = tmp_path / "candidate.json"
    records = ["D\t0\t0\t1500\t1200", "C\t1\tM\tcore\t1200\t200\t1202\t202\tu_bound.u_u_src"]
    for bit in range(4):
        cid, x = bit + 2, 700.0 + bit * 1.404
        name = f"u_bound.u_u_y_a.u.o[{bit}]$_DFF_P_"
        if alias and bit == 3:
            name = "u_bound.u_u_y_a.u.o[4]$_DFF_P_"
        records += [f"C\t{cid}\tS\tDFFHQ\t{x}\t700\t{x + 1.3}\t700.27\t{name}", f"N\tSIGNAL\ti1\ti{cid}"]
    if unrelated:
        records += ["C\t8\tS\tDFFHQ\t10\t10\t11\t10.27\tplain_a$_DFF_P_",
                    "C\t9\tS\tDFFHQ\t990\t10\t991\t10.27\tplain_b$_DFF_P_", "N\tSIGNAL\ti8\ti9"]
    geom.write_text("\n".join(records) + "\n")
    run(HERE.parent / "autopilot" / "placed_scan.py", geom, "--plan", plan, "--type", TYPE, "--out", tmp_path,
        "--checkpoint", checkpoint, "--runtime-pin", runtime)
    args = [HERE / "placed_relay_candidate.py", "--plan", plan, "--geom", geom, "--wrapper", wrapper,
            "--type", TYPE, "--rows", rows, "--source-commit", "a" * 40, "--out", out,
            "--checkpoint", checkpoint, "--runtime-pin", runtime, "--kit-inputs", manifest]
    return plan, geom, rows, out, args


def test_zero_cycle_replacement_and_unbound_bus(tmp_path):
    plan, _, _, out, args = inputs(tmp_path, unrelated=True)
    run(*args)
    report = json.loads(out.read_text())
    assert report["source_commit"] == "a" * 40
    assert report["runtime_commit"] == "b" * 40
    assert set(report["inputs"]["pin_views"]) == {"pins.json"}
    assert {r["disposition"] for r in report["rows"]} == {"CANDIDATE", "NO_EXISTING_RELAY_ON_LEG"}
    candidate, = report["candidates"]
    assert candidate["cycles_added"] == 0 and candidate["matched_bits"] == 4
    assert candidate["wrapper_leg"] == ["u_u_src.o", "u_u_y_a.i"]
    assert candidate["placed_before_um"] > 580 and candidate["projected_after_um"] <= 405
    operation, = candidate["ops"]
    assert operation["path"] == f"/partition_types/{TYPE}/relay_sites"
    assert operation["old"] == json.loads(plan.read_text())["partition_types"][TYPE]["relay_sites"]
    assert operation["value"].keys() == operation["old"].keys()
    shifts = {(round(new[0] - old[0], 3), round(new[1] - old[1], 3))
              for old, new in zip(operation["old"].values(), operation["value"].values())}
    assert len(shifts) == 1 and (0, 0) not in shifts
    assert run(*args, check=False).returncode == 2  # Preserve immutable evidence.


def test_rejects_partial_or_ambiguous_bank(tmp_path):
    _, _, _, out, args = inputs(tmp_path, alias=True)
    run(*args)
    report = json.loads(out.read_text())
    assert not report["candidates"]
    assert report["rows"][0]["disposition"] == "BANK_IDENTITY_UNPROVEN"


@pytest.mark.parametrize("edited", ["plan", "geom", "rows", "checkpoint", "wrapper", "runtime_pin"])
def test_rejects_stale_or_manipulated_input(tmp_path, edited):
    plan, geom, rows, out, args = inputs(tmp_path)
    if edited == "rows":
        body = json.loads(rows.read_text())
        body["rows"][0]["regs_um"][0][0] += 1
        rows.write_text(json.dumps(body))
    else:
        path = {"plan": plan, "geom": geom, "checkpoint": tmp_path / "3_place.odb",
                "wrapper": tmp_path / "rtl" / f"{TYPE}.sv", "runtime_pin": tmp_path / ".rt_pin_run.json"}[edited]
        path.write_text(path.read_text() + "\n")
    result = run(*args, check=False)
    assert result.returncode == 2 and not out.exists()
    assert ({"rows": "not reproducible", "wrapper": "kit inputs manifest"}.get(edited, "input hashes")) in result.stderr
