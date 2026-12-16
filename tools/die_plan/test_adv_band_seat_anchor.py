"""ADV-BAND-SEAT-ANCHOR (KV-AREA-BANDS 12-16): the sound shape passes, and the three real defect
shapes measured in plan_row_KV-AREA-C5 (sha 8357b39a47656d5b) fire.

The pass case is kv3_hg's own sound record cl_i_slg_Q_N_krsp, byte-for-byte: band
[86.94, 175.5, 130.14, 394.524] against origin [43.2, 175.5] + track offset 0.012 + outline
[43.2, 219.024], i.e. a same-size strip abutting the macro with the 0.528 um track gap.
The mutants are kv3_hg/ft2_i (band 1026.076 um away after a halo clip), an MX-oriented child whose
band abuts correctly (must NOT fire: the strip sits below the macro, not beside it), and the
unreadable/zero cases.
"""
import copy
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import adv_band_seat_anchor as A  # noqa: E402


def plan():
    hg = {
        "outline_um": [3818.88, 1520.64],
        "hard_cores": [
            # sound: R0, strip abutting on the right, 0.528 um track gap
            {"inst": "cl_i_slg_Q_N_krsp", "orient": "R0", "origin_um": [43.2, 175.5],
             "outline_um": [43.2, 219.024], "track_offset_um": [0.012, 0.012]},
            # sound: MX, strip abutting below the macro
            {"inst": "cl_i_astk_Q__u_strip_u_strip_u_ctl_qo", "orient": "MX",
             "origin_um": [509.76, 1200.96], "outline_um": [92.88, 55.296],
             "track_offset_um": [0.012, 0.012]},
            # broken: the band was clipped clear of a macro placement halo and never followed
            {"inst": "cl_ft2_i", "orient": "R0", "origin_um": [43.2, 475.2],
             "outline_um": [43.632, 217.728], "track_offset_um": [0.012, 0.012]},
        ],
        "clock": {"landing_contract": {"bands": {
            "i_slg_Q_N_krsp": {"width": 1062, "rect_um": [86.94, 175.5, 130.14, 394.524]},
            "i_astk_Q__u_strip_u_strip_u_ctl_qo": {
                "width": 572, "rect_um": [509.76, 1145.124, 602.64, 1200.42]},
            "ft2_i": {"width": 1056, "rect_um": [393.12, 1412.74, 558.144, 1465.884],
                      "halo_repair": "clip",
                      "placement": "PROPOSED legal macro-free band; mapped anchoring pending"},
        }}},
    }
    return {"partition_types": {"kv3_hg": hg}}


def test_sound_records_pass_and_the_clipped_one_fires():
    out = A.findings(plan(), "p.json")
    anchor = [x for x in out if x.startswith("WARN ADV-BAND-SEAT-ANCHOR anchor")]
    assert len(anchor) == 1, anchor
    assert "kv3_hg ft2_i" in anchor[0]
    assert "does not abut (gap 1026.076 um)" in anchor[0]
    assert "halo_repair='clip'" in anchor[0]
    assert not any(x.startswith("WARN ADV-BAND-SEAT-ANCHOR unreadable") for x in out)
    assert out[-1] == ("WARN ADV-BAND-SEAT-ANCHOR summary: 3 hardened landing band(s) examined, "
                       "1 not anchored to their ring child, 0 unreadable or zero-area")


def test_same_place_wrong_size_fires():
    p = copy.deepcopy(plan())
    b = p["partition_types"]["kv3_hg"]["clock"]["landing_contract"]["bands"]["i_slg_Q_N_krsp"]
    b["rect_um"] = [86.94, 175.5, 130.14, 300.0]          # abuts, but no longer the macro's height
    out = A.findings(p, "p.json")
    anchor = [x for x in out if x.startswith("WARN ADV-BAND-SEAT-ANCHOR anchor")]
    assert any("i_slg_Q_N_krsp" in x and "size differs by 94.524 um" in x for x in anchor)


