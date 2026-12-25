import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_qc_stm1_pair as check  # noqa: E402


@pytest.mark.parametrize("case", ["valid", "old_plan", "old_sidecar", "wrong_sha", "missing",
                                  "numeric_bool", "bool_stage", "wrong_source"])
def test_configured_pair(tmp_path, case, capsys):
    row = check.row
    part = dict(row.PLAN_KEYS)
    if case == "old_plan":
        part.clear()
    if case == "numeric_bool":
        part["landing_relay_rx_pin_plain"] = 1
    if case == "bool_stage":
        part["landing_relay_rx_stages"] = True
    plan = tmp_path / "plan.json"
    plan.write_text(json.dumps({"partition_types": {row.TYPE: part}}))
    digest = hashlib.sha256(plan.read_bytes()).hexdigest()
    src = tmp_path / "fork"
    side = src / check.SIDECAR
    side.parent.mkdir(parents=True)
    relay = dict(row.SIDECAR_BASE, stages=5 if case == "old_sidecar" else 6)
    if case == "wrong_source":
        relay["src"] = "elsewhere"
    if case != "missing":
        side.write_text(json.dumps({"count_aligned": {"parts": {row.REGION: relay}}}))
    wave = tmp_path / "wave.json"
    qc = dict(plan=str(plan), src=str(src), plan_sha256="0"*64 if case == "wrong_sha" else digest)
    wave.write_text(json.dumps({"dies": {"qwen_compute": qc}}))
    before = {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()}
    if case == "valid":
        check.main([str(wave)])
        receipt = json.loads(capsys.readouterr().out)
        assert receipt == dict(plan=str(plan), plan_sha256=digest, sidecar=str(side),
                               sidecar_sha256=hashlib.sha256(side.read_bytes()).hexdigest())
    else:
        with pytest.raises(SystemExit) as result:
            check.main([str(wave)])
        assert result.value.code == 2
        assert "adoption check failed" in capsys.readouterr().err
    assert {p: p.read_bytes() for p in tmp_path.rglob("*") if p.is_file()} == before
