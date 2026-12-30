"""V2.M3.AUX.2 repair: the kit gets the POST_PDN step, and the step turns a pdngen grid into legal, connected stacks."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import gen_phys

SCRIPT = Path(__file__).resolve().parents[2] / "physical/common_flow/v2m3_via_fix.tcl"


def test_kit_gets_step(tmp_path, monkeypatch):
    monkeypatch.delenv("OT_PG_V2M3_FIX", raising=False)
    post_pdn = ["/work/pg_short_v56.tcl"]
    gen_phys.install_pg_v2m3_fix(tmp_path, post_pdn)
    assert post_pdn == ["/work/pg_short_v56.tcl", "/work/v2m3_via_fix.tcl"]
    assert (tmp_path / "v2m3_via_fix.tcl").read_bytes() == SCRIPT.read_bytes()


def test_opt_out(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_PG_V2M3_FIX", "0")
    post_pdn = []
    gen_phys.install_pg_v2m3_fix(tmp_path, post_pdn)
    assert post_pdn == [] and not list(tmp_path.iterdir())


def test_generator_calls_it_before_the_checks():
    src = Path(gen_phys.__file__).read_text()
    assert src.index("    install_pg_v2m3_fix(kd, post_pdn)") < src.index("    if pg_pin_check_mode():")


@pytest.mark.skipif(not (os.environ.get("OT_V2M3_TEST_DB") and shutil.which("openroad")), reason="needs openroad and OT_V2M3_TEST_DB")
def test_repair_on_database(tmp_path):
    out = tmp_path / "out.odb"
    env = dict(os.environ, OT_DB=os.environ["OT_V2M3_TEST_DB"], OT_OUT=str(out))
    run = subprocess.run(["openroad", "-no_init", "-exit", str(SCRIPT)], env=env, capture_output=True, text=True, check=True)
    assert "via_instances_replaced=" in run.stdout
    chk = tmp_path / "pg.tcl"
    chk.write_text(f"read_db {out}\ncheck_power_grid -net VDD\ncheck_power_grid -net VSS\n")
    subprocess.run(["openroad", "-no_init", "-exit", str(chk)], capture_output=True, text=True, check=True)
    again = subprocess.run(["openroad", "-no_init", "-exit", str(SCRIPT)], env=dict(env, OT_DB=str(out)), capture_output=True, text=True, check=True)
    assert "nothing to do" in again.stdout
