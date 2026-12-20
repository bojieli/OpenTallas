"""Reduced S81 check_drc regressions for the diagnostic grid guard."""
import random
import sys
from dataclasses import replace
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent))
import drc_clip_grid as G  # noqa: E402

SOURCE = """UNITS DISTANCE MICRONS 1000 ;
DIEAREA ( 0 0 ) ( 345600 216000 ) ;
GCELLGRID X 0 DO 606 STEP 570 ;
GCELLGRID Y 0 DO 378 STEP 570 ;
"""
M4 = """violation type: Lef58EolKeepOut
    srcs: net:net1166 net:net14326
    bbox = (297.2600, 209.1600) - (297.2600, 209.1840) on Layer M4
"""
WIDTH = """violation type: Min Width
    srcs: net:net14326
    bbox = (297.2450, 209.1840) - (297.2610, 209.2080) on Layer M4
"""
REF = G.read_grid(SOURCE.splitlines())
CLIP = REF.crop((286140, 198930, 306660, 215460))


def test_m4_geometry_and_marker_replay():
    assert list(CLIP.statements()) == ["GCELLGRID X 287280 DO 34 STEP 570 ;",
                                       "GCELLGRID Y 199500 DO 28 STEP 570 ;"]
    reversed_sources = M4.replace("net:net1166 net:net14326", "net:net14326 net:net1166")
    assert G.audit(REF, CLIP, CLIP, M4, WIDTH + reversed_sources) == 1


@pytest.mark.parametrize("axis", [0, 1])
@pytest.mark.parametrize("offset", range(1, 8))
def test_phase_sweep(axis, offset):
    axes = list(CLIP.axes)
    a = axes[axis]
    axes[axis] = G.Axis(a.start + offset * 570, a.count - offset, 570)
    changed = replace(CLIP, axes=tuple(axes))
    with pytest.raises(ValueError, match="changed"):
        G.audit(REF, CLIP, changed, M4, M4)
    if offset < 7:
        with pytest.raises(ValueError, match="phase"):
            G.audit(REF, changed, changed, M4, M4)
    else:
        assert G.audit(REF, changed, changed, M4, M4) == 1


@pytest.mark.parametrize("targets,observed", [
    ("", ""), (WIDTH, WIDTH), (M4, ""), (M4, WIDTH), (M4, M4 + M4), (M4 + M4, M4),
    (M4, M4.replace("net1166", "net1167")), (M4, M4.replace("M4", "M5")),
    (M4, M4.replace("297.2600", "297.2610")), (M4, M4.replace("297.2600", "297.2601")), (M4, M4 + "truncated"),
    (M4, M4.replace("297.2600", "297.26000000000000000000000000000001")),
    (M4.replace("297.2600", "0.0000"), M4.replace("297.2600", "0.0000")),
])
def test_reject_inadequate_controls(targets, observed):
    with pytest.raises(ValueError):
        G.audit(REF, CLIP, CLIP, targets, observed)


@pytest.mark.parametrize("source", [
    SOURCE.replace("1000", "2000"), SOURCE.replace("STEP 570", "STEP 0"),
    SOURCE.replace("Y 0", "X 0"), SOURCE.replace("DO 606", "DO 999"),
    SOURCE + "GCELLGRID Y 1 DO 377 STEP 570 ;", SOURCE.replace("DO 378", "DO 1"),
    SOURCE.replace("DIEAREA", "# DIEAREA"), SOURCE.replace("STEP 570", "STEP"),
])
def test_reject_unsupported_grid(source):
    with pytest.raises(ValueError):
        G.read_grid(source.splitlines())


def test_m2_m6_plans():
    cases = [
        ((302400, 108000), (530, 189), (131100, 22800, 151620, 43320), (131670, 35), (23940, 34)),
        ((295920, 444960), (519, 780), (193800, 416100, 250800, 436050), (195510, 97), (418950, 30)),
    ]
    for dims, counts, clip, x, y in cases:
        ref = G.Grid((0, 0, *dims), tuple(G.Axis(0, n, 570) for n in counts))
        assert ref.crop(clip).axes == (G.Axis(*x, 570), G.Axis(*y, 570))


def test_grid_boundaries():
    with pytest.raises(ValueError, match="insufficient"):
        REF.crop((100, 100, 4100, 4100))
    with pytest.raises(ValueError, match="bounds"):
        REF.crop((-1, 0, 10000, 10000))
    changed = replace(CLIP, axes=(replace(CLIP.axes[0], step=569), CLIP.axes[1]))
    with pytest.raises(ValueError, match="pitch"):
        G.audit(REF, changed, changed, M4, M4)


def test_nonzero_origins_against_enumerated_grid():
    rng = random.Random(3990)
    for _ in range(1000):
        a = G.Axis(rng.randrange(-3000, 3000), rng.randrange(5, 100), rng.randrange(1, 600))
        lo, hi = sorted(rng.sample(range(a.start - 10, a.last + 10), 2))
        aligned = [x for x in range(a.start, a.last + 1, 7 * a.step) if lo <= x < hi]
        if not aligned or aligned[0] + a.step >= hi or aligned[0] == a.last:
            with pytest.raises(ValueError):
                a.crop(lo, hi)
        else:
            subset = a.crop(lo, hi)
            assert subset.start == aligned[0]
            assert subset.last <= a.last and subset.last < hi
            assert subset.last == a.last or subset.last + a.step >= hi


@pytest.mark.parametrize("buried", [
    "ROW test fake 0 0 N ; GCELLGRID Y 1 DO 3 STEP 570 ;",
    "ROW test fake 0 0 N ;gCeLlGrId Y 1 DO 3 STEP 570 ;",
    "  gcellgrid X 0 DO 7 STEP 570 ;",
    "  GCELLGRID\nX 0 DO 7 STEP 570 ;",
    "ROW test fake 0 0 N ;diearea ( 0 0 ) ( 100 100 ) ;",
    "ROW test fake 0 0 N ;\tUnits DISTANCE MICRONS 4000 ;",
])
def test_reject_hidden_metadata(buried):
    with pytest.raises(ValueError):
        G.read_grid((SOURCE + buried).splitlines())


def test_reject_blank_source_capturing_bbox():
    bad = M4.replace("net:net1166 net:net14326", "  ")
    with pytest.raises(ValueError, match="sources"):
        G.audit(REF, CLIP, CLIP, bad, bad)
