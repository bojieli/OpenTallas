"""KV-CLAND-CLIP 12-16: a hardened landing band moves with its ring child, or not at all.

Two halves of one rule, both tested here:
  the GUARD   -- every band mover in clock_landing_plan (and cland_band_fit.run) leaves a band whose ring is a signed
                 hard child byte-identical, and REPORTS the skip.  Before this change `hard_core` appeared in exactly
                 two guards in the module (ring_place_missing, rehome_far_bands) and four movers could move such a
                 band off its own macro.
  the WRITER  -- anchor_hard_bands puts the record back on the macro's placed box (origin + track_offset + outline),
                 record-to-seat only, and REFUSES rather than guesses.

The acceptance thresholds are ADV-BAND-SEAT-ANCHOR's own (PR #92, tools/die_plan/adv_band_seat_anchor.py): same size
to 0.5 um, abutting to 1.0 um.  This suite does not invent a second check; it asserts the module carries those two
numbers and that a repaired record satisfies them.  The real-plan regression case at the bottom carries the EXTRACTED
kv3_hg/ft2_i numbers from plan_row_KV-AREA-C5 (sha256 8357b39a47656d5b...), measured 2026-12-16 on epyc7.
"""
import copy
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import clock_landing_plan as CP  # noqa: E402
import test_clock_landing_band_resize as R  # noqa: E402

# the hg macro and the drifted record, EXTRACTED from plan_row_KV-AREA-C5 (kv3_hg, bus ft2_i)
HG_CORE = dict(inst="cl_ft2_i", physical_inst="u_bound.u_cland_ft2_i", origin_um=[43.2, 475.2],
               outline_um=[43.632, 217.728], orient="R0", track_offset_um=[0.012, 0.012])
HG_FOOTPRINT = [43.212, 475.212, 86.844, 692.94]
HG_DRIFTED_RECT = [393.12, 1412.74, 558.144, 1465.884]
HG_GAP_UM = 1026.076
HG_SIZE_DELTA_UM = 164.584


def _src(core=HG_CORE, *, placed=None, outline=None, placed_src="work/gen/T/macro_place.tcl",
         outline_src="work/gen/T/kit_plan.json"):
    """the as-built corroboration a repair needs: WHERE from macro_place.tcl, HOW BIG from kit_plan.json"""
    tr = core.get("track_offset_um") or [0.0, 0.0]
    return dict(placed_um=list(placed if placed is not None
                               else [core["origin_um"][0] + tr[0], core["origin_um"][1] + tr[1]]),
                placed_src=placed_src,
                outline_um=list(outline if outline is not None else core["outline_um"]),
                outline_src=outline_src)


def _hard_plan(rect=None, *, bus="wide_i", core=None, hop=None):
    """the shared band fixture with `bus` realised as a signed hard child, its record drifted off the macro"""
    p, side = R._plan()
    core = dict(core or HG_CORE)
    core["inst"] = f"cl_{bus}"
    core["physical_inst"] = f"u_bound.u_cland_{bus}"
    for tn in ("a", "b"):
        t = p["partition_types"][tn]
        # the type declares its own bus geometry, so the landing pin (and the recorded hop) is readable
        t["buses"] = [dict(R.GEOM[k]) for k in R.GEOM]
        t["hard_cores"] = [dict(inst="m0", origin_um=[100.0, 100.0], outline_um=[50.0, 50.0], orient="R0"),
                           copy.deepcopy(core)]
        b = t["clock"]["landing_contract"]["bands"][bus]
        b["hard_core"] = core["inst"]
        if rect is not None:
            b["rect_um"] = list(rect)
        if hop is not None:
            b["max_pin_to_band_hop_um"] = hop
    sources = {f"{tn}/{core['inst']}": _src(core) for tn in ("a", "b")}
    return p, side, sources, core


def _bands(plan, tn="a"):
    return plan["partition_types"][tn]["clock"]["landing_contract"]["bands"]


