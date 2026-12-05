from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import t74_hidd_bank_sites as bank_sites


def test_reconcile_preserves_legal_sites_and_is_repeatable(monkeypatch):
    rows, banks = [], []
    for lane in range(16):
        for stage in range(3):
            name = f"g_u_lf4_u_vp_g_ln_{lane}_u_cst_hi_gd_s_{stage}_u"
            sites = [[i, lane * 3 + stage] for i in range(257)]
            rows.append(dict(id=name, source="nativeRTL:old#" + name, cell_glob=name + "*",
                             bit_site_cell_um=[1, 1], bit_sites_um=sites))
            banks.append(dict(id=name, flops=134, registers=[dict(name=name + "_q")]))
    typ = dict(clock=dict(soft_reg_banks=rows), outline_um=[300, 50])
    monkeypatch.setattr(bank_sites, "native_banks", lambda _: banks)
    assert len(bank_sites.reconcile(typ, "body")) == 48
    assert bank_sites.reconcile(typ, "body") == []
    assert all(len(r["bit_sites_um"]) == 134 for r in rows)
    assert all(r["bit_sites_um"][0][0] == 61 for r in rows)
    assert all(r["bit_sites_um"][-1][0] == 194 for r in rows)
    banks[0]["flops"] = 135
    with pytest.raises(ValueError, match="48 realized"):
        bank_sites.reconcile(typ, "changed")