def test_unreadable_and_zero_area_are_per_band_fails():
    p = copy.deepcopy(plan())
    bands = p["partition_types"]["kv3_hg"]["clock"]["landing_contract"]["bands"]
    bands["i_slg_Q_N_krsp"]["rect_um"] = None                       # unreadable
    bands["i_astk_Q__u_strip_u_strip_u_ctl_qo"]["rect_um"] = [1.0, 2.0, 1.0, 9.0]   # zero width
    del bands["ft2_i"]                                              # no band record at all
    out = A.findings(p, "p.json")
    fails = [x for x in out if x.startswith("WARN ADV-BAND-SEAT-ANCHOR unreadable")]
    assert any("no readable rect_um" in x for x in fails)
    assert any("zero-area record" in x for x in fails)
    assert any("has no band record to compare" in x for x in fails)
    # nothing was examinable, so the zero-input FAIL fires too
    assert any("no hardened landing band could be examined" in x for x in fails)
    assert out[-1].endswith("0 hardened landing band(s) examined, 0 not anchored to their ring "
                            "child, 4 unreadable or zero-area")


def test_plan_with_no_hardened_children_fails_on_zero():
    out = A.findings({"partition_types": {"kv3_pc_v3": {"outline_um": [100.0, 100.0]}}}, "p.json")
    assert any("no hardened landing band could be examined" in x for x in out)


def test_both_families_conventions_pass():
    """Two conventions exist and the check must assume neither.

    KV-PV-REBUILD measured the C5 base on records neither lane had touched: of 200 hardened PV
    bands, 170 are rect == origin_um + outline_um EXACTLY, with the 0.012 um track offset
    excluded; of 134 hardened hg bands, 39 are that same exact form and 65 are a same-size strip
    abutting the footprint (macro width or height plus the 0.528-0.552 um track gap), the side
    varying with the entry face. A checker that demanded rect == footprint would flag the 65 sound
    abutting hg records; one that demanded abutment would flag the 170 sound exact PV ones.
    Same-size-and-within-1-um-of-touching accepts both: an exact record overlaps its footprint, so
    its gap is 0.
    """
    pv = {"outline_um": [1000.0, 1000.0],
          "hard_cores": [{"inst": "cl_i_vport_E_N_vo_d1", "orient": "R0",
                          "origin_um": [100.0, 200.0], "outline_um": [50.0, 80.0],
                          "track_offset_um": [0.012, 0.012]}],
          "clock": {"landing_contract": {"bands": {
              "i_vport_E_N_vo_d1": {"width": 48, "rect_um": [100.0, 200.0, 150.0, 280.0]}}}}}
    out = A.findings({"partition_types": {"kv3_pv_v4n": pv}}, "p.json")
    assert out == [], out                                   # exact form: gap 0, nothing flagged
    # and the abutting form, from the same plan, is accepted by the same test
    out = A.findings(plan(), "p.json")
    assert not any("i_slg_Q_N_krsp" in x or "u_ctl_qo" in x for x in out)


def test_registered_report_only():
    import plan_advisory
    assert ("BAND-SEAT-ANCHOR", "adv_band_seat_anchor") in plan_advisory.CHECKS
    assert "BAND-SEAT-ANCHOR" not in getattr(plan_advisory, "PARENT_CHECKS", ())
    # every line this check emits is a WARN: owner rule 9, a static precheck is advisory unless it
    # proves the run cannot route, and a stale band record does not stop a route.
    assert not any(x.startswith("FAIL ") or x.startswith("FINDING ")
                   for x in A.findings(plan(), "p.json"))


def test_rotated_orientation_swaps_the_footprint():
    p = copy.deepcopy(plan())
    hc = p["partition_types"]["kv3_hg"]["hard_cores"][0]
    hc["orient"] = "R90"                     # 43.2 x 219.024 becomes 219.024 x 43.2
    out = A.findings(p, "p.json")
    assert any("i_slg_Q_N_krsp" in x and "219.024x43.200 um" in x
               for x in out if x.startswith("WARN ADV-BAND-SEAT-ANCHOR anchor"))