class Thresholds(unittest.TestCase):
    def test_the_module_carries_pr92s_own_thresholds(self):
        # adv_band_seat_anchor.SIZE_TOL_UM / ABUT_TOL_UM, both from the 1.08 um placement grid
        self.assertEqual((CP.BAND_ANCHOR_SIZE_TOL_UM, CP.BAND_ANCHOR_ABUT_TOL_UM), (0.5, 1.0))

    def test_footprint_is_origin_plus_track_offset_plus_outline(self):
        self.assertEqual(CP.core_footprint_um(HG_CORE), HG_FOOTPRINT)

    def test_footprint_swaps_the_outline_for_a_rotated_orient(self):
        for o in ("R90", "R270", "MXR90", "MYR90"):
            self.assertEqual(CP.core_footprint_um(dict(HG_CORE, orient=o)),
                             [43.212, 475.212, round(43.212 + 217.728, 6), round(475.212 + 43.632, 6)], o)
        for o in ("R0", "MX", "MY", "R180"):
            self.assertEqual(CP.core_footprint_um(dict(HG_CORE, orient=o)), HG_FOOTPRINT, o)

    def test_gap_and_size_delta_reproduce_the_measured_hg_record(self):
        d, g = CP.band_anchor_delta(HG_DRIFTED_RECT, HG_FOOTPRINT)
        self.assertAlmostEqual(g, HG_GAP_UM, places=3)
        self.assertAlmostEqual(d, HG_SIZE_DELTA_UM, places=3)
        self.assertFalse(CP.band_is_anchored(HG_DRIFTED_RECT, HG_FOOTPRINT))
        self.assertTrue(CP.band_is_anchored(HG_FOOTPRINT, HG_FOOTPRINT))

    def test_an_abutting_strip_is_anchored_and_a_detached_one_is_not(self):
        w = HG_FOOTPRINT[2] - HG_FOOTPRINT[0]
        abut = [HG_FOOTPRINT[0] - w - 0.54, HG_FOOTPRINT[1], HG_FOOTPRINT[0] - 0.54, HG_FOOTPRINT[3]]
        self.assertTrue(CP.band_is_anchored(abut, HG_FOOTPRINT))          # the 0.528-0.552 um hg form
        far = [v - 2.0 for v in abut[:1]] + abut[1:]
        self.assertEqual(len(far), 4)
        self.assertFalse(CP.band_is_anchored([abut[0] - 2.0, abut[1], abut[2] - 2.0, abut[3]], HG_FOOTPRINT))

    def test_unreadable_records_raise_rather_than_default_to_zero(self):
        for bad in (dict(HG_CORE, origin_um=None), dict(HG_CORE, origin_um=[1.0]), dict(HG_CORE, outline_um="x"),
                    dict(HG_CORE, track_offset_um=["a", "b"]), dict(HG_CORE, outline_um=[0.0, 10.0])):
            with self.assertRaises(ValueError):
                CP.core_footprint_um(bad)


class Guard(unittest.TestCase):
    """every mover leaves a hard-ring band byte-identical AND says so"""

    def tearDown(self):
        CP.BAND_RESERVE = "padded"

    def test_resize_undersized_bands_skips_and_reports(self):
        p, side, _s, core = _hard_plan()
        before = copy.deepcopy(_bands(p)["wide_i"])
        self.assertLess(R._area(before["rect_um"]), CP.ring_ff_reserve_um2(63))   # it WOULD be re-sized
        new, rep = CP.resize_undersized_bands(p, side, ["a"])
        self.assertEqual(_bands(new)["wide_i"], before)
        hard = [r for r in rep if r.get("skipped_hard_ring")]
        self.assertEqual([(r["type"], r["bus"], r["hard_core"]) for r in hard], [("a", "wide_i", core["inst"])])
        self.assertIn("anchor_hard_bands", hard[0]["why"])

    def test_resize_still_resizes_a_soft_band_in_the_same_type(self):
        """the guard must not turn the pass off: with no hard_core the same band is still re-sized"""
        p, side = R._plan()
        new, rep = CP.resize_undersized_bands(p, side, ["a"])
        self.assertEqual([r["bus"] for r in rep], ["wide_i"])
        self.assertGreaterEqual(R._area(_bands(new)["wide_i"]["rect_um"]) + 1e-6, CP.ring_ff_reserve_um2(63))

    def test_repair_offmargin_bands_skips_and_reports(self):
        p, side, _s, core = _hard_plan(rect=[-4.544, 100.0, 12.736, 143.2])
        before = copy.deepcopy(_bands(p)["wide_i"])
        self.assertTrue(CP._outside_margin(before["rect_um"], [400.0, 300.0]))
        new, rep = CP.repair_offmargin_bands(p, side, ["a"])
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep if r.get("skipped_hard_ring")], [("a", "wide_i")])
        self.assertEqual([r.get("bus") for r in rep if not r.get("skipped_hard_ring")], [])

    def test_repair_halo_bands_skips_and_reports(self):
        p, side, _s, core = _hard_plan(rect=[150.5, 100.0, 170.5, 100.0 + CP.ring_ff_reserve_um2(63) / 20.0])
        before = copy.deepcopy(_bands(p)["wide_i"])
        boxes = CP._core_boxes(p["partition_types"]["a"])
        self.assertEqual([n for n, _ in boxes], ["m0"])                      # cl_* children are not obstacles
        self.assertLess(CP.band_macro_gap(before, boxes)[0], CP.HALO_CLEAR_UM)   # it WOULD be clipped
        new, rep = CP.repair_halo_bands(p, side, ["a"], margin_factor=0.5)
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep if r.get("skipped_hard_ring")], [("a", "wide_i")])
        self.assertEqual([r.get("mode") for r in rep if not r.get("skipped_hard_ring")], [])

    def test_repair_halo_bands_still_clips_a_soft_band(self):
        p, side, _s, _c = _hard_plan(bus="ft1_i")
        bands = _bands(p)
        bands["wide_i"]["rect_um"] = [150.5, 100.0, 170.5, 100.0 + CP.ring_ff_reserve_um2(63) / 20.0]
        p["partition_types"]["b"]["clock"]["landing_contract"]["bands"]["wide_i"]["rect_um"] = \
            list(bands["wide_i"]["rect_um"])
        new, rep = CP.repair_halo_bands(p, side, ["a"], margin_factor=0.5)
        self.assertEqual([(r["bus"], r.get("mode")) for r in rep if not r.get("skipped_hard_ring")],
                         [("wide_i", "clip")])

    def test_fill_failed_bands_skips_and_reports(self):
        p, side, _s, _c = _hard_plan()
        _bands(p)["wide_i"]["placement"] = "FAIL"
        p["partition_types"]["b"]["clock"]["landing_contract"]["bands"]["wide_i"]["placement"] = "FAIL"
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.fill_failed_bands(p, side, ["a"])
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep if r.get("skipped_hard_ring")], [("a", "wide_i")])

    def test_grow_bands_to_need_refuses_loudly_for_a_named_hard_ring_band(self):
        p, side, _s, core = _hard_plan()
        with self.assertRaises(ValueError) as cm:
            CP.grow_bands_to_need(p, {"a": {"wide_i": 5000.0}}, side)
        self.assertIn(core["inst"], str(cm.exception))
        self.assertIn("anchor_hard_bands", str(cm.exception))

    def test_cland_band_fit_run_skips_and_reports(self):
        import cland_band_fit as CBF
        p, side, _s, core = _hard_plan(rect=list(HG_FOOTPRINT))      # the exact form: its own child fills the rect
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CBF.run(p, side, types=r"^a$")
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep["skipped_hard_ring"]], [("a", "wide_i")])
        self.assertEqual([r["bus"] for r in rep["moved"]], [])


