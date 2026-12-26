"""OT_HEI_FORCE_TOP set for the runner reaches the ECO route container.  hold_eco_internal_route.tcl has read it since 12-08, the runner never
passed it on: the ceiling stayed at the kit's MAX_ROUTING_LAYER and no line said so (S81 leaf t74, 12-25)."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hold_eco_internal_run as run  # noqa: E402

ROUTE = HERE / "post_route_drv" / "hold_eco_internal_route.tcl"


def env_of(tmp_path, environ):
    (tmp_path / "config.mk").write_text("export MAX_ROUTING_LAYER = M8\n")
    env = run.route_env(4, tmp_path, 0, 0, [], environ=environ)
    assert env[::2] == ["-e"] * (len(env) // 2)
    return dict(e.split("=", 1) for e in env[1::2])


def test_force_top_reaches_the_route_container_next_to_the_kit_layer(tmp_path):
    env = env_of(tmp_path, {"OT_HEI_FORCE_TOP": "M9"})
    assert env["OT_HEI_FORCE_TOP"] == "M9"
    assert env["OT_HEI_MAX_LAYER"] == "M8"          # the kit's own value is still handed over unchanged


def test_unset_or_empty_adds_nothing(tmp_path):
    base = env_of(tmp_path, {})
    assert "OT_HEI_FORCE_TOP" not in base
    assert env_of(tmp_path, {"OT_HEI_FORCE_TOP": ""}) == base


def test_the_route_script_reads_the_same_name():
    assert "$::env(OT_HEI_FORCE_TOP)" in ROUTE.read_text()
