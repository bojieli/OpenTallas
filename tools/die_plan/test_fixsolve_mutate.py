"""Mutate guards for fixsolve.py: each guard breaks ONE condition in a copy of the source and the named scenario must go red.
A guard that stays green on its mutation is inert (it fails here with 'INERT')."""
import os, sys, types, unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fixsolve_view as V
import test_fixsolve as T

SRC = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fixsolve.py")).read()

# (name, old, new, scenarios that must fail)
MUTATIONS = [
    ("free_column_floor_dropped", "C = min([mm] + freeb)", "C = mm", ["sc_head_free_column_floor"]),
    ("head_pad_sign", "diff = {c: bal0[c] - tgt[c] for c in tgt}", "diff = {c: tgt[c] - bal0[c] for c in tgt}", ["sc_head_columns"]),
    ("hold_k_not_subtracted", "tgt = {c: v - k for c, v in w.items()}", "tgt = {c: v for c, v in w.items()}", ["sc_head_no_zero_column"]),
    ("no_zero_column_unreported", "if min(tgt.values()) != 0:", "if False:", ["sc_head_no_zero_column"]),
    ("region_n_pad_off_by_one", "dn[r] = have - h ", "dn[r] = have - h - 1 ", ["sc_region_n_pad"]),
    ("hi_larger_than_die_ignored", "if v < 0:\n                unsolved.append(dict(unit=f\"{s} region {r}\", param=\"HI_PAD\"", "if False:\n                unsolved.append(dict(unit=f\"{s} region {r}\", param=\"HI_PAD\"", ["sc_hi_larger_than_die"]),
    ("hi_pin_not_set", "hi[u] = int(v[\"HI_PAD\"])", "pass", ["sc_hi_pin_follows_counted"]),
    ("rd_pad_all_regions", "add_pad(pads, (path, port_key[1]), 64 * r, 64 * r + 63, diff)", "add_pad(pads, (path, port_key[1]), 0, 511, diff)", ["sc_rd_nb_nbin"]),
    ("nb_control_pad_dropped", "add_pad(pads, (f\"{sub}.u_fup\", \"l9_c\"), NB_CTRL[0], NB_CTRL[1], d)", "pass", ["sc_nb_built_later"]),
    ("nb_aligned_regions_not_delayed", "add_pad(pads, (f\"{sub}.u_fup\", \"l9_c\"), 64 * r, 64 * r + 63, d)", "pass", ["sc_nb_built_later"]),
    ("nb_lane_checker_off", "if got != {want}:", "if False:", ["sc_nb_control_lane_refused"]),
    ("nb_lane_checker_control_skipped", "if ctrl == {0}:\n        return \"\"", "if True:\n        return \"\"", ["sc_nb_control_lane_refused"]),
    ("rd_larger_silently_ok", "unsolved.append(dict(unit=f\"{s} region {r}\", param=p, counted=c, die=got[p]", "(lambda *a, **k: None)(dict(unit=f\"{s} region {r}\", param=p, counted=c, die=got[p]", ["sc_rd_built_larger"]),
    ("z_bt_q_also_delayed", "Z_KEEP = (\"bt_q_p\",)", "Z_KEEP = ()", ["sc_z_relay_members", "sc_z_relay_pads"]),
    ("z_delay_one", "z_delay=2):", "z_delay=1):", ["sc_z_relay_pads"]),
    ("z_other_partition_taken", "m[\"sink_part\"] == f\"sl_{s}_st_b\"", "m[\"sink_part\"].startswith(f\"sl_{s}_\")", ["sc_z_relay_members"]),
    ("z_missing_table_silent", "if not z:\n                unsolved.append", "if False:\n                unsolved.append", ["sc_z_relay_missing_table_unsolved"]),
    ("z_bt_lat_not_passed", "bt_st_b=(1 if self.z_relay else None)", "bt_st_b=None", ["sc_z_view_exposes_st_b_bt_lat"]),
    ("nb_in_bench_flag_lost", "bench=\"NOT BENCHED\"", "bench=\"ok\"", ["sc_rd_nb_nbin"]),
]


def load_mutant(old, new):
    assert SRC.count(old) == 1, f"mutation anchor not unique/present: {old!r}"
    m = types.ModuleType("fixsolve_mut")
    exec(compile(SRC.replace(old, new), "fixsolve_mut.py", "exec"), m.__dict__)
    return m


class MutateGuards(unittest.TestCase):
    def test_unmutated_source_is_green(self):
        for sc in T.SOLVER_SCENARIOS:
            sc(load_mutant("HEAD_W = 516", "HEAD_W = 516"), V)


def _mk(name, old, new, must):
    def t(self):
        m = load_mutant(old, new)
        for sc in must:
            try:
                getattr(T, sc)(m, V)
            except Exception:
                continue
            self.fail(f"INERT: {sc} stayed green with mutation {name}")
    return t


for _n, _o, _w, _m in MUTATIONS:
    setattr(MutateGuards, "test_mutant_" + _n, _mk(_n, _o, _w, _m))

if __name__ == "__main__":
    unittest.main()