class HardenedByTheCoreAlone(unittest.TestCase):
    """the form with NO hard_core flag on the band: the type simply carries cl_<bus>.  MEASURED on C5: only 12 of the
    28 kv3_hg/kv3_hgi records this lane repairs name their child, so a hard_core-only guard misses 16 of them."""

    def tearDown(self):
        CP.BAND_RESERVE = "padded"

    def _p(self, rect=None):
        p, side, sources, core = _hard_plan(rect=rect)
        for tn in ("a", "b"):
            p["partition_types"][tn]["clock"]["landing_contract"]["bands"]["wide_i"].pop("hard_core", None)
        return p, side, sources, core

    def test_the_band_does_not_name_its_child_but_is_still_recognised(self):
        p, _side, _s, core = self._p()
        t = p["partition_types"]["a"]
        b = t["clock"]["landing_contract"]["bands"]["wide_i"]
        self.assertNotIn("hard_core", b)
        self.assertFalse(CP.hard_ring_band(b))                       # the flag alone says nothing
        self.assertTrue(CP.hard_ring_band(b, t, "wide_i"))           # the type carries cl_wide_i
        self.assertEqual([h["inst"] for h in CP.hard_ring_cores(t, "wide_i", b)], [core["inst"]])

    def test_resize_skips_it_too(self):
        p, side, _s, _c = self._p()
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.resize_undersized_bands(p, side, ["a"])
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep if r.get("skipped_hard_ring")], [("a", "wide_i")])

    def test_the_clip_skips_it_too(self):
        p, side, _s, _c = self._p(rect=[150.5, 100.0, 170.5, 100.0 + CP.ring_ff_reserve_um2(63) / 20.0])
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.repair_halo_bands(p, side, ["a"], margin_factor=0.5)
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([(r["type"], r["bus"]) for r in rep if r.get("skipped_hard_ring")], [("a", "wide_i")])

    def test_the_writer_anchors_it_too(self):
        p, _side, sources, core = self._p(rect=list(HG_DRIFTED_RECT))
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        self.assertIsNone(row["hard_core"])
        self.assertEqual(row["inst"], core["inst"])
        self.assertEqual(_bands(new)["wide_i"]["rect_um"], HG_FOOTPRINT)
        self.assertNotIn("hard_core", _bands(new)["wide_i"])          # the repair adds no flag of its own


