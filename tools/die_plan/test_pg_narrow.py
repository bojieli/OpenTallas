"""PG-NARROW: a 17.28 um wide type with die-phase straps gets a core that holds both M7 pairs at their plan positions."""
import gen_phys
import kit_fit


def _t(w, h=1019.52, **kw):
    return dict({"outline_um": [w, h]}, **kw)


def _x(monkeypatch, v):
    if v:
        monkeypatch.setenv("OT_PG_DIE_PHASE", v)
    else:
        monkeypatch.delenv("OT_PG_DIE_PHASE", raising=False)


def test_narrow_core_holds_both_pairs(monkeypatch):
    _x(monkeypatch, "1")
    core = kit_fit.kit_core_area(_t(17.28))
    assert [round(v, 3) for v in core] == [2.16, 4.32, 15.12, 1015.2]
    pdn = gen_phys.pdn_die_phase(gen_phys.PDN, core)
    assert gen_phys.pg_rails_in_core(pdn, core) == []
    off = float(pdn.split("-layer {M7}")[1].split("-offset {")[1].split("}")[0])
    assert round(core[0] + off, 3) == 4.128                       # plan position, second pair one pitch later
    assert core[0] + off + 8.64 + kit_fit.PG_M7_PAIR_UM <= core[2]


def test_default_inset_is_the_red_control(monkeypatch):
    _x(monkeypatch, "1")
    bad = [4.32, 4.32, 12.96, 1015.2]
    found = gen_phys.pg_rails_in_core(gen_phys.pdn_die_phase(gen_phys.PDN, bad), bad)
    assert any(m.startswith("M7: no whole VDD") for m in found) and any(m.startswith("M7: no whole VSS") for m in found)


def test_unchanged_without_die_phase_and_for_wide_types(monkeypatch):
    _x(monkeypatch, "")
    assert [round(v, 3) for v in kit_fit.kit_core_area(_t(17.28))] == [4.32, 4.32, 12.96, 1015.2]
    _x(monkeypatch, "1")
    assert [round(v, 3) for v in kit_fit.kit_core_area(_t(1140.48))] == [4.32, 4.32, 1136.16, 1015.2]
    assert kit_fit.kit_core_area(_t(17.82))[0] == 4.32
    assert kit_fit.kit_core_area(_t(17.28, kit_core_margins_um=[4.32] * 4))[0] == 4.32
