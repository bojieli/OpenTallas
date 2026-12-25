"""ADV-BAND-SEAT-ANCHOR (KV-AREA-BANDS 12-16; WARN only, never a gate): a hardened clock-landing
band's record must still agree with the ring-child macro the kit actually places.

Why.  For a hardened landing child (`hard_cores[].inst == "cl_<bus>"`) the kit places the macro from
`origin_um` + `track_offset_um` via macro_place.tcl, and the band record
(`clock.landing_contract.bands[<bus>]`) is a strip of the SAME SIZE abutting that footprint -- the
track pitch leaves a 0.528-0.552 um gap.  67 of the 80 hardened children of the 12 kv3_hg types of
plan_row_KV-AREA-C5 (sha 8357b39a47656d5b) obey it.  13 do not: their record sits 162.85-1026.08 um
from the macro, and the whole plan carries 57 such records.  Measured on the counted databases,
kv3_hg/ft2_i's macro is placed at (43.212, 475.212), 43 um from its own W-face pins, while the band
record points at [393.12, 1412.74, 558.144, 1465.884] -- so the recorded band, and the
`max_pin_to_band_hop_um` derived from it, describe geometry that is in no database.

Cause, from the records' own history: every one of the 13 carries `halo_repair="clip"` and none of
the 67 sound ones does.  kv3_hg/ft2_i went from `resized_from_um` [17.28, 571.32, 313.2, 644.76]
(beside its macro, correct) to the KV-CLAND-BAND resize that "clipped [it] clear of the macro
placement halo", and nothing moved it back.  The clip step has no move-the-band-with-it half, and
clock_landing_plan's own reseat passes cannot catch it because they skip every band that has a
`hard_core`.  `placement` is no help either: all 80, sound and broken alike, record
"PROPOSED legal macro-free band; mapped anchoring pending".

Unlike the pin-to-band hop, this test has no tolerance to argue about: the band and its macro are
two records of one object, so same size (to SIZE_TOL_UM) and abutting (to ABUT_TOL_UM) is the whole
of it.  Both tolerances come from the 1.08 um placement grid, and every sound record passes while
every broken one misses by 160 um or more.

ONE WRITER, ONE LATTICE -- so the test must not demand either resulting form (the framing and the
census are KV-PV-REBUILD's, 12-16, measured on the C5 base).  Of 200 hardened PV bands 170 record
the rect as `origin_um + outline_um` EXACTLY, with the 0.012 um track offset excluded; of 134
hardened hg bands 39 are that exact form and 65 are the abutting strip, in six recurring offsets
that are each a macro width or height plus the 0.528-0.552 um track gap.  These are not two
conventions: they are the one rule below meeting different macro widths.  A check that demanded
`rect == footprint` would flag the 65 sound abutting records, and one that demanded abutment would
flag the 170 sound exact ones.  Same size and within ABUT_TOL_UM of touching accepts both, because
an exact record overlaps its footprint and so has gap 0.

**pin_xy_um IS NOT PART OF THIS DEFECT AND MUST NOT BE REWRITTEN BY A REPAIR OF IT.**  The
collector_local_source also carries `pin_xy_um` / `xy_um`, and on every drifted hg band those are SOUND -- kv3_hg
ft2_i's is [0.0, 603.6085], the W face, inside its macro's own y span.  A repair that rewrites the pin because the PV
frame-cut repair had to is corrupting a correct record; there the cut had moved the pin, here nothing did.  Check it,
leave it alone.

DRIFT AND REACH ARE INDEPENDENT CLASSES AND THIS CHECK COUNTS ONLY DRIFT.  A band can name a site
60 um from its own macro and still land well inside the clock's reach, and a band 1,200 um out of
reach can have its rect and macro in perfect agreement.  Measured both ways: of the five drifted PV
records in P9's rebuild set, four sit at gaps of 27-60 um on bands comfortably in reach, while the
13 hg bands that ARE over reach with a sound record are the ones whose macro and rect agree
exactly.  So never add this check's count to an over-reach count: they are different defects with
different repairs, and a reader given one number will take them for one defect.

Note the abutment is EMERGENT, not written: `hard_ring_seat.py:439` is the only place a band ever
gets its `hard_core` field, and `hard_ring_seat.seat()` places the MACRO at "least shift from the
band centre on the lattice", leaving `rect_um` untouched.  No function writes a band beside a
macro, so a drifted record cannot be repaired by re-deriving the rect from a generator -- and
re-seating the macro instead is not a repair either, because `_seat_pass` appends a name-keyed
`clock.taps` row (`core_tap_row`) and name-keyed records follow tap names.
"""

