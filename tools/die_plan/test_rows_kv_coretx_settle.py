import json
import subprocess
import sys
from pathlib import Path

ROW = Path(__file__).resolve().parent / "rows_kv_coretx_settle.py"
PD = "physical/die_plan/qwen_kvsys/plan_of_record"
V = "physical/die_plan/qwen_kvsys/kvd24_hr_views_1209/qkd_hr_core_tx"


def pin(n, x, y=0.096, layer="M5"):
    return dict(name=n, layer=layer, x=x, y=y)


def lef(names, size="164.16 BY 164.16"):
    return "MACRO m\n  SIZE %s ;\n" % size + "".join(f"  PIN {n}\n  END {n}\n" for n in list(names) + ["VDD", "VSS"])


def setup(tmp, new_pin=None, lef_extra=(), size="164.16 BY 164.16", moved=False):
    old = [pin("a[0]", 1.0), pin("u_ctrl__rst_n[0]", 77.688)]
    new = [dict(p) for p in old]
    if moved:
        new[0]["x"] = 2.0
    new.append(new_pin or pin("u_ctrl__settled[0]", 77.592))
    (tmp / PD / "pins").mkdir(parents=True)
    (tmp / PD / "pins/old.json").write_text(json.dumps(dict(pins=old)))
    (tmp / PD / "pins/qkd_hr_core_tx_pins_sa.json").write_text(json.dumps(dict(pins=new)))
    (tmp / V).mkdir(parents=True)
    (tmp / V / "qkd_hr_core_tx.lef").write_text(lef([p["name"] for p in new] + list(lef_extra), size))
    plan = dict(partition_types=dict(kv3_hub_Wi=dict(hard_cores=[dict(
        inst="host__qkd_hr_core_tx", pins_file="pins/old.json", lef="old.lef", lib="old.lib", outline_um=[164.16, 164.16], note="n")])))
    (tmp / "in.json").write_text(json.dumps(plan))


def run(tmp):
    return subprocess.run([sys.executable, "-B", str(ROW), str(tmp / "in.json"), str(tmp / "out.json"), str(tmp / "rep.json"),
                           "--repo-root", str(tmp)], capture_output=True, text=True)


def test_adopts_the_new_pin_and_views(tmp_path):
    setup(tmp_path)
    r = run(tmp_path)
    assert r.returncode == 0, r.stderr
    c = json.loads((tmp_path / "out.json").read_text())["partition_types"]["kv3_hub_Wi"]["hard_cores"][0]
    assert c["pins_file"] == "pins/qkd_hr_core_tx_pins_sa.json" and c["lef"] == V + "/qkd_hr_core_tx.lef"
    assert c["outline_um"] == [164.16, 164.16]


def test_refuses_a_moved_old_pin(tmp_path):
    setup(tmp_path, moved=True)
    assert run(tmp_path).returncode == 2


def test_refuses_a_wrong_layer_or_face(tmp_path):
    setup(tmp_path, new_pin=pin("u_ctrl__settled[0]", 77.592, y=100.0))
    assert run(tmp_path).returncode == 2


def test_refuses_a_lef_with_an_extra_pin(tmp_path):
    setup(tmp_path, lef_extra=["other[0]"])
    assert run(tmp_path).returncode == 2


def test_refuses_a_lef_of_another_size(tmp_path):
    setup(tmp_path, size="164.16 BY 170.0")
    assert run(tmp_path).returncode == 2


def test_old_root_holds_the_current_pins_file(tmp_path):
    setup(tmp_path)
    old = tmp_path / "oldtree"
    (old / PD / "pins").mkdir(parents=True)
    (old / PD / "pins/old.json").write_bytes((tmp_path / PD / "pins/old.json").read_bytes())
    (tmp_path / PD / "pins/old.json").unlink()
    r = subprocess.run([sys.executable, "-B", str(ROW), str(tmp_path / "in.json"), str(tmp_path / "out.json"),
                        str(tmp_path / "rep.json"), "--repo-root", str(tmp_path), "--old-root", str(old)], capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