class SecondCopy(unittest.TestCase):
    """collector_local_sources[<bus>].band is a SECOND COPY of the band record, with its own rect_um and
    max_pin_to_band_hop_um.  KV-AREA-BANDS measured 418 of 418 hardened bands on C5 carrying one and 202 already
    disagreeing with the primary; writing only bands[bus] would recreate this PR's own defect one level down, and
    ADV-BAND-SEAT-ANCHOR cannot see it because it reads bands[] alone."""

    def _p(self, *, sec_rect=None, sec_hop=119.4, rects=None):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT), hop=75.616)
        for tn in ("a", "b"):
            lc = p["partition_types"][tn]["clock"]["landing_contract"]
            band = dict(rect_um=list(sec_rect if sec_rect is not None else [86.94, 557.6485, 143.1, 649.5685]))
            if sec_hop is not None:
                band["max_pin_to_band_hop_um"] = sec_hop
            if rects is not None:
                band["rects_um"] = [list(r) for r in rects]
            lc["collector_local_sources"] = [
                dict(name="other_i", band=dict(rect_um=[1.0, 1.0, 2.0, 2.0]), pin_xy_um=[0.0, 1.0]),
                dict(name="wide_i", xy_um=[0.0, 603.6085], pin_xy_um=[0.0, 603.6085], band=band)]
        return p, side, sources, core

    def test_both_copies_move_together(self):
        p, _side, sources, core = self._p()
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        lc = new["partition_types"]["a"]["clock"]["landing_contract"]
        sec = [s for s in lc["collector_local_sources"] if s["name"] == "wide_i"][0]
        self.assertEqual(sec["band"]["rect_um"], HG_FOOTPRINT)
        self.assertEqual(sec["band"]["rect_um"], _bands(new)["wide_i"]["rect_um"])
        self.assertEqual(sec["band"]["max_pin_to_band_hop_um"], _bands(new)["wide_i"]["max_pin_to_band_hop_um"])
        self.assertEqual(sec["band"]["band_anchored_from_um"], [86.94, 557.6485, 143.1, 649.5685])
        self.assertEqual(row["second_copy_rect_before_um"], [86.94, 557.6485, 143.1, 649.5685])
        self.assertEqual(row["second_copy_rect_after_um"], HG_FOOTPRINT)
        self.assertEqual(row["second_copy_hop_before_um"], 119.4)

    def test_the_pin_record_is_not_rewritten(self):
        """the pin did not move; only the band's record of the macro did"""
        p, _side, sources, _c = self._p()
        before = copy.deepcopy([s for s in p["partition_types"]["a"]["clock"]["landing_contract"]
                                ["collector_local_sources"] if s["name"] == "wide_i"][0])
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        sec = [s for s in new["partition_types"]["a"]["clock"]["landing_contract"]["collector_local_sources"]
               if s["name"] == "wide_i"][0]
        self.assertEqual(sec["pin_xy_um"], before["pin_xy_um"])
        self.assertEqual(sec["xy_um"], before["xy_um"])

    def test_another_buss_second_copy_is_untouched(self):
        p, _side, sources, _c = self._p()
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        other = [s for s in new["partition_types"]["a"]["clock"]["landing_contract"]["collector_local_sources"]
                 if s["name"] == "other_i"][0]
        self.assertEqual(other["band"], dict(rect_um=[1.0, 1.0, 2.0, 2.0]))

    def test_a_multi_rect_second_copy_is_refused_not_left_behind(self):
        p, _side, sources, _c = self._p(rects=[[86.94, 557.6485, 143.1, 649.5685], [0.0, 0.0, 5.0, 5.0]])
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("second copy", row["why"])
        self.assertEqual(_bands(new)["wide_i"], before)          # the primary is not half-repaired either

    def test_a_second_copy_without_a_hop_key_gains_none(self):
        p, _side, sources, _c = self._p(sec_hop=None)
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        sec = [s for s in new["partition_types"]["a"]["clock"]["landing_contract"]["collector_local_sources"]
               if s["name"] == "wide_i"][0]
        self.assertEqual(sec["band"]["rect_um"], HG_FOOTPRINT)
        self.assertNotIn("max_pin_to_band_hop_um", sec["band"])

    def test_a_band_with_no_second_copy_still_repairs(self):
        p, _side, sources, _c = _hard_plan(rect=list(HG_DRIFTED_RECT))
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        self.assertNotIn("second_copy_rect_after_um", row)