SIZE_TOL_UM = 0.5
ABUT_TOL_UM = 1.0
ROT = ("R90", "R270", "MXR90", "MYR90")


def footprint(h):
    """the macro's placed box, as macro_place.tcl places it: origin + track offset + outline"""
    x, y = h["origin_um"][:2]
    tx, ty = (h.get("track_offset_um") or [0.0, 0.0])[:2]
    w, ht = h["outline_um"][:2]
    if h.get("orient", "R0") in ROT:
        w, ht = ht, w
    return [x + tx, y + ty, x + tx + w, y + ty + ht]


def gap_um(a, b):
    """Manhattan distance between two boxes; 0 when they touch or overlap"""
    return max(a[0] - b[2], b[0] - a[2], 0.0) + max(a[1] - b[3], b[1] - a[3], 0.0)


def _size(r):
    return r[2] - r[0], r[3] - r[1]


def source_band(lc, bus):
    """the SECOND copy of a band record: collector_local_sources[<bus>].band, looked up BY NAME.

    A hardened band is recorded twice -- `clock.landing_contract.bands[<bus>]` and the `band` dict of the
    collector_local_source of the same name -- and each copy carries its own `rect_um` and
    `max_pin_to_band_hop_um`.  A tool reading one copy gets a different answer from a tool reading the other, so a
    repair that moves only the primary leaves the defect one level down.  MEASURED on C5: 418 of 418 hardened bands
    have the second copy, and 203 of them already record a DIFFERENT hop between the two.
    """
    for s in (lc.get("collector_local_sources") or []):
        if isinstance(s, dict) and s.get("name") == bus:
            b = s.get("band")
            return b if isinstance(b, dict) else None
    return None


def _readable_rect(r):
    return (isinstance(r, (list, tuple)) and len(r) == 4
            and all(isinstance(v, (int, float)) for v in r))


# a band record that CLAIMS to have been re-anchored carries the provenance of whatever did it.  A finding on such a
# record is the strongest line this check can emit -- the record says it was repaired and it is not -- so they are
# marked and counted apart from records that make no claim.  Generic on purpose: any repair that leaves provenance
# behind is checked against its own claim, no repair tool is named here.
CLAIM_KEYS = ("band_anchor", "band_anchored_from_um", "band_anchor_repair", "band_anchor_sources")


def _claims_repair(*records):
    return any(isinstance(r, dict) and any(k in r for k in CLAIM_KEYS) for r in records)


def _claim_tag(*records):
    return "-CLAIMED" if _claims_repair(*records) else ""


