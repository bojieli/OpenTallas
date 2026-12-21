"""Real affected FT stages in the S81 high-side service receiver plans."""
import copy
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_ops
import ft_bit_sites as ft
import pinband_site
from gen_phys import PDN

S81 = Path(__file__).resolve().parents[2] / "physical/die_plan/s81"
OPS = json.loads((S81 / "svc_ft_1221/plan_ops_svc_ft.json").read_text())["ops"]
MASTER = "dsdv_svc_sx_hrow"
LEF = S81 / f"pgviews_1129/{MASTER}_935fc6b5/{MASTER}.lef"
T5 = "svc_hi_dsdv_svc_rs__t5"
T6 = "svc_hi_dsdv_svc_rs__t6_rs"


def test_row_is_scoped_idempotent_and_rejects_drift():
    types = {t: dict(ft_slots=[dict(bit_sites_um=[None] * 14) for _ in range(9)]) for t in (T5, T6)}
    plan = dict(partition_types=types)
    for op in OPS:
        _, field, t, slots, i, bits, j = op["path"].split("/")
        assert (field, slots, bits, op["op"]) == ("partition_types", "ft_slots", "bit_sites_um", "replace")
        rows = types[t][slots][int(i)][bits]
        assert rows[int(j)] is None
        rows[int(j)] = copy.deepcopy(op["old"])
    stale = copy.deepcopy(plan)
    stale["partition_types"][T5]["ft_slots"][0]["bit_sites_um"][1][0][1] += .27
    assert apply_ops.apply(stale, OPS)[2:] == (1, [OPS[0]["path"]])
    assert apply_ops.apply(plan, OPS) == (12, 0, 0, [])
    assert apply_ops.apply(plan, OPS) == (12, 0, 0, [])


@pytest.mark.parametrize("name,origins,box,stages,width,hits,pairs", [
    (T5, [(69.12, 1650.24), (216, 1650.24), (216, 2013.12)],
     (4.32, 4.32, 401.76, 2872.8), 8, 276, 364, 33),
    (T6, [(60.48, 1045.44)], (4.32, 4.32, 652.32, 2907.36), 4, 70, 8, 18),
])
def test_real_banks_after_final_placement(name, origins, box, stages, width, hits, pairs):
    placed = [dict(inst=f"hrow_{i}", master=MASTER, lef=LEF, orient="R0", o="R0",
                   x=x + .108, y=y + .012) for i, (x, y) in enumerate(origins)]
    pinband_site.site(placed, PDN, box, lambda _: LEF.read_text(), move=True)
    for m, (_, y) in zip(placed, origins):
        assert m["y"] == pytest.approx(y + .012 + 3.456)
    # Keep each touched stage independent, including its actual epoch site.
    def snapped(field):
        slots = [dict(name=op["path"], width=width, stations=2,
                      bit_site_cell_um=[1.404, .27], bit_sites_um=[op[field]])
                 for op in OPS if name in op["path"]]
        assert len(slots) == stages
        return ft.snap_slots(slots, box[:2], core_box=box)[0]

    before, after = snapped("old"), snapped("value")
    assert len(ft.footprint_conflicts(before, box[:2])) == pairs
    with pytest.raises(ValueError, match=f"^{hits} explicit FT"):
        ft.check_placed_macros(before, placed)
    assert not ft.footprint_conflicts(after, box[:2])
    ft.check_placed_macros(after, placed)