class Writer(unittest.TestCase):
    def test_a_drifted_record_is_put_back_on_its_macro(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        b = _bands(new)["wide_i"]
        self.assertEqual(b["rect_um"], HG_FOOTPRINT)
        self.assertEqual(b["band_anchored_from_um"], HG_DRIFTED_RECT)
        self.assertIn("record-to-seat only", b["band_anchor"])
        self.assertTrue(CP.band_is_anchored(b["rect_um"], CP.core_footprint_um(core)))
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED")
        # the size of BOTH records it compared is on the row: it can never mean "nothing to check"
        self.assertEqual(row["macro_wh_um"], [43.632, 217.728])
        self.assertEqual(row["band_wh_um"], [165.024, 53.144])
        self.assertAlmostEqual(row["gap_um"], HG_GAP_UM, places=3)
        self.assertEqual((row["new_gap_um"], row["new_size_delta_um"]), (0.0, 0.0))
        self.assertEqual(row["corroborated_by"], ["work/gen/T/macro_place.tcl", "work/gen/T/kit_plan.json"])

    def test_the_witness_tier_is_carried_and_never_summed(self):
        """KV-AREA-BANDS ruling: a counted DEF and an uncounted build's kit are both real witnesses of where a macro
        was placed, but three builds of kv3_hgi_v5 place the same macro 51.84 um apart, so they are counted APART."""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"]["placed_tier"] = "an uncounted build's kit"
        _new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        self.assertEqual(row["corroborated_tier"], "an uncounted build's kit")
        s = CP.band_anchor_summary(rep)
        self.assertIn("never summed: 1 on an uncounted build's kit", s)

    def test_a_source_with_no_declared_tier_reads_unspecified(self):
        p, side, sources, _c = _hard_plan(rect=list(HG_DRIFTED_RECT))
        _new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual([r for r in rep if r["bus"] == "wide_i"][0]["corroborated_tier"], "unspecified")

    def test_the_two_as_built_files_are_named_in_the_record(self):
        """KV-PV-REBUILD asked for this: a later reader re-derives the rect without re-running the tool"""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"]["band_anchor_sources"],
                         ["work/gen/T/macro_place.tcl", "work/gen/T/kit_plan.json"])

    def test_a_true_hop_over_the_planning_reach_is_reported_not_refused(self):
        """the stale hop described a box no database contains, so refusing would keep the lie"""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT), hop=75.616)
        # put the macro a long way from the W-face pin so the true far-corner hop exceeds the reach
        far = dict(core, origin_um=[320.0, 20.0])
        for tn in ("a", "b"):
            t = p["partition_types"][tn]
            t["hard_cores"] = [h for h in t["hard_cores"] if h["inst"] != core["inst"]] + [copy.deepcopy(far)]
        tr = far["track_offset_um"]
        sources[f"a/{core['inst']}"] = _src(far)
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        self.assertGreater(row["recorded_hop_after_um"], CP.CBC_REACH_UM)
        self.assertAlmostEqual(row["hop_over_reach_um"], round(row["recorded_hop_after_um"] - CP.CBC_REACH_UM, 3))
        self.assertIn("over-reach class", CP.band_anchor_summary(rep))
        self.assertEqual(_bands(new)["wide_i"]["rect_um"][0], round(320.0 + tr[0], 6))

    def test_the_macro_and_every_other_record_are_untouched(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        before = copy.deepcopy(p)
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(new["partition_types"]["a"]["hard_cores"], before["partition_types"]["a"]["hard_cores"])
        self.assertEqual(new["partition_types"]["a"].get("clock", {}).get("taps"),
                         before["partition_types"]["a"].get("clock", {}).get("taps"))
        self.assertEqual(new["partition_types"]["b"], before["partition_types"]["b"])
        for k in ("ft1_i", "monitor_0"):
            self.assertEqual(_bands(new)[k], _bands(before)[k], k)
        self.assertEqual(p, before)                              # the input plan is never mutated

    def test_an_already_anchored_record_is_left_byte_identical(self):
        p, side, sources, core = _hard_plan(rect=list(HG_FOOTPRINT))
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"], before)
        self.assertEqual([r["verdict"] for r in rep if r["bus"] == "wide_i"], ["ANCHORED-ALREADY"])

    def test_the_abutting_form_is_also_left_alone(self):
        w = HG_FOOTPRINT[2] - HG_FOOTPRINT[0]
        abut = [HG_FOOTPRINT[0] - w - 0.54, HG_FOOTPRINT[1], HG_FOOTPRINT[0] - 0.54, HG_FOOTPRINT[3]]
        p, side, sources, core = _hard_plan(rect=abut)
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"]["rect_um"], abut)
        self.assertEqual([r["verdict"] for r in rep if r["bus"] == "wide_i"], ["ANCHORED-ALREADY"])

    def test_no_as_built_source_is_a_refusal_not_a_repair(self):
        p, side, _sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"])
        self.assertEqual(_bands(new)["wide_i"], before)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("corroborates nothing", row["why"])

    def test_an_origin_that_disagrees_with_macro_place_tcl_is_refused(self):
        """the 173 um case: an authoritative size beside a wrong origin"""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"] = _src(core, placed=[core["origin_um"][0] + 173.012, core["origin_um"][1] + 0.012])
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"], before)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("macro_place.tcl", row["why"])
        self.assertIn("173", row["why"])

    def test_corroboration_compares_the_placed_point_not_the_raw_origin(self):
        """a core whose track offset is a whole site, so the two differ by more than the 0.5 um tolerance: the
        as-built file states where the macro IS (origin + track_offset), which is what must be compared"""
        core = dict(HG_CORE, track_offset_um=[2.16, 0.0])
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT), core=core)
        self.assertEqual(sources[f"a/{core['inst']}"]["placed_um"], [43.2 + 2.16, 475.2])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "ANCHORED", row.get("why"))
        self.assertEqual(_bands(new)["wide_i"]["rect_um"][0], 45.36)
        # and the raw origin is NOT what the as-built file states
        sources[f"a/{core['inst']}"]["placed_um"] = [43.2, 475.2]
        _n2, rep2 = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row2 = [r for r in rep2 if r["bus"] == "wide_i"][0]
        self.assertEqual(row2["verdict"], "REFUSED")
        self.assertIn("placed point", row2["why"])

    def test_an_outline_that_disagrees_with_kit_plan_json_is_refused(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"] = _src(core, outline=[core["outline_um"][0], core["outline_um"][1] + 8.64])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("kit_plan.json", row["why"])

    def test_both_numbers_from_one_file_is_refused(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"] = _src(core, placed_src="one/kit_plan.json", outline_src="one/kit_plan.json")
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("separate files", row["why"])

    def test_the_source_builders_own_reason_is_carried_through(self):
        """"no counted database exists for this type" is more informative than a generic no-source message, and it is
        the source builder that knows it (KV-AREA-BANDS: two uncounted hg types are a missing BUILD, not a missing
        file, and must stay refused)"""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"] = dict(absent_reason="no counted database exists for this type (stage1=no, no "
                                                          "odb_sha256, no archived record): the as-built placed point "
                                                          "is a missing build, not a missing file")
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("missing build, not a missing file", row["why"])
        self.assertEqual(_bands(new)["wide_i"], before)

    def test_an_unreadable_as_built_value_is_refused(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        sources[f"a/{core['inst']}"] = _src(core)
        sources[f"a/{core['inst']}"]["placed_um"] = ["43.212", "475.212"]
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("unreadable", row["why"])

    def test_a_multi_rect_band_is_refused(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        for tn in ("a", "b"):
            bs = p["partition_types"][tn]["clock"]["landing_contract"]["bands"]["wide_i"]
            bs["rects_um"] = [list(HG_DRIFTED_RECT), [0.0, 0.0, 10.0, 10.0]]
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"], before)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("rects_um", row["why"])

    def test_an_ambiguous_or_missing_ring_child_is_refused(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        p["partition_types"]["a"]["hard_cores"].append(dict(core, origin_um=[8.64, 8.64]))
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("not unique", row["why"])

        p2, _s, sources2, core2 = _hard_plan(rect=list(HG_DRIFTED_RECT))
        p2["partition_types"]["a"]["hard_cores"] = [h for h in p2["partition_types"]["a"]["hard_cores"]
                                                    if h["inst"] != core2["inst"]]
        new2, rep2 = CP.anchor_hard_bands(p2, ["a"], sources=sources2)
        row2 = [r for r in rep2 if r["bus"] == "wide_i"][0]
        self.assertEqual(row2["verdict"], "REFUSED")
        self.assertIn("0 hard_cores[] rows", row2["why"])

    def test_a_recorded_hop_is_recomputed_from_the_new_rect(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT), hop=75.616)
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        import cland_band_fit as CBF
        lc = new["partition_types"]["a"]["clock"]["landing_contract"]
        pxy = CBF.pin_xy(new["partition_types"]["a"], lc, "wide_i")
        self.assertIsNotNone(pxy)
        b = _bands(new)["wide_i"]
        self.assertAlmostEqual(b["max_pin_to_band_hop_um"], round(CBF.hop(HG_FOOTPRINT, pxy), 3))
        self.assertNotEqual(b["max_pin_to_band_hop_um"], 75.616)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["recorded_hop_before_um"], 75.616)
        self.assertEqual(row["recorded_hop_after_um"], b["max_pin_to_band_hop_um"])

    def test_a_recorded_hop_with_no_readable_pin_is_refused_not_left_stale(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT), hop=75.616)
        for tn in ("a", "b"):            # take the bus geometry and the pin list away
            t = p["partition_types"][tn]
            t["buses"] = []
            t["clock"]["landing_contract"]["pins"] = []
            t.pop("_cland_geom", None)
        before = copy.deepcopy(_bands(p)["wide_i"])
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual(_bands(new)["wide_i"], before)
        row = [r for r in rep if r["bus"] == "wide_i"][0]
        self.assertEqual(row["verdict"], "REFUSED")
        self.assertIn("pin is not readable", row["why"])

    def test_a_band_with_no_hop_key_gains_none(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        _bands(p)["wide_i"].pop("max_pin_to_band_hop_um", None)
        p["partition_types"]["b"]["clock"]["landing_contract"]["bands"]["wide_i"].pop("max_pin_to_band_hop_um", None)
        new, _rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertNotIn("max_pin_to_band_hop_um", _bands(new)["wide_i"])

    def test_examining_nothing_raises_instead_of_passing(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        with self.assertRaises(ValueError) as cm:
            CP.anchor_hard_bands(p, ["a"], sources=sources, buses=["a/not_a_bus"])
        self.assertIn("found 0 hardened landing bands in scope", str(cm.exception))
        soft, _side = R._plan()
        with self.assertRaises(ValueError):
            CP.anchor_hard_bands(soft, ["a"], sources=sources)     # no hardened band at all

    def test_only_the_named_type_and_bus_are_touched(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        before = copy.deepcopy(p)
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources, buses=["a/wide_i"])
        self.assertEqual([(r["type"], r["bus"]) for r in rep], [("a", "wide_i")])
        self.assertEqual(new["partition_types"]["b"], before["partition_types"]["b"])

    def test_the_summary_counts_every_verdict(self):
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        _new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        s = CP.band_anchor_summary(rep)
        self.assertIn("1 re-anchored", s)
        self.assertIn("0 REFUSED", s)
        self.assertIn("1 measured against their ring child", s)
        self.assertIn("0 unreadable", s)

    def test_the_summary_separates_unreadable_from_measured(self):
        """a hardened band whose own records cannot be read is counted apart from one that was measured"""
        p, side, sources, core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        p["partition_types"]["a"]["hard_cores"] = [h for h in p["partition_types"]["a"]["hard_cores"]
                                                   if h["inst"] != core["inst"]]
        _new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        s = CP.band_anchor_summary(rep)
        self.assertIn("1 hardened landing band(s) in scope", s)
        self.assertIn("0 measured against their ring child", s)
        self.assertIn("1 unreadable", s)
        self.assertIn("1 REFUSED", s)


class ZeroArea(unittest.TestCase):
    def test_a_zero_or_negative_area_band_is_refused_and_left_alone(self):
        """review of #116: the zero-area refusal was inert (removing it left every test green)"""
        for rect in ([10.0, 10.0, 10.0, 50.0], [10.0, 10.0, 5.0, 50.0], [10.0, 10.0, 50.0, 10.0]):
            p, _side, sources, _core = _hard_plan(rect=list(rect))
            before = copy.deepcopy(_bands(p)["wide_i"])
            new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
            row = [r for r in rep if r["bus"] == "wide_i"][0]
            self.assertEqual(row["verdict"], "REFUSED", rect)
            self.assertIn("zero or negative area", row["why"])
            self.assertEqual(_bands(new)["wide_i"], before)


class OutputIsReadableByTheNextTool(unittest.TestCase):
    """review of #116: the repaired plan tripped col_occupancy.UnmodelledKey, because the writer puts band_anchored_from_um in
    collector_local_sources[]/band (the second copy) and only bands/* was registered."""

    def _repaired(self):
        p, _side, sources, _core = SecondCopy("test_both_copies_move_together")._p()
        new, rep = CP.anchor_hard_bands(p, ["a"], sources=sources)
        self.assertEqual([r["verdict"] for r in rep if r["bus"] == "wide_i"], ["ANCHORED"])
        return p, new

    def test_check_keys_accepts_the_input_and_the_writers_output(self):
        import col_occupancy as CO
        p, new = self._repaired()
        CO.check_keys(p["partition_types"]["a"])            # control: the input is clean, so only the writer can trip it
        CO.check_keys(new["partition_types"]["a"])           # raised UnmodelledKey for collector_local_sources[]/band/...

    def test_every_key_the_writer_adds_is_registered(self):
        """not just the one that was found: any coordinate-bearing key the repair ADDS anywhere in the type must be modelled"""
        import col_occupancy as CO
        p, new = self._repaired()
        added = set(CO.coord_paths(new["partition_types"]["a"])) - set(CO.coord_paths(p["partition_types"]["a"]))
        self.assertTrue(added, "the repair adds history keys; if it adds none this test is vacuous")
        unmodelled = sorted("/".join(k) for k in added if not any(CO._match(k, q) for q in CO.REGISTRY))
        self.assertEqual(unmodelled, [])

    def test_the_second_copy_history_key_is_registered_as_history(self):
        import col_occupancy as CO
        key = "clock/landing_contract/collector_local_sources[]/band/band_anchored_from_um"
        hits = [q for q in CO.REGISTRY if CO._match(tuple(key.split("/")), q)]
        self.assertTrue(hits, key)


class CliWritesSafely(unittest.TestCase):
    """clock_landing_plan.py anchor-bands: never overwrite the input, never leave a partly repaired plan behind a refusal"""

    def setUp(self):
        import json
        import tempfile
        self.d = Path(tempfile.mkdtemp(prefix="anchor_cli_"))
        p, _side, sources, _core = _hard_plan(rect=list(HG_DRIFTED_RECT))
        self.plan = self.d / "plan.json"
        self.plan.write_text(json.dumps(p))
        self.src = self.d / "sources.json"
        self.src.write_text(json.dumps(sources))
        self.out = self.d / "out.json"

    def tearDown(self):
        import shutil
        shutil.rmtree(self.d, ignore_errors=True)

    def _run(self, *extra, plan=None, out=None):
        import subprocess
        cmd = [sys.executable, str(Path(CP.__file__)), "anchor-bands", str(plan or self.plan), "--types", "a",
               "--sources", str(self.src), "--out", str(out or self.out), *extra]
        return subprocess.run(cmd, capture_output=True, text=True, cwd=str(self.d))

    def _sha(self, p):
        import hashlib
        return hashlib.sha256(Path(p).read_bytes()).hexdigest()

    def test_a_good_run_writes_the_output_and_leaves_the_input_alone(self):
        before = self._sha(self.plan)
        r = self._run()
        self.assertEqual(r.returncode, 0, r.stderr[-400:] + r.stdout[-400:])
        self.assertEqual(self._sha(self.plan), before)
        self.assertTrue(self.out.exists() and Path(str(self.out) + ".receipt.json").exists())

    def test_out_equal_to_the_input_is_refused_and_the_plan_is_untouched(self):
        before = self._sha(self.plan)
        r = self._run(out=self.plan)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn("same file", r.stderr + r.stdout)
        self.assertEqual(self._sha(self.plan), before)
        self.assertFalse(Path(str(self.plan) + ".receipt.json").exists())

    def test_out_that_reaches_the_input_by_a_symlink_or_hard_link_is_refused(self):
        import os
        before = self._sha(self.plan)
        link, hard = self.d / "l.json", self.d / "h.json"
        os.symlink(self.plan, link)
        os.link(self.plan, hard)
        for o in (link, hard):
            r = self._run(out=o)
            self.assertNotEqual(r.returncode, 0, o)
            self.assertEqual(self._sha(self.plan), before)

    def _plan_with_one_refusal(self):
        """the good band plus a second hardened band whose as-built source is missing, so it refuses"""
        import json
        p = json.loads(self.plan.read_text())
        for tn in ("a", "b"):
            t = p["partition_types"][tn]
            core = copy.deepcopy([h for h in t["hard_cores"] if h["inst"] == "cl_wide_i"][0])
            core["inst"] = "cl_other_i"
            t["hard_cores"].append(core)
            t["clock"]["landing_contract"]["bands"]["other_i"] = dict(
                t["clock"]["landing_contract"]["bands"]["wide_i"], hard_core="cl_other_i")
        self.plan.write_text(json.dumps(p))

    def test_a_refusal_exits_1_and_writes_no_output_plan(self):
        self._plan_with_one_refusal()
        r = self._run()
        self.assertEqual(r.returncode, 1, r.stderr[-400:] + r.stdout[-400:])
        self.assertIn("REFUSED", r.stdout)
        self.assertFalse(self.out.exists(), "a refused run must not leave a partly repaired candidate plan behind")
        self.assertFalse(Path(str(self.out) + ".receipt.json").exists())

    def test_allow_partial_is_the_explicit_way_to_keep_the_repaired_bands(self):
        self._plan_with_one_refusal()
        r = self._run("--allow-partial")
        self.assertEqual(r.returncode, 1, r.stderr[-400:] + r.stdout[-400:])    # still a non-zero exit: a refusal happened
        self.assertTrue(self.out.exists())
        self.assertIn("\"partial\": true", Path(str(self.out) + ".receipt.json").read_text())


if __name__ == "__main__":
    unittest.main()