def check_anchor(raw):
    """(lines, examined): one line per hardened landing band that cannot be read or does not agree"""
    out = []
    examined = 0
    for tn, t in sorted((raw.get("partition_types") or {}).items()):
        if not isinstance(t, dict):
            continue
        lc = ((t.get("clock") or {}).get("landing_contract")) or {}
        bands = lc.get("bands") or {}
        for h in (t.get("hard_cores") or []):
            if not isinstance(h, dict):
                continue
            inst = h.get("inst") or ""
            if not inst.startswith("cl_"):
                continue
            bus = inst[3:]
            b = bands.get(bus)
            if not isinstance(b, dict):
                out.append(f"FAIL BAND-SEAT-ANCHOR {tn} {bus}: hard landing child {inst} has no "
                           f"band record to compare")
                continue
            rect = b.get("rect_um")
            if not (isinstance(rect, (list, tuple)) and len(rect) == 4
                    and all(isinstance(v, (int, float)) for v in rect)):
                out.append(f"FAIL BAND-SEAT-ANCHOR {tn} {bus}: band has no readable rect_um "
                           f"({rect!r})")
                continue
            if not (isinstance(h.get("origin_um"), (list, tuple)) and len(h["origin_um"]) >= 2
                    and isinstance(h.get("outline_um"), (list, tuple)) and len(h["outline_um"]) >= 2):
                out.append(f"FAIL BAND-SEAT-ANCHOR {tn} {bus}: {inst} has no readable origin_um / "
                           f"outline_um")
                continue
            fp = footprint(h)
            fw, fh = _size(fp)
            rw, rh = _size(rect)
            if min(fw, fh) <= 0 or min(rw, rh) <= 0:
                out.append(f"FAIL BAND-SEAT-ANCHOR {tn} {bus}: zero-area record "
                           f"(band {rw:.3f}x{rh:.3f} um, macro {fw:.3f}x{fh:.3f} um)")
                continue
            examined += 1
            g = gap_um(rect, fp)
            dsz = max(abs(rw - fw), abs(rh - fh))
            if dsz > SIZE_TOL_UM or g > ABUT_TOL_UM:
                why = []
                if dsz > SIZE_TOL_UM:
                    why.append(f"size differs by {dsz:.3f} um")
                if g > ABUT_TOL_UM:
                    why.append(f"does not abut (gap {g:.3f} um)")
                out.append(
                    f"FINDING BAND-SEAT-ANCHOR{_claim_tag(b, source_band(lc, bus))} {tn} {bus}: "
                    f"band {rw:.3f}x{rh:.3f} um at {list(rect)} "
                    f"vs its ring child {inst} {fw:.3f}x{fh:.3f} um at "
                    f"[{fp[0]:.3f}, {fp[1]:.3f}, {fp[2]:.3f}, {fp[3]:.3f}] -- " + "; ".join(why)
                    + (f"; the band records halo_repair={b['halo_repair']!r}"
                       if b.get("halo_repair") else ""))

            # --- the SECOND copy of the same record, which a repair of bands[] alone leaves behind
            sb = source_band(lc, bus)
            if sb is None:
                continue
            srect = sb.get("rect_um")
            if not _readable_rect(srect):
                if srect is not None:
                    out.append(f"FAIL BAND-SEAT-ANCHOR-COPY {tn} {bus}: the collector_local_sources "
                               f"copy of this band has no readable rect_um ({srect!r})")
                continue
            sw, sh = _size(srect)
            if min(sw, sh) <= 0:
                out.append(f"FAIL BAND-SEAT-ANCHOR-COPY {tn} {bus}: the collector_local_sources copy "
                           f"is zero-area ({sw:.3f}x{sh:.3f} um)")
                continue
            sg = gap_um(srect, fp)
            sdsz = max(abs(sw - fw), abs(sh - fh))
            if sdsz > SIZE_TOL_UM or sg > ABUT_TOL_UM:
                swhy = []
                if sdsz > SIZE_TOL_UM:
                    swhy.append(f"size differs by {sdsz:.3f} um")
                if sg > ABUT_TOL_UM:
                    swhy.append(f"does not abut (gap {sg:.3f} um)")
                out.append(
                    f"FINDING BAND-SEAT-ANCHOR-COPY{_claim_tag(b, sb)} {tn} {bus}: "
                    f"the collector_local_sources copy of "
                    f"this band is {sw:.3f}x{sh:.3f} um at {list(srect)} against the same ring child "
                    f"{inst} at [{fp[0]:.3f}, {fp[1]:.3f}, {fp[2]:.3f}, {fp[3]:.3f}] -- "
                    + "; ".join(swhy))
            if list(srect) != list(rect):
                hops = ""
                if sb.get("max_pin_to_band_hop_um") != b.get("max_pin_to_band_hop_um"):
                    hops = (f", and a different max_pin_to_band_hop_um "
                            f"({b.get('max_pin_to_band_hop_um')} vs "
                            f"{sb.get('max_pin_to_band_hop_um')})")
                out.append(
                    f"FINDING BAND-SEAT-ANCHOR-SPLIT{_claim_tag(b, sb)} {tn} {bus}: "
                    f"the two copies of this band record "
                    f"different boxes -- bands[{bus}] {list(rect)} vs collector_local_sources "
                    f"{list(srect)}{hops}; whichever a tool reads decides the answer it gets")
    if examined == 0:
        out.append("FAIL BAND-SEAT-ANCHOR: no hardened landing band could be examined in this plan "
                   "(zero inputs: a check that examines nothing cannot pass)")
    return out, examined


