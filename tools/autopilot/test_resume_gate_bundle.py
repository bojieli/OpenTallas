"""P-RESUME-GATE-INERT 11-29: the reviewed-resume gate must take kit_resume.py from the bundle stage_admission_tools really builds."""
import importlib.util
from pathlib import Path

import autopilot as AP


def bundle_chain(tmp_path):
    here = Path(AP.__file__).resolve().parent
    tools = tmp_path / "rt/tools/die_plan"
    tools.mkdir(parents=True)
    (tools / "kit_preflight.py").write_text("")
    (tools.parent / ".flow_blobs.json").write_text("{}")          # rt trees carry it; it puts __flow__ in the bundle
    b = AP.stage_admission_tools(here / "signoff_chain.py", tools, tmp_path / "bundles")
    spec = importlib.util.spec_from_file_location("bundled_signoff_chain", b["chain"])
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return Path(b["dir"]), mod


def test_gate_runs_the_bundle_copy_not_the_kits(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_KIT_RESUME_FROM_KIT", raising=False)
    monkeypatch.setenv("AP_ADMISSION_PUSH", "0")
    monkeypatch.setattr(AP, "DRY", False)
    root, chain = bundle_chain(tmp_path)
    kit = tmp_path / "kit"
    kit.mkdir()
    (kit / "kit_resume.py").write_text("# old rt copy")
    src = chain.gate_resume_file(kit)
    assert src == root / "die_plan/__flow__/kit_resume.py"
    assert src.read_bytes() == (Path(AP.__file__).resolve().parent / "kit_resume.py").read_bytes()
    monkeypatch.setenv("OT_KIT_RESUME_FROM_KIT", "1")
    assert chain.gate_resume_file(kit) == kit / "kit_resume.py"
