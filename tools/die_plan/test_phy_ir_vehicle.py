"""S81-LINKCLK 12-02: phy_ir.make must build the standalone PHY vehicle with NO die.pg.domains: the other domains (die frame)
split the window into ot_pg_* regions and islanded the load blocks (negative node voltages, drops of volts on S81 phy_lk_*)."""
import inspect
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import phy_ir


def test_vehicle_plan_has_no_domains():
    src = inspect.getsource(phy_ir.make)
    assert "local['die']['pg']['domains'] = []" in src


if __name__ == "__main__":
    test_vehicle_plan_has_no_domains()
    print("ok")