def findings(raw, plan_path=None, tree=None, **_kw):
    """WARN ADV-BAND-SEAT-ANCHOR lines, in four tiers that are SEPARATE COUNTS and must not be added:

    unreadable  a record that cannot be read or is zero-area (the FAIL tier)
    anchor      bands[<bus>] does not agree with its ring child
    copy        the collector_local_sources copy of the same band does not agree with it
    split       the two copies of one band record disagree with EACH OTHER

    A band can appear in more than one tier -- on C5, 60 bands are in all three finding tiers at once -- so the tiers
    overlap by construction and the summary reports them apart.  MEASURED on C5: 418 examined, 69 anchor, 201 copy,
    202 split, 0 unreadable.  137 of the copy findings have a PERFECTLY SOUND primary, so a check reading bands[]
    alone sees neither them nor the split -- which is why this gate could not be the acceptance evidence for a repair
    of bands[] alone until it read both copies.
    """
    lines, examined = check_anchor(raw)
    out = []
    claimed = 0
    for ln in lines:
        head, rest = ln.split(" ", 1)
        name, rest = (rest.split(" ", 1) + [""])[:2] if " " in rest else (rest, "")
        claim = name.endswith("-CLAIMED")
        base = name[:-len("-CLAIMED")] if claim else name       # _claim_tag appends -CLAIMED AFTER -COPY / -SPLIT
        tier = ("unreadable" if head == "FAIL" else
                "split" if base.endswith("-SPLIT") else
                "copy" if base.endswith("-COPY") else "anchor")
        if claim:
            tier += " on-a-record-that-claims-repair"
            claimed += 1
        out.append(f"WARN ADV-BAND-SEAT-ANCHOR {tier} {rest}".rstrip())
    if out or examined:       # a clean plan still reports the size examined: a zero with no denominator proves nothing
        n = {k: sum(x.startswith(f"WARN ADV-BAND-SEAT-ANCHOR {k} ")
                    or x.startswith(f"WARN ADV-BAND-SEAT-ANCHOR {k}:")
                    or x.startswith(f"WARN ADV-BAND-SEAT-ANCHOR {k} on-a-record") for x in out)
             for k in ("unreadable", "anchor", "copy", "split")}
        out.append(f"WARN ADV-BAND-SEAT-ANCHOR summary: {examined} hardened landing band(s) "
                   f"examined; {n['anchor']} not anchored to their ring child, {n['copy']} whose "
                   f"collector_local_sources copy is not anchored, {n['split']} whose two copies "
                   f"disagree with each other, {n['unreadable']} unreadable or zero-area; "
                   f"{claimed} of those finding(s) are on records that CLAIM to have been "
                   f"re-anchored. These are SEPARATE, OVERLAPPING COUNTS: do not add them, and do "
                   f"not add any of them to an over-reach count")
    return out
