#!/usr/bin/env python3
"""Merged-GDS DRC gate (ABSTRACT-EXACT 11-25, COORD/Fable: signoff.py counts DRC only from 5_route_drc.rpt, which
checks the parent against the hard-core ABSTRACTS).  A parent routed over exact-abstract views (OBS = real metal, so the
parent may route over the core on M4/M5/M6) is checked here against the REAL core geometry:

  1. every hard core's signed routed DB (6_final.odb or .def) -> GDS (platform std-cell GDS), top cell = master name
  2. the routed parent DEF -> merged.gds (hard cores filled with their real GDS), parent_only.gds (cores empty) and
     macros_only.gds (only the cores), all in the same coordinates
  3. KLayout DRC with the platform deck (ASAP7: platforms/asap7/drc/asap7.lydrc, the ORFS `make drc` deck) on all three
  4. NEW = markers of merged minus markers of the two baselines (same category and bbox).  A NEW marker on or within
     --halo-um of a hard core is an abstract/real-geometry interaction the route DRC could not see.

  python3 -I merged_gds_drc.py run --parent-def P/6_final.def --design TOP --core MASTER=CORE.odb [...] \
      --lef VIEW.lef [...] [--allow-empty REGEX] --out DIR [--image openroad/orfs:asap7lock]
      -> DIR/verdict.json; exit 0 iff PASS (no NEW marker at a hard core, no cell without GDS outside --allow-empty)
  python3 -I merged_gds_drc.py verdict --out DIR      (re-judge an existing DIR)

Standalone run --deck stack13-full uses the pinned, uncut Stack13 deck on differential windows.
M10-M13 rules are assumptions, M10 shares 110/0 with SRAMVT, V13 is unchecked. A clean diagnostic returns REPORT-ONLY (exit 1). No LVS is performed.
Supply every macro LEF explicitly. Stack13-full does not auto-load sibling LEFs beside a DEF.
The kit gate stays on calibrated BEOL, and --deck full continues to use the platform deck.
Optional --pg-overlays pg.json with stack13-full takes a JSON array of records like
  {"path":"fill/restore.gds", "top":"RESTORE", "sha256":"<64 lowercase hex digits>"}
Use a fresh output directory and GDS files below the manifest directory. Each tree is inserted once
at the origin of merged and parent_only. The DEF-only short witness is disabled for these runs.

Generated memory macros (fakeram-style, no GDS) are named by --allow-empty: they stay empty and any NEW marker over
them is reported UNCHECKED (not gating; their LEF is the only model).  Gate use: signoff.py runs this for every type
whose plan binds an exact-abstract view (abstract_obs.exact_view_bound) and refuses SIGNED unless verdict PASS.
"""
import argparse
import hashlib
import json
import os
import re
import shlex
import shutil
import subprocess
import sys
from xml.etree import ElementTree
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

try:
    import view_sources as VS  # noqa: E402
except ImportError:                      # a tool copy without it: no database is known, everything behaves as before
    VS = None

HERE = Path(__file__).resolve().parent
PYA = HERE / "merged_gds_drc_pya.py"
ORFS = "/OpenROAD-flow-scripts/flow"
OPENROAD = "/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad"
PLAT = ORFS + "/platforms/asap7"
STD_TECH_LEF = PLAT + "/lef/asap7_tech_1x_201209.lef"
STD_CELL_LEFS = [PLAT + "/lef/asap7sc7p5t_28_%s_1x_220121a.lef" % v for v in ("R", "L", "SL")]
STD_GDS = [PLAT + "/gds/asap7sc7p5t_28_%s_220121a.gds" % v for v in ("R", "L", "SL")]
DECK = PLAT + "/drc/asap7.lydrc"
STACK_CURRENT = "stack13"     # OWNER 12-08: ASAP7 + 4 layers (M10 / M11 signal at 124 nm, M12 / M13 thick); stack14 is the old stack
# Rules, DEF-to-GDS layer map and fixed vias come from the selected physical/common_flow/<stack>.


def stack_file(name):
    """Find the named stack asset in a kit, standalone tool copy or source tree."""
    for d in (HERE, HERE.parents[1] / "physical" / "common_flow" / name.split(".")[0]):
        if (d / name).is_file():
            return d / name
    return None


def def_uses_m14(path):
    """True when a routed DEF carries metal on M14: a database of the old 14-layer stack"""
    with open(path, "rb") as fh:
        tail = b""
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            if b" M14 " in tail + chunk:
                return True
            tail = chunk[-8:]
    return False


def klayout_tech(text):
    """The stack .lyt files carry their added layers as `layer_map(;'M10 ...` in the first map, which KLayout refuses to parse
    (every merged run failed at the first DEF read); move those entries into the LEF/DEF reader's map, after M9."""
    m = re.search(r"<layer-map>layer_map\(;([^<]*)\)</layer-map>", text)
    if not m:
        return text
    text = text.replace(m.group(0), "<layer-map>layer_map()</layer-map>", 1)
    text, n = re.subn(r"(<layer-map>layer_map\('BOUNDARY[^<]*)\)</layer-map>", lambda g: g.group(1) + ";" + m.group(1) + ")</layer-map>",
                      text, count=1)
    if n != 1:
        raise RuntimeError("stack .lyt: no LEF/DEF layer map to take the added layers")
    return text


def stage_stack(out, stack=STACK_CURRENT):
    out = Path(out)
    got = [stack_file(stack + ext) for ext in (".lydrc", ".lyt")]
    if all(got):
        for src, name in zip(got, ("stack.lydrc", "stack.lyt")):
            if name.endswith(".lyt"):
                (out / name).write_text(klayout_tech(src.read_text()))
            else:
                (out / name).write_bytes(src.read_bytes())
    tech = stack_file(stack + ".lef")
    if tech:
        (out / "stack.lef").write_bytes(tech.read_bytes())
    else:
        (out / "stack.lef").unlink(missing_ok=True)


def stream_lefs(run_dir, seen_as):
    """Use the selected stack's tech LEF ahead of the standard cell and macro LEFs."""
    tech = seen_as + "/stack.lef" if (Path(run_dir) / "stack.lef").is_file() else STD_TECH_LEF
    return [tech, *STD_CELL_LEFS]


def check_stream_vias(log):
    """A KLayout warning can omit a routed PG via and still leave a successful GDS."""
    log = shlex.quote(log)
    return f"if grep -Fq 'Invalid via name: OT_PG_V4_M5_120' {log}; then cat {log} >&2; exit 6; fi"


def check_declared_macros(log):
    """The DEF reader may succeed after substituting an incorrectly placed dummy."""
    log = shlex.quote(log)
    return (f"if grep -iE 'macro not found in LEF|creating dummy macro' {log} >&2; "
            "then exit 6; else test $? -eq 1 || exit 6; fi")


def stack_inputs(run_dir, seen_as):
    """-> (deck source, KLayout tech template) of a run directory staged by stage_stack (seen_as: its path inside the image)"""
    have = all((Path(run_dir) / n).is_file() for n in ("stack.lydrc", "stack.lyt"))
    return (seen_as + "/stack.lydrc", seen_as + "/stack.lyt") if have else (DECK, PLAT + "/KLayout/asap7.lyt")
# BEOL deck (default): the platform deck cut to the layer sections an exact-abstract view can change.  The view keeps M1-M3 as
# one blanket OBS and its FEOL is the signed core's, so the parent can only add M4-M7 / V3-V6 shapes over a core; the full
# deck spends > 1 h on FEOL checks of the std cells per block (HEAD hd_host_e: line 154 of 561 after 56 min).
# MDRC-CORES 12-08 (COORD R22): every routing / cut layer from M3 up.  M8-V9 are the platform deck's rules; M10-M14 / V10-V13
# are stack14.lydrc's assumed rules (M13 / M14 / V12 / V13 sit in its V11 block).  M1 / M2 stay standard-cell internal.
BEOL_SECTIONS = ("M3", "V3", "M4", "V4", "M5", "V5", "M6", "V6", "M7", "V7", "M8", "M9", "V8", "V9",
                 "M10", "M11", "M12", "V10", "V11", "stack13.v1")
BEOL_AWK = ('{sub(/\\r$/, "")}\n'            # the deck has CRLF line ends
            '/^<\\/(text|klayout-macro)>/ {next}\n'      # the last kept section may run to the file end: END writes the tags once
            '/^info\\("DRC section"\\)/ {print; drc=1; keep=0; next}\n'
            'drc && /^###/ {keep = ($2 ~ /^(%s)$/); if (keep) print; next}\n'
            '!drc || keep {print}\n'
            'END {print "</text>"; print "</klayout-macro>"}\n' % "|".join(BEOL_SECTIONS))
GATING_ZONE = "HARDCORE"


# P-DRC-DECK-BASELINE (S81-COL-EOL 11-26, COORD ruling after FABLE-INDEP reviews of 4390177b0284 / 6e153c0fc444).  The deck gates on FLATTENED WINDOWS only: every hard-core
# instance bbox + WINDOW_MARGIN_UM of merged.gds, parent_only.gds and macros_only.gds is clipped, flattened and run through the unchanged deck.  The hierarchical (deep mode)
# full-chip run under-reports (a V6.S spacing rule reads 0 hierarchical and 1,440 flattened on identical shapes), so it never gates: --hier keeps it as a report only.
# A merged marker is NEW unless a marker of the SAME CATEGORY sits at the same LOCATION in the parent_only or macros_only window (all four bbox corners within one GDS database unit; never a
# count).  Nothing is excluded by category: V4.M5.AUX.2 and the other AUX rules gate like every other category; a baseline-equal PG via cancels by location.
# A parent shape overlapping core metal merges into one polygon and gives no deck marker, so a geometric SHORT check runs on the same windows (mode=shorts): on every metal and
# via layer, parent_only shapes AND macros_only shapes overlap = NEW SHORT.<layer>, minus the overlap inside the core's own pin-purpose shapes (datatype 251: the legal landing of a
# parent route on a pin).  It sees geometry only, not nets: a parent pad on a pin of the wrong net is a connectivity question for LVS, not for this gate.
FLAT_MODE = "flat-windows-location-v1"
WINDOW_MARGIN_UM = 5.0
# F6 (FABLE-INDEP re-review 11-27): the gate is only valid on the calibrated BEOL deck.  A deck whose awk cut stops matching section headers has zero rules, every report is empty and the
# run would PASS; so the generated beol.lydrc is pinned by sha256 (calibration deck d8b963c69872, H10 R2 windows #16/#26/#32 + su_smr seeded fixture) and a mismatch aborts the run.
PINNED_BEOL_DECK_SHA256 = "92df04418c81f948777d10bb61e1f24b8bf11bcabffaca7584153f8a7f4b20d0"       # stack13.lydrc, sections above (corner slivers kept)
PINNED_STACK14_DECK_SHA256 = "7201a6b4981e325c376db9cff8f38dda5dfc7181912ed861e522650375ab2160"    # old 14-layer databases
PINNED_PLATFORM_DECK_SHA256 = "117ce33c32b3956291e47df15750ef001d0643441a6895695b531362441392a8"   # platform deck (no stack14 files beside the tool): M3-V9 only
PRIOR_DECK_SHA256 = {"d8b963c69872510159604162dd0c0585d97ea58e51940b2cabffed20fdd50ea9",     # M3-M7 deck: earlier verdicts stay bound
                     # the two decks before 12-26 (stack13 / stack14_pre_20261226.lydrc) dropped corner slivers; COORD: their verdicts stay
                     # bound until a real marker is found on that database
                     "7623526470a874cfb73b8215a18a69efc1de1f321bfda72ce219fd83ae24bec1",
                     "ced5fff03439480623b84d9185fd1dc9ed38ed4c3c8fa3b8827f164c172e9236"}
DECK_PINS = (PINNED_BEOL_DECK_SHA256, PINNED_STACK14_DECK_SHA256, PINNED_PLATFORM_DECK_SHA256)
DEFAULT_HALO_UM = 1.0          # F5: the only halo the gate accepts (verdicts record it; gate_check compares)
MAX_HALO_UM = WINDOW_MARGIN_UM  # no marker exists outside the window, so a larger halo is meaningless and a negative one empties the HARDCORE zone


# tool_sha256 of the merged_gds_drc.py + merged_gds_drc_pya.py this change replaced: a verdict they wrote stays valid while its
# other bindings hold (the digest flags must not turn a PASS into NOT RUN).  AT LANDING it must still be main's value.
# A SET: if main changes either file before landing, append main's digest (test_merged_report_only checks it).
PRIOR_TOOL_SHA256 = {"0cc9ae62b9f704e8a0673e7cba3dc757fab275759aab7641dd66c3ad2f3b52e4",     # before SLIVER-DECKS 12-26
                     "316472a34d46c03615a212394e48e87097b588f82d6d184bafaf91542b814e40",
                     "1331a621ff0fae69bfa94b839afc9a8db976078ecb0a8c7217236e13d78107bd",
                     "994f3d6944f980783b9a538a33773ac72be68f7047c542db7e981bfb32f1a86b",  # before full-deck clip scheduling
                     "9fb0b747b1491cfea5fea09189e9266a8cfcc3dc1f257f256899af36ec58d0d8",
                     "cffa411baa2bbd72f82e9b95055c5f3013e9f1f48dc71bb69dc1090b2aa725c8",     # f5d86f3007e (core ODBs by digest)
                     "659813deeb3bd75b0b9606066f58214b7929a437aa3adf361979654f893dada7",     # e8fb3c07e86 (before CORRIDOR-GATE)
     "4732a098f2a88a253f196d5436e1800f330dd9c90afd65615cd84a45d17fab72",     # d34d6a78d16 (before MDRC-EMPTY clip edge / layout empties)
                     "90c77baa6d9264a0058db1d084e2ab741dbfcac63e698d8ca9ebc6d02b072f40",     # 171a5415214 (before KIT-BIND hard-core gate)
                     "21eba91f1782e7b4376a1bbee8307f9d6ca0969f0e8e9e04f130581f8d056e19",
                     "4fdc5b25203e71686297b1ac437110c5e909df6c2907e65ebd8d64e6bd6fcb1e",
                     "d3d07428f75a4f6a38e72b87a0f5ad235227993a72f314c63ccbec06db60bd01",
                     "d186083469c4adb11bd45b1aca7109b26a80959a8856e82d790627dfd91b06d2",
                     "617d58828a291aa6c05edf57380777e992f7b3b2dc6579e5d1030ee4a21c4ba9",
                     "daa497b4dce562805adc64c406a86d52ee17e296c85f6b05e6457d914ba9e785",
                     "9669a1b17c0d51b9b3b57bcdfc527b7f016883048be5bc1c0c1dab0385042a5e",
                     "0523cb940f9dc04518dcab834c7f96de01396e100c96487df586fe44c8618756",     # before MDRC-CORES 12-08 (window retry)
                     "7b7709a4588313c44e064efbfbf5a82eacce7e2fe1fec4551571dc5b62f317a0",     # canonical converter before fixed stack13 PG vias
                     "4d9869f6bbe634256c25c458863740f2bfcc7e020c08cff95503a3b89131e377"}     # before PIN-CUT-PLACES 12-26


def tool_sha256():
    return hashlib.sha256(Path(__file__).read_bytes() + PYA.read_bytes()).hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# Standalone differential diagnostics only. Stack13.v1 uses assumed upper-layer rules.
STACK13_PINS = {
    "stack.lydrc": "594600241c78caa7ed67234814fa8f9487e576803ce14394b4ebc1a731f488fc",
    "stack.lyt": "63d3a7d9a16bf59ed4a4f2a0e07aeacd2b1b0f431964db175d34404d3239d14e",
    "stack.lef": "e96e8a98aa6980911fc4be5ef9bab39ff2c9ee781cfc9433e1f4635c440d9b84",
}


def verify_stack13(out):
    for name, digest in STACK13_PINS.items():
        path = Path(out) / name
        if not path.is_file() or sha256_file(path) != digest:
            raise ValueError("missing or unpinned Stack13 input: " + name)


def stage_pg(manifest, out):
    """Stage immutable, digest-bound parent GDS inputs under container-visible names."""
    src = Path(manifest).resolve()
    raw = src.read_bytes()
    rows = json.loads(raw)
    if not isinstance(rows, list) or not rows:
        raise ValueError("expected a nonempty PG overlay array")
    staged = []
    for i, row in enumerate(rows):
        if not isinstance(row, dict) or set(row) != {"path", "top", "sha256"} or not all(
                isinstance(x, str) and x for x in row.values()):
            raise ValueError("invalid PG overlay record")
        if not re.fullmatch(r"[A-Za-z0-9_.-]+", row["top"]) or not re.fullmatch(r"[0-9a-f]{64}", row["sha256"]):
            raise ValueError("invalid PG top or sha256")
        if any(old[k] == row[k] for old in staged for k in ("top", "sha256")):
            raise ValueError("duplicate PG overlay")
        path = Path(row["path"])
        source = (src.parent / path).resolve()
        if path.is_absolute() or src.parent not in source.parents or source.suffix != ".gds" or not source.is_file():
            raise ValueError("expected relative GDS under manifest directory")
        name = "overlay_%04d.gds" % i
        dest = out / name
        with source.open("rb") as r, dest.open("xb") as w:
            for chunk in iter(lambda: r.read(1 << 20), b""):
                w.write(chunk)
        if sha256_file(dest) != row["sha256"]:
            raise ValueError("PG overlay checksum mismatch: " + row["top"])
        staged.append(dict(row, path=name))
    return dict(pg_manifest_sha256=hashlib.sha256(raw).hexdigest(), pg_overlays=staged)


def validate_run_args(a, masters):
    """F5: refuse parameters that can turn the gate into a vacuous PASS."""
    halo = float(a.halo_um)
    if not (0.0 <= halo <= MAX_HALO_UM):
        raise SystemExit("--halo-um must be within 0..%g (got %g)" % (MAX_HALO_UM, halo))
    if a.allow_empty:
        try:
            rx = re.compile(a.allow_empty)
        except re.error as exc:
            raise SystemExit("--allow-empty is not a valid regex: %s" % exc)
        hit = sorted(m for m in masters if rx.match(m))
        if hit:
            raise SystemExit("--allow-empty matches hard-core master(s) %s: a core with GDS can never be allowed empty" % hit)
    if getattr(a, "deck", "beol") not in ("beol", "full", "stack13-full"):
        raise SystemExit("--deck must be beol, full or stack13-full")
    if getattr(a, "pg_overlays", None) and a.deck != "stack13-full":
        raise SystemExit("--pg-overlays requires --deck stack13-full")
_NUM = re.compile(r"-?\d+(?:\.\d+)?(?:e-?\d+)?")


def parse_lyrdb(path, dbu):
    """Yield each report marker's category and full bounding box in GDS grid units."""
    items = None
    events = iter(ElementTree.iterparse(path, events=("start", "end")))
    _, root = next(events)
    if root.tag != "report-database":
        raise ValueError(f"Expected a KLayout report database in {path}")
    for event, element in events:
        if event == "start" and element.tag == "items":
            items = element
        if event != "end" or element.tag != "item":
            continue
        category = element.findtext("category", "").strip("'")
        if not category:
            raise ValueError(f"Marker without category in {path}")
        found_geometry = False
        for value in element.findall("./values/value"):
            kind, sep, coordinates = (value.text or "").partition(":")
            if not sep or kind not in {"box", "polygon", "edge", "edge-pair", "path"}:
                continue
            points = [round(float(number) / dbu) for number in _NUM.findall(coordinates)]
            if len(points) < 2 or len(points) % 2:
                raise ValueError(f"Invalid {kind} marker in {path}: {value.text}")
            xs, ys = points[::2], points[1::2]
            found_geometry = True
            yield category, (min(xs), min(ys), max(xs), max(ys))
        if not found_geometry or items is None:
            raise ValueError(f"Marker {category} without geometry inside items in {path}")
        items.remove(element)
    if items is None:
        raise ValueError(f"Missing report items in {path}")


def subtract(markers, baselines):
    """Yield markers without a same-category baseline match within one DBU on every edge."""
    grid = {}
    for category, box in baselines:
        grid.setdefault((category, box[0] // 2, box[1] // 2), set()).add(box)
    for category, box in markers:
        gx, gy = box[0] // 2, box[1] // 2
        candidates = (candidate for dx in (-1, 0, 1) for dy in (-1, 0, 1)
                      for candidate in grid.get((category, gx + dx, gy + dy), ()))
        if not any(all(abs(a - b) <= 1 for a, b in zip(box, candidate)) for candidate in candidates):
            yield category, box


def zone_of(b, cells, halo):
    for rec in cells.get("hard_core_insts", []):
        x0, y0, x1, y1 = rec["bbox"]
        if b[0] < x1 + halo and b[2] > x0 - halo and b[1] < y1 + halo and b[3] > y0 - halo:
            return "HARDCORE", rec["master"]
    for rec in cells.get("empty_allowed", []):
        x0, y0, x1, y1 = rec["bbox"]
        if b[0] < x1 and b[2] > x0 and b[1] < y1 and b[3] > y0:
            return "UNCHECKED", rec["master"]
    return "PARENT", None


def clip_edge_artifact(box, window_box, inst_box, halo, dbu):
    """MDRC-EMPTY 12-05: True when a marker (dbu) touches the clip boundary of its window AND stays outside that window's own hard
    core (+halo).  The clip cuts a wire into a sliver there (qfd_tile_nk_a0c: 8 false M4.W.1 on a wire 8 nm inside the top edge of
    the neighbouring romleaf's window); the baselines are cut at other lengths, so the location match cannot cancel it.  Nothing real
    is lost: a marker within halo of another core lies inside that core's own window (margin > halo), which reports it itself."""
    x0, y0, x1, y1 = (round(v / dbu) for v in window_box)
    if not (box[0] <= x0 + 1 or box[1] <= y0 + 1 or box[2] >= x1 - 1 or box[3] >= y1 - 1):
        return False
    bbox = [v * dbu for v in box]
    a, b, c, d = inst_box
    return not (bbox[0] < c + halo and bbox[2] > a - halo and bbox[1] < d + halo and bbox[3] > b - halo)


def window_compare(out, cells, halo=1.0):
    """Compare matching flat windows, retaining every unique new marker's location."""
    win_dir = Path(out) / "win"
    kinds = ("merged", "parent_only", "macros_only")
    windows = [json.loads((win_dir / f"{kind}_windows.json").read_text()) for kind in kinds]
    dbu = cells["dbu"]
    if dbu <= 0:
        raise ValueError("A positive GDS DBU is required")
    expected = []
    for index, core in enumerate(cells["hard_core_insts"]):
        x0, y0, x1, y1 = core["bbox"]
        box = [x0 - WINDOW_MARGIN_UM, y0 - WINDOW_MARGIN_UM,
               x1 + WINDOW_MARGIN_UM, y1 + WINDOW_MARGIN_UM]
        expected.append((index, core["master"], tuple(round(value / dbu) for value in box)))
    if not expected or any([
        (window["i"], window["master"], tuple(round(value / dbu) for value in window["bbox"]))
        for window in group
    ] != expected for group in windows):
        raise ValueError("Merged and baseline windows must match every hard-core instance in order")
    counts = dict.fromkeys(kinds, 0)
    zones = dict.fromkeys(("HARDCORE", "UNCHECKED", "PARENT"), 0)
    seen, sample, per_category = set(), [], {}
    clipped = []
    locations = Path(out) / "new_markers.jsonl"
    pending = locations.with_suffix(".tmp")

    with pending.open("w") as stream:
        for window in windows[0]:
            index = window["i"]
            reports = [list(parse_lyrdb(win_dir / f"{kind}_{index}.lyrdb", dbu)) for kind in kinds]
            for kind, report in zip(kinds, reports):
                counts[kind] += len(report)
            shorts = json.loads((win_dir / f"shorts_{index}.json").read_text())
            markers = list(subtract(reports[0], reports[1] + reports[2]))
            markers.extend((f"SHORT.{layer}", tuple(round(v / dbu) for v in box))
                           for layer, boxes in shorts.items() for box in boxes)
            for category, box in markers:
                key = category, box
                if not category.startswith("SHORT.") and clip_edge_artifact(
                        box, window["bbox"], cells["hard_core_insts"][index]["bbox"], halo, dbu):
                    clipped.append(dict(category=category, bbox_dbu=box, window=index))     # reported, never silently dropped
                    continue
                if key in seen:
                    continue
                seen.add(key)
                bbox = [round(value * dbu, 10) for value in box]
                zone, master = zone_of(bbox, cells, halo)
                marker = dict(category=category, bbox=bbox, bbox_dbu=box, count=1, zone=zone,
                              master=master, window=index)
                stream.write(json.dumps(marker, separators=(",", ":")) + "\n")
                if len(sample) < 2000:
                    sample.append(marker)
                category_counts = per_category.setdefault(category, {})
                category_counts[zone] = category_counts.get(zone, 0) + 1
                zones[zone] += 1
    pending.replace(locations)
    return dict(mode=FLAT_MODE, windows=len(windows[0]), dbu=dbu, tolerance_dbu=1,
                margin_um=WINDOW_MARGIN_UM, halo_um=halo, merged_markers=counts["merged"],
                parent_only_markers=counts["parent_only"], macros_only_markers=counts["macros_only"],
                new_markers=len(seen), new_hardcore=zones["HARDCORE"],
                new_unchecked=zones["UNCHECKED"], new_parent=zones["PARENT"],
                per_category=per_category, new=sample, locations=locations.name,
                clip_edge_markers=len(clipped), clip_edge_sample=clipped[:200])


def gating_counts(cmp):
    """-> (gating HARDCORE markers, {category: n}); nothing is excluded"""
    per = cmp.get("per_category")
    if not isinstance(per, dict):
        return cmp.get("new_hardcore", 0), {}
    cats = {c.strip("'"): (z or {}).get(GATING_ZONE, 0) for c, z in per.items() if (z or {}).get(GATING_ZONE, 0)}
    return sum(cats.values()), cats


def apply_witness(cmp, out, parent_sha):
    """S81-MDRC 12-01: SHORT markers proven SAME-PIN landings (merged_net_witness.py: parent net == core net == the instance pin's net on both sides; digest-bound to this parent DEF
    and this marker file) are reported as same_pin_landings and do not gate.  No valid witness file = unchanged.  Every other marker, foreign or unresolved, keeps gating."""
    if os.environ.get("OT_MDRC_NET_WITNESS") == "0":      # OWNER 12-01 approved the same-pin waiver: ON by default, OT_MDRC_NET_WITNESS=0 is the off switch
        return cmp
    err = Path(out) / "net_witness_error.json"
    if err.is_file():                                     # COREGDS-R2: a witness step that crashed is an ERROR, never a silent "skipped"
        raise RuntimeError("same-pin witness failed (OT_MDRC_NET_WITNESS=0 turns it off): %s" % err.read_text()[:600])
    try:
        import merged_net_witness as NW
    except ImportError as exc:
        if _short_markers(out):
            raise RuntimeError("same-pin witness modules missing next to merged_gds_drc.py (%r); launch path must copy MGD_TOOL_FILES" % (exc,))
        return cmp
    keys = NW.load_valid(out, parent_sha)
    per = cmp.get("per_category")
    if not keys or not isinstance(per, dict):
        return cmp
    n = {}
    for ln in (Path(out) / "new_markers.jsonl").open():
        m = json.loads(ln)
        if m.get("zone") == GATING_ZONE and (m["category"], tuple(m["bbox_dbu"]), m["window"]) in keys:
            n[m["category"]] = n.get(m["category"], 0) + m.get("count", 1)
    for cat, k in n.items():
        z = per.get(cat) or {}
        z[GATING_ZONE] = z.get(GATING_ZONE, 0) - k
        per[cat] = z
    cmp["new_hardcore"] = cmp.get("new_hardcore", 0) - sum(n.values())
    cmp["same_pin_landings"] = n
    return cmp


def judge(cmp, cells, hier=None):
    """-> verdict dict from compare.json (flat windows) + parent_cells.json; hier = the report-only hierarchical compare, if it was run"""
    problems = []
    if cells.get("missing"):
        problems.append("cells without GDS (not --allow-empty): %s" % cells["missing"][:10])
    gate, cats = gating_counts(cmp)
    if gate:
        problems.append("%d NEW DRC markers at hard cores (real GDS vs abstract; flat windows, by category+location)" % gate)
    v = dict(verdict="FAIL" if problems else "PASS", problems=problems, mode=cmp.get("mode", "legacy"), new_hardcore=gate, gating_categories=cats,
             new_parent=cmp.get("new_parent", 0), new_unchecked=cmp.get("new_unchecked", 0), merged_markers=cmp.get("merged_markers"),
             hard_cores=sorted(cells.get("filled", {})),
             empty_allowed=sorted({r["master"] for r in cells.get("empty_allowed", [])}))
    if cmp.get("same_pin_landings"):
        v["same_pin_landings"] = cmp["same_pin_landings"]
    if cmp.get("clip_edge_markers"):
        v["clip_edge_markers"] = cmp["clip_edge_markers"]
    if cmp.get("mode") != FLAT_MODE:
        v["verdict"] = "FAIL" if problems else "NOT-FLAT"      # a hierarchical-only compare never passes
    if hier:
        v["hierarchical_report_only"] = dict(new_hardcore=hier.get("new_hardcore"), new_parent=hier.get("new_parent"))
    return v


GENERATED_MACRO = re.compile(r"(?:^|_)(?:sram|rom|dram|pma|phy|pll|cam)(?:_|\d|$)", re.I)    # generated memory / analog macros: empty-allowed


def is_hard_core(lef_path):
    """KIT-BIND 12-06: True for a macro view that fills a hard logic core (not a generated memory / PMA); a core GDS beside the view or
    in a pack for exactly these LEF bytes, or the declaration OT_MDRC_HARD_CORES (regex over master names), also makes it one."""
    try:
        m = macro_name(lef_path)
    except OSError:
        return True
    pat = os.environ.get("OT_MDRC_HARD_CORES")
    if pat and re.search(pat, m):
        return True
    if _candidates(lef_path):
        return True
    return not GENERATED_MACRO.search(m)


def needs_gate(lef_path):
    """True when a hard-core view lets the parent route over the core on a routing layer while its lower layers keep the
    blanket form: the abstract_exact / kvpc_exact_m45 splice signature (M1 one blanket rect, some of M4-M6 detailed and
    < 80 % covered).  Generated macros (no routed DB) never need it."""
    import abstract_exact as AE
    try:
        cov = AE.coverage(lef_path, ("M1", "M4", "M5", "M6"))
    except Exception:  # noqa: BLE001
        return True      # F5: an unreadable view must not turn the gate into NOT-REQUIRED
    m1, m1n = cov["M1"]
    return m1 >= AE.BLANKET_OBS_PCT and m1n <= 4 and any(cov[L][1] > 4 and cov[L][0] < AE.BLANKET_OBS_PCT
                                                       for L in ("M4", "M5", "M6"))


def build_script(a, cores, P):
    """bash for the ORFS image.  P maps the roles out / tool / lefs / pdef / core<i> to directories (docker: mount points)"""
    q = shlex.quote
    O = P["out"]
    lefs = stream_lefs(a.out, O) + ["%s/%d_%s" % (P["lefs"], i, os.path.basename(l)) for i, l in enumerate(a.lef)]
    lines = ["set -e", "cd %s" % q(O), "K='klayout -b -r %s/merged_gds_drc_pya.py'" % P["tool"],
             "python3 %s/util/generate_klayout_tech.py --template %s --output %s/k.lyt "
             "--lef-files %s" % (ORFS, stack_inputs(a.out, O)[1], O, " ".join(lefs))]
    isolated = getattr(a, "deck", None) == "stack13-full"
    if isolated:
        # Apply to both parent and core imports, including DEFs generated from ODB.
        lines.append('K="$K -rd explicit_lefs=1"')
        verify_stack13(a.out)
        for name, digest in STACK13_PINS.items():
            lines.insert(2, "echo %s | sha256sum -c - || exit 5" % q(digest + "  " + name))
    pg = ""
    if getattr(a, "pg_overlays", None):
        pg = " -rd pg_sha=" + sha256_file(Path(a.out) / "run_meta.json")
    cmap = {}
    for i, (m, src) in enumerate(cores):
        d = P["core%d" % i]
        base = "%s/%s" % (d, os.path.basename(src))
        if src.endswith(".gds"):
            cmap[m] = base
            continue
        if src.endswith(".odb"):
            lines.append("printf 'read_db %s\\nwrite_def %s/core_%s.def\\n' > %s/w%d.tcl && %s -no_init -exit "
                         "%s/w%d.tcl > %s/w%d.log 2>&1" % (base, O, m, O, i, OPENROAD, O, i, O, i))
            cdef = "%s/core_%s.def" % (O, m)
        else:
            cdef = base
        lines.append("D=$(awk '/^DESIGN /{print $2; exit}' %s); $K -rd mode=core -rd in_def=%s -rd design_name=$D "
                     "-rd master=%s -rd tech_file=%s/k.lyt -rd gds_files=%s -rd out_file=%s/core_%s.gds "
                     "> %s/core_%s.log 2>&1" % (cdef, cdef, m, O, q(" ".join(STD_GDS)), O, m, O, m))
        lines.append(check_stream_vias(f"{O}/core_{m}.log"))
        if isolated:
            lines.append(check_declared_macros(f"{O}/core_{m}.log"))
        cmap[m] = "%s/core_%s.gds" % (O, m)
    Path(a.out, "macro_map.json").write_text(json.dumps(cmap, indent=1))
    lines.append("$K -rd mode=parent -rd in_def=%s/%s -rd design_name=%s -rd tech_file=%s/k.lyt -rd gds_files=%s "
                 "-rd macro_map=%s/macro_map.json -rd allow_empty=%s -rd out_dir=%s%s > %s/parent.log 2>&1"
                 % (P["pdef"], os.path.basename(a.parent_def), q(a.design), O, q(" ".join(STD_GDS)), O,
                    q(a.allow_empty or ""), O, pg, O))
    lines.append(check_stream_vias(f"{O}/parent.log"))
    if isolated:
        lines.append(check_declared_macros(f"{O}/parent.log"))
    deck = DECK
    if getattr(a, "deck", "beol") == "beol":
        Path(a.out, "beol.awk").write_text(BEOL_AWK)
        lines.append("awk -f %s/beol.awk %s > %s/beol.lydrc" % (O, stack_inputs(a.out, O)[0], O))
        lines.append(deck_pin_line(O))
        deck = "%s/beol.lydrc" % O
    elif a.deck == "stack13-full":
        deck = O + "/stack.lydrc"
    lines += window_lines(O, P["tool"], deck, jobs=window_jobs(getattr(a, "mem_gb", 0)),
                          mem_gb=getattr(a, "mem_gb", 0))
    if getattr(a, "hier", False):          # report only: the deep-mode full-chip run under-reports and never gates
        for g in ("merged", "parent_only", "macros_only"):
            lines.append("( klayout -b -r %s -rd in_gds=%s/%s.gds -rd report_file=%s/%s.lyrdb > %s/drc_%s.log 2>&1"
                         " && echo 0 > %s/drc_%s.rc || echo 1 > %s/drc_%s.rc ) &" % (deck, O, g, O, g, O, g, O, g, O, g))
        lines += ["wait", "for g in merged parent_only macros_only; do [ \"$(cat %s/drc_$g.rc)\" = 0 ] || "
                  "{ echo DRC_FAIL $g; exit 4; }; done" % O,
                  "$K -rd mode=compare -rd merged=%s/merged.lyrdb -rd parent_only=%s/parent_only.lyrdb "
                  "-rd macros_only=%s/macros_only.lyrdb -rd cells_json=%s/parent_cells.json -rd halo_um=%s "
                  "-rd out_file=%s/compare.json > %s/compare.log 2>&1" % (O, O, O, O, a.halo_um, O, O)]
    lines.append("echo OT_MGD_DONE")
    return "\n".join(lines) + "\n"


def deck_pin_line(O):
    """bash: abort (rc 5) unless the generated BEOL deck is the pinned calibration deck"""
    return ("{ %s; } > %s/deck_pin.log 2>&1 || { echo DECK_SHA_MISMATCH; exit 5; }"
            % (" || ".join("echo '%s  %s/beol.lydrc' | sha256sum -c -" % (h, O) for h in DECK_PINS), O))


GB_PER_WINDOW = 16          # one flat window deck peaks near 15 GB on a large parent


def window_jobs(mem_gb):
    """windows in parallel: OT_MDRC_JOBS (default 6), never more than the container memory holds (8 in 80 GB killed 10 decks, rc 123)"""
    want = int(os.environ.get("OT_MDRC_JOBS") or 6)
    return max(1, min(want, mem_gb // GB_PER_WINDOW)) if mem_gb else want


# The full deck on a 59 MiB hd_lep0N_w clip used over 70 GiB RSS while
# two siblings were killed. Size is a scheduling heuristic, not an upper bound.
LARGE_CLIP_BYTES = 48 * 1024 * 1024
LARGE_CLIP_GIB = 96


def window_lines(O, tool, deck, jobs=6, mem_gb=0):
    """bash lines: clip + flatten the three GDS to the hard-core windows, then the deck on every window (xargs -P)"""
    L = ["mkdir -p %s/win" % O]
    for g in ("merged", "parent_only", "macros_only"):
        L.append("klayout -b -r %s/merged_gds_drc_pya.py -rd mode=window -rd in_gds=%s/%s.gds -rd cells_json=%s/parent_cells.json -rd margin_um=%g "
                 "-rd out_prefix=%s/win/%s > %s/win/%s.clip.log 2>&1" % (tool, O, g, O, WINDOW_MARGIN_UM, O, g, O, g))
    L.append("ls %s/win/merged_*.gds %s/win/parent_only_*.gds %s/win/macros_only_*.gds > %s/win/jobs.txt" % (O, O, O, O))
    # a window killed from outside (host memory) is retried alone; a report that survives is from THIS run and a finished process
    one = "klayout -b -r %s -rd in_gds=$f -rd report_file=${f%%.gds}.lyrdb > ${f%%.gds}.log 2>&1" % deck
    L.append("rm -f %s/win/*.lyrdb" % O)
    batches = [("jobs", jobs)]
    if (deck == DECK or deck.endswith("/stack.lydrc")) and jobs > 1:
        large_jobs = max(1, min(jobs, mem_gb // LARGE_CLIP_GIB))
        if large_jobs < jobs:
            L += [f": > {O}/win/small.txt; : > {O}/win/large.txt",
                  'while IFS= read -r f; do',
                  '  size=$(stat -c %s -- "$f") || exit 123',
                  f'  if [ "$size" -ge {LARGE_CLIP_BYTES} ]; then group=large; else group=small; fi',
                  f'  echo "$f" >> {O}/win/$group.txt',
                  f'done < {O}/win/jobs.txt']
            batches = [("small", jobs), ("large", large_jobs)]
    for group, limit in batches:
        L.append("xargs -P %d -r -I{} bash -c 'f={}; %s || rm -f ${f%%.gds}.lyrdb' < %s/win/%s.txt || true"
                 % (limit, one, O, group))
    L.append("for f in $(cat %s/win/jobs.txt); do [ -s ${f%%.gds}.lyrdb ] && continue; echo OT_MGD_WIN_RETRY $f; "
             "%s || { rm -f ${f%%.gds}.lyrdb; echo OT_MGD_WIN_FAILED $f; exit 123; }; done" % (O, one))
    L.append("klayout -b -r %s/merged_gds_drc_pya.py -rd mode=shorts -rd win_dir=%s/win > %s/win/shorts.log 2>&1" % (tool, O, O))
    L.append("echo OT_MGD_WIN_DONE")
    return L


def run(a):
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    a.out = str(out)
    for stale in ("verdict.json", "run_meta.json", "compare_windows.json", "new_markers.jsonl", "pin_cut_places.json", "core_placements.json", "beol.lydrc", "deck_pin.log", "run_complete"):
        (out / stale).unlink(missing_ok=True)          # F4: a crashed run can never leave a previous verdict behind
    cores = []
    for c in a.core:
        m, _, src = c.partition("=")
        if not m or not src:
            raise SystemExit("--core MASTER=PATH")
        cores.append((m, os.path.realpath(src)))
    validate_run_args(a, [m for m, _ in cores])
    meta = dict(parent_def=os.path.realpath(a.parent_def), parent_def_sha256=sha256_file(a.parent_def), allow_empty=a.allow_empty or "",
                halo_um=float(a.halo_um), deck=getattr(a, "deck", "beol"), cores=sorted(m for m, _ in cores),
                tool_sha256=tool_sha256(), core_sha256={m: sha256_file(src) for m, src in cores},
                core_db_sha256={m: core_db_sha(src) for m, src in cores},
                core_paths={m: src for m, src in cores}, image=getattr(a, "image", None), mem_gb=getattr(a, "mem_gb", None), local=bool(getattr(a, "local", False)))        # verdict alone rebuilds the same-pin witness inputs from these (witness_cores_from_meta)
    try:
        if getattr(a, "pg_overlays", None):
            meta.update(stage_pg(a.pg_overlays, out))
        (out / "run_meta.json").write_text(json.dumps(meta, indent=1))
        return _run(a, out, cores)
    except SystemExit:
        raise
    except Exception as exc:  # noqa: BLE001
        v = dict(verdict="ERROR", problems=["merged-GDS DRC run crashed: %r" % (exc,)])
        (out / "verdict.json").write_text(json.dumps(v, indent=1))
        print(json.dumps(v))
        return 2


def _run(a, out, cores):
    m14 = def_uses_m14(a.parent_def)
    if getattr(a, "deck", None) == "stack13-full":
        if m14:
            raise ValueError("Stack13 deck cannot check M14")
        for name in STACK13_PINS:
            (out / name).unlink(missing_ok=True)
    stage_stack(out, "stack14" if m14 else STACK_CURRENT)
    lefdir = out / "lefs"
    lefdir.mkdir(exist_ok=True)
    for i, l in enumerate(a.lef):
        dst = lefdir / ("%d_%s" % (i, os.path.basename(l)))
        dst.write_bytes(Path(l).read_bytes())
    if a.local:                                      # already inside the ORFS image (kit post-route step)
        P = dict(out=str(out), tool=str(HERE), lefs=str(lefdir), pdef=os.path.dirname(os.path.realpath(a.parent_def)))
        P.update(("core%d" % i, os.path.dirname(src)) for i, (_, src) in enumerate(cores))
        (out / "run.sh").write_text(build_script(a, cores, P))
        cmd = ["bash", str(out / "run.sh")]
    else:
        P = dict(out="/out", tool="/tool", lefs="/lefs", pdef="/pdef")
        P.update(("core%d" % i, "/core%d" % i) for i in range(len(cores)))
        (out / "run.sh").write_text(build_script(a, cores, P))
        mounts = ["-v", "%s:/out" % out, "-v", "%s:/tool:ro" % HERE, "-v", "%s:/lefs:ro" % lefdir,
                  "-v", "%s:/pdef:ro" % os.path.dirname(os.path.realpath(a.parent_def))]
        for i, (_, src) in enumerate(cores):
            mounts += ["-v", "%s:/core%d:ro" % (os.path.dirname(src), i)]
        cmd = ["docker", "run", "--rm", "--memory", "%dg" % a.mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
               *mounts, a.image, "bash", "/out/run.sh"]
    (out / "cmd.txt").write_text(" ".join(shlex.quote(x) for x in cmd) + "\n")
    with open(out / "run.log", "w") as fh:
        rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if rc or "OT_MGD_DONE" not in (out / "run.log").read_text():
        v = dict(verdict="ERROR", problems=["merged-GDS DRC run rc %d (see %s/run.log)" % (rc, out)])
        (out / "verdict.json").write_text(json.dumps(v, indent=1))
        print(json.dumps(v))
        return 2
    (out / "run_complete").write_text("OT_MGD_DONE\n")        # N3: _verdict judges only a run that finished
    a._witness_cores = cores        # COREGDS-R2: new_markers.jsonl is written by window_compare INSIDE _verdict, so the witness runs there
    return verdict(a)


def core_odb_stores(master, sha):
    """host-local copies of a signed core ODB, found by content: <core-GDS pack>/odb/<master>__<sha[:12]>.odb, the merged-DRC core cache"""
    import glob
    got = [d / "odb" / ("%s__%s.odb" % (master, sha[:12])) for d in pack_dirs()]
    return got + [Path(x) for x in sorted(glob.glob("/srv/opentallas-scratch*/claude/MERGED-DRC/core/%s__%s/6_final.odb" % (master, sha[:8])))]


def core_odb_of(master, meta):
    """the core ODB a <gds>.gds.json names: its db path, else any host-local copy with db_sha256; a file with other bytes is never used"""
    db, sha = meta.get("db"), meta.get("db_sha256")
    cand = [Path(db)] if db and str(db).endswith(".odb") else []
    if sha:
        cand += core_odb_stores(master, sha)
    for p in cand:
        if p.is_file() and (not sha or sha256_file(p) == sha):
            return str(p)
    return None


def core_odbs(cores):
    """{master: signed core ODB} from each core GDS's <gds>.gds.json (core_gds writes db= and db_sha256=); only ODBs that exist on this host"""
    got = {}
    for m, g in cores:
        if str(g).endswith(".odb") and os.path.isfile(g):      # COREGDS-R2: merged_drc_record passes the signed core ODB itself (no <gds>.json beside it)
            got[m] = str(g)
            continue
        meta = Path(str(g) + ".json")
        try:
            meta = json.loads(meta.read_text())
        except (OSError, ValueError):
            continue
        db = core_odb_of(m, meta)
        if db:
            got[m] = db
    extra = os.environ.get("OT_MDRC_CORE_ODB_MAP")        # json {master: signed core odb} for cores whose .gds.json carries no db path
    if extra and os.path.isfile(extra):
        for m, db in json.loads(Path(extra).read_text()).items():
            if os.path.isfile(db) and m in {c for c, _ in cores}:
                got.setdefault(m, db)
    return got


def _short_masters(out, cores):
    """the hard-core masters that carry a gating SHORT marker (a marker that names no master counts for every core)"""
    got = set()
    for ln in (Path(out) / "new_markers.jsonl").open():
        if '"category":"SHORT.' not in ln:
            continue
        r = json.loads(ln)
        if r.get("zone", GATING_ZONE) == GATING_ZONE:
            got |= {r["master"]} if r.get("master") else {m for m, _ in cores}
    return got


def _net_witness(a, out, cores):
    """OWNER 12-01: same-pin landing witness for SHORT markers (merged_net_witness.py).  Best effort: any failure leaves the markers gating."""
    (out / "net_witness.json").unlink(missing_ok=True)
    (out / "net_witness_error.json").unlink(missing_ok=True)
    if os.environ.get("OT_MDRC_NET_WITNESS") == "0":
        return
    try:
        short = _short_masters(out, cores)
        if not short:
            return
        import merged_net_witness as NW
        dbs = core_odbs(cores)
        miss = sorted(short - set(dbs))
        if miss:      # HEAD-FULL-DIE/HOSTE 12-03: hd_host_e gated 362 same-pin landings because this was skipped without a word
            raise RuntimeError("SHORT markers present but no core ODB for %s: the same-pin witness cannot run. Make <core>.gds.json db an existing .odb, "
                               "or file the signed core ODB as <core-GDS pack>/odb/<master>__<db_sha256[:12]>.odb (core_gds_pack.py odb), "
                               "or set OT_MDRC_CORE_ODB_MAP" % ", ".join(miss))
        ns = argparse.Namespace(out=str(out), parent_def=a.parent_def, lef=list(a.lef), core=["%s=%s" % kv for kv in dbs.items()],
                                image=a.image, mem_gb=a.mem_gb, local=a.local)
        if NW.run(ns) not in (0, None) or not (out / "net_witness.json").is_file():
            raise RuntimeError("witness run failed, see %s/witness_run.log" % out)
    except Exception as exc:  # noqa: BLE001   COREGDS-R2: LOUD - recorded, judged as ERROR by apply_witness
        import traceback
        (out / "net_witness_error.json").write_text(json.dumps(dict(error=repr(exc), traceback=traceback.format_exc()[-1500:]), indent=1))
        print("NET-WITNESS FAILED (verdict becomes ERROR): %r" % (exc,))


def verdict(a):
    out = Path(a.out)
    try:
        return _verdict(a, out)
    except Exception as exc:  # noqa: BLE001   F4: any crash is ERROR, never a surviving old verdict
        v = dict(verdict="ERROR", problems=["verdict crashed: %r" % (exc,)])
        (out / "verdict.json").write_text(json.dumps(v, indent=1))
        print(json.dumps(v))
        return 2


def _bind(v, out):
    """F4/F6: bind the verdict to the inputs it was computed from (parent DEF sha, halo, allow-empty, deck sha); gate_check refuses a verdict whose binding is absent or stale"""
    meta_path = out / "run_meta.json"
    if meta_path.is_file():
        v.update(json.loads(meta_path.read_text()))
    if v.get("deck") == "stack13-full":
        verify_stack13(out)
        cells = json.loads((out / "parent_cells.json").read_text())
        if cells.get("pg_overlays", []) != v.get("pg_overlays", []):
            raise ValueError("PG overlay receipt mismatch")
        for row in v.get("pg_overlays", []):
            if sha256_file(out / row["path"]) != row["sha256"]:
                raise ValueError("PG overlay bytes changed")
        v.update(deck_sha256=STACK13_PINS["stack.lydrc"], stack_inputs=STACK13_PINS,
                 scope="Differential windows only, assumed upper-layer rules, no LVS", report_only=True,
                 unchecked_parent=cells.get("empty_allowed", []))
        v["deck_limitations"] = ["M10 shares 110/0 with SRAMVT", "V13 has no rules"]
        return v
    deck = out / "beol.lydrc"
    v["deck_sha256"] = sha256_file(deck) if deck.is_file() else None
    return v


# COUNT-INTEG 12-05 (COORD): generated memories and ROM leaves have no layout and may be empty inside a core; any OTHER empty cell
# inside a filled core is logic that this run never checked.  Seen as a false PASS: core DEF qfd_tile_nk_a0c built with
# --allow-empty over ot_qwen_tile_node / ot_qwen_tile_lsl_rawfault_m3 while parent_cells listed nothing empty.
NESTED_MAY_BE_EMPTY = r"^(ot_rom_|ot_sram_|d2d_sram_|ot_qkvd_ucie_|ot_s81_pma_)"   # OWNER 12-05: ROM, compiler SRAM, die-to-die PHY (UCIe) and PMA/PHY macros named external; every other cell is logic


def layout_empties(out):
    """-> {core master: [every cell empty inside it]} as the merged layout itself carries them (parent_cells.json of the run).  This
    does not depend on a <core>.gds.json, which a hand-composed or copied core GDS does not have."""
    try:
        got = json.loads((Path(out) / "parent_cells.json").read_text()).get("nested_cells_empty") or {}
    except (OSError, ValueError):
        return {}
    return {m: sorted(set(c)) for m, c in got.items() if c}


def nested_logic_empty(out, cores):
    """-> {core master: [logic cells its layout carries empty]}, from the <core>.gds.json of every filled core (built in the run, or
    beside a core GDS input)"""
    metas = {p.name[len("core_"):-len(".gds.json")]: p for p in Path(out).glob("core_*.gds.json")}
    for m, src in cores or ():
        if str(src).endswith(".gds"):
            for p in (Path(str(src) + ".json"), Path(src).with_suffix(".gds.json")):
                if p.is_file():
                    metas[m] = p
                    break
    named = layout_empties(out)
    filled = {m for m, _ in cores or ()}      # a nested core filled in this run is judged by the layout itself (layout_empties)
    for m, p in sorted(metas.items()):
        own = [c for c in json.loads(p.read_text()).get("empty_cells") or [] if re.sub(r"\$\d+$", "", c) not in filled]
        named[m] = sorted(set(named.get(m, [])) | set(own))
    got = {}
    for m, cells in sorted(named.items()):
        cells = [c for c in cells if not re.search(NESTED_MAY_BE_EMPTY, c)]
        if cells:
            got[m] = cells
    return got


def witness_cores_from_meta(out):
    """[(master, core path)] a verdict-only rerun needs for the same-pin witness: the paths `run` recorded in run_meta.json, each checked against the
    sha256 (core GDS) and db sha256 (signed core ODB) recorded there.  ValueError on a changed core, a missing core file or an incomplete run;
    None when run_meta.json carries no core_paths (a run from before this record: the witness cannot run, as before)."""
    meta_path = Path(out) / "run_meta.json"
    if not meta_path.is_file():
        return None
    meta = json.loads(meta_path.read_text())
    paths = meta.get("core_paths")
    if not paths:
        return None
    if not (Path(out) / "run_complete").is_file():
        raise ValueError("run did not complete (no run_complete sentinel): the recorded core paths are not trusted")
    cores = []
    for m, src in sorted(paths.items()):
        if not os.path.isfile(src):
            raise ValueError("core %s: recorded path %s is gone: re-run the merged-GDS DRC" % (m, src))
        if sha256_file(src) != (meta.get("core_sha256") or {}).get(m):
            raise ValueError("core %s: %s changed since the run (sha256 differs from run_meta.json)" % (m, src))
        if core_db_sha(src) != (meta.get("core_db_sha256") or {}).get(m):
            raise ValueError("core %s: its signed ODB sha256 changed since the run (run_meta.json core_db_sha256)" % m)
        cores.append((m, src))
    return cores


def hydrate_run_args(a, out):
    """the witness run needs the parent DEF, the LEFs, the image, the memory and the local flag of the run: whatever a verdict-only call did not
    get on its command line comes from run_meta.json (and the run's own copies of the LEFs in <out>/lefs)"""
    meta = json.loads((Path(out) / "run_meta.json").read_text())
    if getattr(a, "parent_def", None) is None:
        a.parent_def = meta["parent_def"]
        if not os.path.isfile(a.parent_def) or sha256_file(a.parent_def) != meta.get("parent_def_sha256"):
            raise ValueError("parent DEF %s changed or is gone since the run (sha256 differs from run_meta.json)" % a.parent_def)
    if getattr(a, "lef", None) is None:
        a.lef = sorted(str(p) for p in (Path(out) / "lefs").glob("*"))
    for k, d in (("image", "openroad/orfs:asap7lock"), ("mem_gb", 64), ("local", False)):
        if getattr(a, k, None) is None:
            setattr(a, k, meta.get(k) if meta.get(k) is not None else d)


# PIN-CUT-PLACES 12-26 (COORD): some bound views leave a via cut of the core uncovered at a pin, because covering it would take the pin's last
# landing.  Each is accepted only if the merged DRC of EVERY parent looks at that place by name.  PIN-CUT-GAPS.tsv lists them by core database
# sha256 (core frame, um); the verdict step finds every such core in the parent, converts the places and writes "place clean" / "marker here".
# The status never relaxes anything: a new marker at a hard core gates exactly as before.
PIN_CUT_TABLE = "PIN-CUT-GAPS.tsv"
PIN_CUT_HALO_UM = 0.05          # markers this close to the cut are reported at it (V4 / V5 spacing markers touch the cut itself)
PIN_CUT_PIN_MARGIN_UM = 0.15    # rows without cut_boxes_um: the pin box widened by this much is searched instead, and the row says so
DEF_ORIENT = {"N": "R0", "S": "R180", "FN": "MY", "FS": "MX", "W": "R90", "E": "R270", "FW": "MXR90", "FE": "MYR90"}


def place_box(box, x, y, w, h, orient):
    """a box of the core frame (core size w x h, um) in the parent; x, y = lower left corner of the PLACED core, as in DEF"""
    def pt(a, b):
        return {"R0": (a, b), "R180": (w - a, h - b), "MY": (w - a, b), "MX": (a, h - b),
                "R90": (h - b, a), "R270": (b, w - a), "MXR90": (b, a), "MYR90": (h - b, w - a)}[orient]
    (a, b), (c, d) = pt(box[0], box[1]), pt(box[2], box[3])
    return [round(v, 6) for v in (x + min(a, c), y + min(b, d), x + max(a, c), y + max(b, d))]


def pin_cut_table():
    """-> path or None: OT_PIN_CUT_GAPS, else the copy beside this tool, else the one of the promoted runtime tree"""
    env, rt = os.environ.get("OT_PIN_CUT_GAPS"), os.environ.get("OT_TOOLSTALE_RT")
    if env:
        return Path(env) if Path(env).is_file() else None
    cand = [HERE / PIN_CUT_TABLE] + ([Path(rt) / "tools" / "die_plan" / PIN_CUT_TABLE] if rt else [])
    return next((c for c in cand if c.is_file()), None)


def read_pin_cuts(path):
    """-> [row]; ValueError on a row that cannot be read (never skipped)"""
    rows, head = [], None
    for n, line in enumerate(Path(path).read_text().splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        cols = line.split("\t")
        if head is None:
            head = cols
            need = {"core", "core_db_sha256", "pin", "cut_layer", "pin_boxes_um"} - set(head)
            if need:
                raise ValueError("%s: no column %s" % (path, sorted(need)))
            continue
        r = dict(zip(head, cols))
        boxes = [[float(v) for v in b.split(",")] for b in (r.get("cut_boxes_um") or "").split(";") if b.strip()]
        how = "cut box"
        if not boxes:
            how, m = "pin box widened by %g um" % PIN_CUT_PIN_MARGIN_UM, PIN_CUT_PIN_MARGIN_UM
            pins = [[float(v) for v in b.partition(":")[2].split(",")] for b in r["pin_boxes_um"].split(";") if b.strip()]
            boxes = [[b[0] - m, b[1] - m, b[2] + m, b[3] + m] for b in pins]
        if not re.fullmatch(r"[0-9a-f]{64}", r["core_db_sha256"]) or not boxes or any(
                len(b) != 4 or b[0] >= b[2] or b[1] >= b[3] for b in boxes):
            raise ValueError("%s line %d cannot be read: %s" % (path, n, line[:120]))
        rows.append(dict(core=r["core"], db=r["core_db_sha256"], pin=r["pin"], layer=r["cut_layer"], boxes=boxes, searched=how))
    if not rows:
        raise ValueError("%s has no row" % path)
    return rows


def core_placements(parent_def, lefs, masters):
    """-> [{inst, master, x, y, w, h, orient}] (um) of the hard cores, from the parent DEF and the LEF SIZE of each master"""
    size = {}
    for lef in lefs:
        macro = None
        for line in Path(lef).read_text(errors="replace").splitlines():
            t = line.split()
            if t[:1] == ["MACRO"]:
                macro = t[1]
            elif t[:1] == ["SIZE"] and macro in masters and len(t) >= 4:
                size[macro] = (float(t[1]), float(t[3].rstrip(";")))
    got, dbu, inside, stmt = [], None, False, ""
    with open(parent_def, errors="replace") as fh:
        for line in fh:
            if not inside:
                if line.startswith("UNITS DISTANCE MICRONS"):
                    dbu = float(line.split()[3])
                inside = line.startswith("COMPONENTS ")
                continue
            if line.startswith("END COMPONENTS"):
                break
            stmt += line
            if not line.rstrip().endswith(";"):
                continue
            t, stmt = stmt.split(), ""
            if len(t) < 3 or t[0] != "-" or t[2] not in masters:
                continue
            k = next((i for i, w in enumerate(t) if w in ("PLACED", "FIXED", "COVER")), None)
            if k is None or t[2] not in size:
                raise ValueError("core %s (%s): %s" % (t[1], t[2], "not placed" if k is None else "no LEF SIZE"))
            w, h = size[t[2]]
            got.append(dict(inst=t[1].replace("\\", ""), master=t[2], x=float(t[k + 2]) / dbu, y=float(t[k + 3]) / dbu, w=w, h=h, orient=DEF_ORIENT[t[k + 5]]))
    return got


def listed_core_shas(meta, masters):
    """-> {master: database sha256 or None}: run_meta.json, else the core's database named by OT_MDRC_CORE_ODB_MAP (cores given as DEF)"""
    shas = {m: (meta.get("core_db_sha256") or {}).get(m) for m in masters}
    extra = os.environ.get("OT_MDRC_CORE_ODB_MAP")
    named = json.loads(Path(extra).read_text()) if extra and os.path.isfile(extra) else {}
    for m in masters:
        if not shas[m] and os.path.isfile(str(named.get(m) or "")):
            shas[m] = sha256_file(named[m])
    return shas


def nested_holders(cells, masters):
    """-> {core inside another core: [the filled cores it sits in directly], None = this run does not say}"""
    plain = lambda n: re.sub(r"\$\d+$", "", n)
    if "holders" in cells:
        return {plain(m): sorted(set(h)) for m, h in cells["holders"].items()}
    got = {m: None for m in {plain(m) for m in cells.get("filled") or {}} - masters}        # written before 12-26
    lists = {plain(m): {plain(c) for c in below} for m, below in (cells.get("nested_cells_empty") or {}).items()}
    for c in set().union(*lists.values()) if lists else ():
        at = [m for m in lists if c in lists[m]]       # every filled core around an empty cell lists it: a single one is the direct parent
        got[c] = at if len(at) == 1 else None
    return got


def _pin_cut_places(out, res, parent_def=None):
    out, warn = Path(out), res["warnings"]
    meta = json.loads((out / "run_meta.json").read_text())
    res["parent_def_sha256"] = meta.get("parent_def_sha256")        # the publish step takes a later look only for the same parent
    cells = json.loads((out / "parent_cells.json").read_text())
    masters = {r["master"] for r in cells.get("hard_core_insts", [])}
    inner = nested_holders(cells, masters)
    # kept with the run, also when there is no table yet: the record step removes the parent DEF, and a later table is looked up again without it
    saved = out / "core_placements.json"
    keep = json.loads(saved.read_text()) if saved.is_file() else {}
    if keep.get("parent_def_sha256") != meta.get("parent_def_sha256") or "placements" not in keep:
        pdef = parent_def or meta.get("parent_def") or ""
        if not os.path.isfile(pdef) or sha256_file(pdef) != meta.get("parent_def_sha256"):
            raise ValueError("parent DEF %s changed or is gone: placements unknown" % pdef)
        keep = dict(parent_def_sha256=meta["parent_def_sha256"], core_db_sha256=listed_core_shas(meta, masters | {h for v in inner.values() for h in v or ()}),
                    placements=core_placements(pdef, sorted((out / "lefs").glob("*")), masters))
        saved.write_text(json.dumps(keep, indent=1))
    path = pin_cut_table()
    if path is None:
        warn.append("table %s not found (OT_PIN_CUT_GAPS, beside the tool, OT_TOOLSTALE_RT): the accepted pin cuts of this parent's cores were NOT looked at" % PIN_CUT_TABLE)
        return
    rows = read_pin_cuts(path)
    res.update(table=str(path), table_sha256=sha256_file(path), table_rows=len(rows))
    names = {r["core"] for r in rows}
    listed = masters & names
    plain = lambda n: re.sub(r"\$\d+$", "", n)       # a second holder of one nested core carries it as NAME$N
    for m in sorted({plain(r["master"]) for r in cells.get("empty_allowed", [])} & names):
        warn.append("core %s is in the table and in the parent but was left empty: its places were NOT looked at" % m)
    res["nested_not_looked_at"] = sorted(set(inner) & names)       # inside another core: this parent's DEF does not place them
    shas = keep["core_db_sha256"]
    # COORD 12-26: the merged DRC of the core's DIRECT parent answers for these places; it is named by the full sha of the database used here (None = not known)
    res["nested"] = [dict(core=m, direct_parents=None if inner[m] is None else [
        dict(core=h, core_db_sha256=shas.get(h) or (meta.get("core_db_sha256") or {}).get(h)) for h in inner[m]]) for m in res["nested_not_looked_at"]]
    by_sha = {}
    for r in rows:
        by_sha.setdefault(r["db"], []).append(r)
    for m in sorted(masters):
        if not shas.get(m):
            warn.append("core %s: its database sha256 is unknown here (%s): its places were NOT looked at"
                        % (m, "the table has rows for this name" if m in listed else "its name is not in the table, which proves nothing"))
        elif m in listed and shas[m] not in by_sha:
            res["other_versions"].append(dict(core=m, core_db_sha256=shas[m]))        # a listed name with another database: no accepted place
    todo = [(p, r) for p in keep["placements"] for r in by_sha.get(shas.get(p["master"]) or "", ())]
    if not todo:
        return
    waived = set()
    if (out / "net_witness.json").is_file():
        import merged_net_witness as NW
        waived = NW.load_valid(out, meta.get("parent_def_sha256")) or set()
    marks = [json.loads(line) for line in (out / "new_markers.jsonl").open()]
    for p, r in todo:
        # the checked window of this very instance: same master, same outline (the GDS outline may lie a little inside the LEF outline)
        full = place_box([0, 0, p["w"], p["h"]], p["x"], p["y"], p["w"], p["h"], p["orient"])
        seen = any(c["master"] == p["master"] and all(abs(a - b) <= 0.5 for a, b in zip(c["bbox"], full)) for c in cells["hard_core_insts"])
        for box in r["boxes"]:
            at, g = place_box(box, p["x"], p["y"], p["w"], p["h"], p["orient"]), PIN_CUT_HALO_UM
            hit = [k for k in marks if k["bbox"][0] <= at[2] + g and k["bbox"][2] >= at[0] - g and k["bbox"][1] <= at[3] + g and k["bbox"][3] >= at[1] - g]
            same = [k for k in hit if (k["category"], tuple(k["bbox_dbu"]), k["window"]) in waived]
            real = [k for k in hit if k not in same]
            cats = {}
            for k in real:
                cats[k["category"]] = cats.get(k["category"], 0) + 1
            res["places"].append(dict(inst=p["inst"], core=p["master"], core_db_sha256=r["db"], orient=p["orient"], pin=r["pin"], layer=r["layer"],
                                      core_box_um=box, parent_box_um=at, searched=r["searched"], status="NOT LOOKED AT" if not seen else "marker here" if real else "place clean",
                                      markers=cats, same_pin_landings=len(same)))
            if not seen:
                warn.append("%s %s %s: no checked window has this instance's outline, the place was NOT looked at" % (p["inst"], r["pin"], r["layer"]))


def pin_cut_places(out, parent_def=None):
    """-> the accepted pin-cut places of this parent, also written to <out>/pin_cut_places.json; every gap is a loud warning, never silence"""
    res = dict(table=None, table_sha256=None, table_rows=0, halo_um=PIN_CUT_HALO_UM, places=[], other_versions=[], nested_not_looked_at=[], nested=[],
               warnings=[])
    try:
        _pin_cut_places(out, res, parent_def)
    except Exception as exc:  # noqa: BLE001
        res["warnings"].append("pin-cut places NOT looked at: %r" % (exc,))
    n = {s: sum(p["status"] == s for p in res["places"]) for s in ("place clean", "marker here", "NOT LOOKED AT")}
    res["counts"] = n
    (Path(out) / "pin_cut_places.json").write_text(json.dumps(res, indent=1))
    for w in res["warnings"]:
        print("WARNING PIN-CUT-GAPS: " + w, file=sys.stderr)
    return res


def pin_cuts(a):
    """look a FINISHED run up again, e.g. with a newer table; writes pin_cut_places.json and leaves the verdict alone.  `merged_drc_queue.py publish --results DIR` then
    writes the row from it.  A run of a tool before 12-26 kept no placements and its record step removed the parent DEF: give it with --parent-def (the sha must match)"""
    if not (Path(a.out) / "run_complete").is_file():
        raise SystemExit("%s: the run did not complete" % a.out)
    if a.table:
        os.environ["OT_PIN_CUT_GAPS"] = a.table
    res = pin_cut_places(a.out, a.parent_def)
    for p in res["places"]:
        print("\t".join(str(p[k]) for k in ("status", "inst", "core", "pin", "layer", "parent_box_um", "searched", "markers")))
    print(json.dumps(dict(counts=res["counts"], table_sha256=res["table_sha256"], warnings=len(res["warnings"]))))
    return 1 if res["warnings"] or res["counts"]["marker here"] else 0


def _verdict(a, out):
    (out / "verdict.json").unlink(missing_ok=True)
    if (out / "run_meta.json").is_file() and not (out / "run_complete").is_file():
        raise ValueError("run did not complete (no run_complete sentinel): window evidence may be stale")
    if getattr(a, "_witness_cores", None) is None:        # verdict alone (not via run): the same-pin witness inputs come from run_meta.json
        a._witness_cores = witness_cores_from_meta(out)
        if a._witness_cores:
            hydrate_run_args(a, out)
    cells = json.loads((out / "parent_cells.json").read_text())
    hier = json.loads((out / "compare.json").read_text()) if (out / "compare.json").is_file() else None
    if (out / "win" / "merged_windows.json").is_file():
        try:
            cmp = window_compare(out, cells, getattr(a, "halo_um", 1.0))
        except (OSError, ValueError, KeyError, ElementTree.ParseError) as exc:
            v = dict(verdict="ERROR", problems=[f"Incomplete flat-window evidence: {exc}"])
        else:
            # A DEF-only witness cannot account for externally supplied geometry.
            if not cells.get("pg_overlays") and getattr(a, "_witness_cores", None) is not None:
                _net_witness(a, out, a._witness_cores)        # needs the new_markers.jsonl just written; it used to run BEFORE it existed and was always "skipped"
            if not cells.get("pg_overlays") and (out / "run_meta.json").is_file():
                cmp = apply_witness(cmp, out, json.loads((out / "run_meta.json").read_text()).get("parent_def_sha256"))
            (out / "compare_windows.json").write_text(json.dumps(cmp, indent=1))
            v = judge(cmp, cells, hier)
    else:
        v = judge(hier or {}, cells)
    _bind(v, out)
    empty = nested_logic_empty(out, getattr(a, "_witness_cores", None))
    v["nested_logic_checked"] = True
    if (out / "new_markers.jsonl").is_file() and (out / "run_meta.json").is_file():
        v["pin_cut_places"] = pin_cut_places(out)              # COORD 12-26: named places of accepted pin cuts; reports, never relaxes
    if layout_empties(out):
        v["nested_empty_cells"] = layout_empties(out)          # every empty cell under a filled core, memories and ROMs included
    if empty:
        v["nested_logic_empty"] = empty
        if v["verdict"] == "PASS":
            v["verdict"] = "UNVERIFIABLE"
            v["problems"] = list(v.get("problems") or []) + ["logic cells are empty inside the filled core(s): %s" % empty]
    if v["verdict"] == "PASS" and not (out / "run_meta.json").is_file():
        v["verdict"] = "NOT-BOUND"        # N4: a re-judged legacy dir has no parent-DEF/core/deck binding: evidence only, never a PASS
        v["problems"] = list(v.get("problems") or []) + ["no run_meta.json: verdict is not bound to a parent DEF / core GDS"]
    if v["verdict"] == "PASS" and v.get("deck") == "stack13-full":
        v["verdict"] = "REPORT-ONLY"
    if v["verdict"] == "PASS" and v.get("deck_sha256") not in DECK_PINS:
        v["verdict"] = "FAIL"
        v["problems"] = list(v.get("problems") or []) + ["BEOL deck is not the pinned calibration deck (sha256 %s)" % v.get("deck_sha256")]
    (out / "verdict.json").write_text(json.dumps(v, indent=1))
    print(json.dumps(v))
    return 0 if v["verdict"] == "PASS" else 1


def selftest(a):
    """Run the signed-core control and cross-boundary M4 overlap / V6 spacing seeds."""
    out = Path(a.out).resolve()
    out.mkdir(parents=True, exist_ok=True)
    core = os.path.realpath(a.core_gds)
    if a.local:
        P = dict(out=str(out), tool=str(HERE), core=os.path.dirname(core))
    else:
        P = dict(out="/out", tool="/tool", core="/core")
    deck_dir = out / "deck"
    deck_dir.mkdir(exist_ok=True)
    (deck_dir / "beol.awk").write_text(BEOL_AWK)
    stage_stack(out)
    O = P["out"]
    lines = ["set -e", "cd %s" % O,
             "klayout -b -r %s/merged_gds_drc_pya.py -rd mode=selftest -rd core_gds=%s/%s -rd out_dir=%s > %s/selftest.log 2>&1"
             % (P["tool"], P["core"], os.path.basename(core), O, O),
             "awk -f %s/deck/beol.awk %s > %s/deck/beol.lydrc" % (O, stack_inputs(out, O)[0], O),
             deck_pin_line("%s/deck" % O)]
    for v in ("clean", "seeded"):
        lines += window_lines("%s/%s" % (O, v), P["tool"], "%s/deck/beol.lydrc" % O)
    lines.append("echo OT_MGD_SELFTEST_DONE")
    (out / "run.sh").write_text("\n".join(lines) + "\n")
    if a.local:
        cmd = ["bash", str(out / "run.sh")]
    else:
        cmd = ["docker", "run", "--rm", "--memory", "%dg" % a.mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()), "-v", "%s:/out" % out,
               "-v", "%s:/tool:ro" % HERE, "-v", "%s:/core:ro" % os.path.dirname(core), a.image, "bash", "/out/run.sh"]
    with open(out / "run.log", "w") as fh:
        rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if rc or "OT_MGD_SELFTEST_DONE" not in (out / "run.log").read_text():
        print(json.dumps(dict(verdict="ERROR", problems=["selftest run rc %d (see %s/run.log)" % (rc, out)])))
        return 2
    res = {}
    for v in ("clean", "seeded"):
        cells = json.loads((out / v / "parent_cells.json").read_text())
        cmp = window_compare(out / v, cells, 1.0)
        res[v] = dict(new_hardcore=cmp["new_hardcore"], per_category=cmp["per_category"], merged=cmp["merged_markers"],
                      parent_only=cmp["parent_only_markers"], macros_only=cmp["macros_only_markers"])
    seeded_dir = out / "seeded"
    targets = json.loads((seeded_dir / "seed_targets.json").read_text())
    if set(targets) != {"SHORT.M4", "V6.S.1-2-3", "SHORT.M8"}:
        raise ValueError("Calibration requires every cross-boundary seed target (M4 overlap + zero-gap abutment, V6.S, M8 overlap)")
    targets = {c: (v if isinstance(v[0], list) else [v]) for c, v in targets.items()}     # old fixtures: one box per category
    detected = {"%s#%d" % (c, i): False for c, boxes in targets.items() for i in range(len(boxes))}
    with (seeded_dir / "new_markers.jsonl").open() as markers:
        for line in markers:
            marker = json.loads(line)
            category = marker["category"]
            if marker["zone"] != GATING_ZONE or category not in targets:
                continue
            a, b, c, d = marker["bbox_dbu"]
            for i, (x0, y0, x1, y1) in enumerate(targets[category]):
                if a <= x1 + 1 and c >= x0 - 1 and b <= y1 + 1 and d >= y0 - 1:
                    detected["%s#%d" % (category, i)] = True
    ok = res["clean"]["new_hardcore"] == 0 and all(detected.values())
    res["seeded"]["detected_at_seed"] = detected
    res["verdict"] = "PASS" if ok else "FAIL"
    (out / "selftest.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res))
    return 0 if ok else 1


# COREGDS-R2: every file merged_gds_drc.py needs beside it when it is launched from a kit / ECO dir / queue host; every launch path must copy
# ALL of them (test_mgd_launch_files.py checks the copy lists).  apply_witness / _net_witness import the two merged_net_witness modules.
MGD_TOOL_FILES = ("abstract_exact.py", "abstract_detail.py", "kvpc_exact_m45.py", "merged_gds_drc.py", "merged_gds_drc_pya.py",
                  "merged_net_witness.py", "merged_net_witness_odb.py", "view_sources.py")


def _short_markers(out):
    try:
        with (Path(out) / "new_markers.jsonl").open() as fh:
            return any('"category":"SHORT.' in ln for ln in fh)
    except OSError:
        return False


def pack_dirs():
    """COREGDS-R2: shared core-GDS packs (<master>__<sha256(view LEF)[:12]>.gds + .gds.json), one per host; OT_CORE_GDS_PACK = ':' list"""
    env = os.environ.get("OT_CORE_GDS_PACK")
    if env:
        return [Path(x) for x in env.split(":") if x]
    import glob
    return [Path(x) for x in sorted(glob.glob("/srv/opentallas-scratch*/claude/COREGDS-PACK"))]


def _gds_meta(gds):
    try:
        meta = json.loads(Path(gds).with_suffix(".gds.json").read_text())
    except (OSError, ValueError):
        return {}
    return meta if isinstance(meta, dict) else {}


def core_db_sha(src):
    """sha256 of the routed ODB a core input stands for: the .odb itself, or db_sha256 of a core GDS's .gds.json; else None"""
    src = str(src)
    try:
        if src.endswith(".odb"):
            return sha256_file(src)
        d = str(_gds_meta(src).get("db_sha256") or "") if src.endswith(".gds") else ""
    except OSError:
        return None
    return d if re.fullmatch(r"[0-9a-f]{64}", d) else None


_REGISTRY = {}


def _view_registry(master):
    """view_sources entries for one master from the explicit file OT_VIEW_SOURCES (a kit never guesses a tree to walk)"""
    env = os.environ.get("OT_VIEW_SOURCES")
    if not env:
        return []
    if (env, master) not in _REGISTRY:
        _REGISTRY[(env, master)] = [e for e in VS.load(env) if e["master"] == master]
    return _REGISTRY[(env, master)]


def view_source(lef):
    """-> (source ODB sha256 or None, why not) of the bound view `lef`: <view>.odb.sha beside it ("<db sha> <LEF sha> [note]"),
    else the explicit registry by these LEF bytes / the Liberty beside them.  Never raises: what cannot be read names nothing"""
    if VS is None:
        return None, "view_sources.py is not beside this tool"
    try:
        lef = Path(lef)
        master = macro_name(lef)
        for side in (lef.with_suffix(".odb.sha"), lef.parent / (master + ".odb.sha")):
            if side.is_file():
                f = side.read_text().lower().split()
                if not f or not re.fullmatch(r"[0-9a-f]{64}", f[0]):
                    return None, "unreadable %s" % side
                if len(f) < 2 or f[1] != sha256_file(lef):
                    return None, "%s %s" % (side, "does not say which LEF bytes it is for" if len(f) < 2 else "was written for other LEF bytes")
                return f[0], None
        res = VS.resolve(master, _view_registry(master), VS.kit_libs(lef, master), lambda: VS.geom_of_lef(lef.read_text(), master),
                         sha256_file(lef))
    except Exception as exc:  # noqa: BLE001 - a flag, never a gate
        return None, "source database not looked up: %s: %s" % (type(exc).__name__, exc)
    return (res["odb"], None) if res["odb"] else (None, "view names no source database (no %s.odb.sha): %s" % (master, res["why"]))


def _candidates(lef):
    """the core GDS a bound view may take, in search order: <view>.gds beside the LEF, then the pack entries of these LEF bytes"""
    out = [Path(lef).with_suffix(".gds")]
    try:
        key = "%s__%s.gds" % (macro_name(lef), sha256_file(lef)[:12])
    except OSError:
        key = None
    if key:
        out += [d / key for d in pack_dirs()]
    return [g for g in out if g.is_file()]


def core_gds_of(lef):
    """the real core layout of a bound view: the candidate cut from exactly the database the view was cut from when both are
    known (SIGNOFF-INTEG 12-03), else the first one found as before.  -> Path or None"""
    found = _candidates(lef)
    if not found:
        return None
    want = view_source(lef)[0]
    if want:
        for g in found:
            if core_db_sha(g) == want and _gds_meta(g).get("view_lef_sha256") in (None, sha256_file(lef)):
                return g
    return found[0]


def core_flag(lef, gds):
    """what is known about the layout `gds` filling the view `lef`: exact true / false / unknown with both database shas"""
    want, why = view_source(lef)
    got = core_db_sha(gds) if gds else None
    exact = "unknown" if not want or not got else "true" if want == got else "false"
    out = dict(exact=exact, view_db=want, core_db=got)
    if why:
        out["why"] = why
    return out


def exact_of(flags):
    """one flag for a set of cores: false if any is, else unknown if any is, else true"""
    got = {f["exact"] for f in flags.values()}
    return "false" if "false" in got else "unknown" if "unknown" in got else "true"


def _first_gds_of(lef):
    """the layout chosen before databases were known: <view>.gds beside the LEF, else the first pack entry"""
    g = Path(lef).with_suffix(".gds")
    if g.is_file():
        return g
    try:
        key = "%s__%s.gds" % (macro_name(lef), sha256_file(lef)[:12])
    except OSError:
        return None
    for d in pack_dirs():
        if (d / key).is_file():
            return d / key
    return None


def _selection(lefs, choose):
    """(cores, allow_empty regex, {master: (lef, gds)}) of one way of choosing the core layouts"""
    cores, empty, used = [], [], {}
    for l in lefs:
        m = macro_name(l)
        g = choose(l)
        if g is not None:
            cores.append((m, str(g)))
            empty += [re.escape(c) for c in nested_memories(g)]
            used[m] = (l, str(g))
        else:
            empty.append(re.escape(m))
    return cores, "|".join(sorted(set(empty), key=empty.index)) or "", used


_CUT_METALS = {"V4": ("M4", "M5"), "V5": ("M5", "M6"), "V6": ("M6", "M7")}      # = core_cut_keepout.CUT_METALS


def _corridor_cut_missing(c):
    """cut layers a corridor receipt must carry: every cut that touches a corridor metal layer (rule v2 of corridor_view.py)"""
    have = set((c.get("cut_layers") or {}))
    need = {cut for cut, ms in _CUT_METALS.items() if set(ms) & set(c.get("layers") or {})}
    miss = sorted(need - have)
    if c.get("rule") != "grow-before-clip-v2":
        miss = miss or sorted(need)
    return miss


def corridor_views(used):
    """{master: corridor receipt summary} of the bound views that corridor_view.py made (the pack entry of the view bytes says so)"""
    out = {}
    for m, (l, g) in sorted(used.items()):
        meta = _gds_meta(g)
        c = meta.get("corridor")
        if not isinstance(c, dict):
            continue
        try:
            sha = sha256_file(l)
        except OSError:
            sha = None
        ok = c.get("verdict") == "PASS" and c.get("lef_sha256") == sha == meta.get("view_lef_sha256")
        miss = _corridor_cut_missing(c)
        if miss:                       # CORRIDOR2 12-05: a metal-only corridor view cannot keep parent vias off core cuts (V5.S.1-2-3)
            ok = False
        out[m] = dict(cut_layers=c.get("cut_layers"), cut_layers_missing=miss, rule=c.get("rule"),lef_sha256=sha, verdict="PASS" if ok else "FAIL", base_lef_sha256=c.get("base_lef_sha256"),
                      odb_sha256=c.get("odb_sha256"), odb_verified=c.get("odb_verified"), guard_nm=c.get("guard_nm"),
                      layers=sorted(c.get("layers") or {}), windows_um=c.get("windows_um"), tool_sha256=c.get("tool_sha256"),
                      empty_cells=c.get("gds_empty_cells"))
    return out


def kit_plan(kit):
    """-> dict(required, gated views, cores [(master, gds)], lefs, allow_empty, parent_def, design, exact, core_exact) for a kit
    dir; first_selection = (cores, allow_empty) as chosen without database knowledge, when that differs"""
    kit = Path(kit)
    lefs = sorted(str(p) for p in (kit / "macros").glob("*.lef")) if (kit / "macros").is_dir() else []
    gated = [l for l in lefs if needs_gate(l)]
    # KIT-BIND 12-06: a hard LOGIC core bound with a blanket view (not gated) was answered NOT-REQUIRED, so a SIGNED record carried no
    # merged-DRC check at all (arm4 dchn, sle_st_a, hd_host, kv3_sys_SD).  Generated memories / PMA stay empty-allowed (owner 12-05);
    # every other macro view is a hard core and takes the gate; a core without GDS for these LEF bytes is NOT RUN (never judged as empty).
    gated = gated + [l for l in lefs if l not in gated and is_hard_core(l)]
    first, first_empty, first_used = _selection(lefs, _first_gds_of)
    try:
        cores, allow_empty, used = _selection(lefs, core_gds_of)
    except Exception:  # noqa: BLE001 - an exact layout that cannot be read is not picked
        cores, allow_empty, used = first, first_empty, first_used
    flags = {m: core_flag(l, g) for m, (l, g) in used.items()}
    extra = dict(exact=exact_of(flags), core_exact=flags)
    # CORRIDOR-GATE 12-05 (Fable R3 Q7): a GATED view (the parent may route over the core) with no core layout for exactly these
    # LEF bytes would be left EMPTY by _selection, so the merged DRC of that core is vacuous.  It is named here and gate_check
    # answers NOT RUN.  A corridor view made by corridor_view.py --pack carries its receipt in the pack entry.
    no_gds = []
    for l in gated:
        try:
            if macro_name(l) not in used:
                no_gds.append(Path(l).name)
        except OSError:
            no_gds.append(Path(l).name)
    extra.update(no_core_gds=no_gds, corridor_views=corridor_views(used))
    if (first, first_empty) != (cores, allow_empty):
        extra["first_selection"] = dict(cores=first, allow_empty=first_empty)
    design = None
    cfg = kit / "config.mk"
    if cfg.is_file():
        mm = re.search(r"^export\s+DESIGN_NAME\s*\??=\s*(\S+)", cfg.read_text(), re.M)
        design = mm.group(1) if mm else None
    defs = sorted(kit.glob("run/results/asap7/*/base/6_final.def"))
    return dict(required=bool(gated), gated=gated, cores=cores, lefs=lefs, allow_empty=allow_empty,
                parent_def=str(defs[-1]) if defs else None, design=design, **extra)


def nested_memories(gds):
    """generated memory macros (ot_sram_* / ot_rom_*, no GDS of their own) that the core GDS carries as empty cells, from
    the <core>.gds.json that core-gds writes; they are UNCHECKED like top-level generated memories.  Other empty cells
    stay missing (gate FAIL)."""
    meta = Path(str(gds) + ".json")
    if not meta.is_file():
        return []
    return sorted(c for c in json.loads(meta.read_text()).get("empty_cells") or [] if re.match(r"ot_(sram|rom)_", c))


def macro_name(lef):
    with open(lef) as fh:
        for ln in fh:
            mm = re.match(r"MACRO\s+(\S+)", ln)
            if mm:
                return mm.group(1)
    return Path(lef).stem


def kit_run(a):
    """kit post-route step: NOT-REQUIRED (no exact-abstract view bound) or the gate on 6_final.def"""
    kp = kit_plan(a.kit)
    out = Path(a.out or Path(a.kit) / "merged_gds_drc")
    out.mkdir(parents=True, exist_ok=True)
    if not kp["required"]:
        (out / "verdict.json").write_text(json.dumps(dict(verdict="NOT-REQUIRED", **kp), indent=1))
        return 0
    miss = [Path(g).name for g in kp["gated"] if core_gds_of(g) is None]
    if miss or not kp["parent_def"] or not kp["design"]:
        v = dict(verdict="ERROR", problems=["exact-abstract view without its core GDS: %s" % miss] if miss else
                 ["no 6_final.def / DESIGN_NAME in the kit"], **kp)
        (out / "verdict.json").write_text(json.dumps(v, indent=1))
        print(json.dumps(v)[:400])
        return 2
    ns = argparse.Namespace(parent_def=kp["parent_def"], design=kp["design"], core=["%s=%s" % c for c in kp["cores"]],
                            lef=kp["lefs"], allow_empty=kp["allow_empty"], halo_um=a.halo_um, out=str(out), hier=getattr(a, "hier", False),
                            image=a.image, mem_gb=a.mem_gb, local=a.local, deck=a.deck)
    alt = kp.get("first_selection")
    differs = bool(alt) and alt["cores"] != kp["cores"]
    p = out / "verdict.json"
    flags = dict(exact=kp["exact"], core_exact=kp["core_exact"])
    rc, error, raised = None, None, None
    try:
        rc = run(ns)
        got = json.loads(p.read_text()).get("verdict")
        if got not in ("PASS", "FAIL"):
            error = "verdict %s: %s" % (got, str(json.loads(p.read_text()).get("problems"))[:300])
    except Exception as e:  # noqa: BLE001
        raised, error = e, "%s: %s" % (type(e).__name__, str(e)[:300])
    if error and differs:                         # the exact pick gave no measured verdict: once more with the usual pick
        aside = out / "exact_attempt"
        shutil.rmtree(aside, ignore_errors=True)
        aside.mkdir()
        for f in list(out.iterdir()):
            if f != aside:
                os.replace(f, aside / f.name)
        ns.core, ns.allow_empty = ["%s=%s" % tuple(c) for c in alt["cores"]], alt["allow_empty"]
        views = {macro_name(l): l for l in kp["lefs"]}
        used = {m: core_flag(views[m], g) for m, g in alt["cores"]}
        flags = dict(exact="false", core_exact=used, exact_reason="the run with the exact build gave no measured verdict (%s); "
                     "judged with the usual pick" % error)
        rc = run(ns)
    elif raised is not None:
        raise raised
    try:                                          # which build each core layout is: flags beside the verdict
        v = json.loads(p.read_text())
        v.update(flags)
        p.write_text(json.dumps(v, indent=1))
    except (OSError, ValueError):
        pass
    return rc


def core_gds(a):
    """signed core DB -> <master>.gds (top cell = master; std cells from the platform GDS), published beside an exact-abstract
    view so kits can run the merged-GDS gate without the signed archive"""
    out = Path(a.out).resolve()
    work = out.parent / (out.name + ".work")
    work.mkdir(parents=True, exist_ok=True)
    src = os.path.realpath(a.db)
    lefdir = work / "lefs"
    lefdir.mkdir(exist_ok=True)
    for l in a.lef:
        (lefdir / os.path.basename(l)).write_bytes(Path(l).read_bytes())
    macro_lefs = ["/lefs/%s" % os.path.basename(l) for l in a.lef]

    def tech_command(staged_dir, container_dir):
        template = stack_inputs(staged_dir, container_dir)[1]
        lefs = stream_lefs(staged_dir, container_dir) + macro_lefs
        return (f"python3 {ORFS}/util/generate_klayout_tech.py --template {template} --output /w/k.lyt "
                f"--lef-files {' '.join(shlex.quote(l) for l in lefs)}")

    sh = ["set -e"]
    if src.endswith(".odb"):
        legacy = work / "legacy_stack"
        legacy.mkdir(exist_ok=True)
        stage_stack(work)
        stage_stack(legacy, "stack14")
        # Read the native technology even when there is no routed shape on M14.
        (work / "w.tcl").write_text(
            f"read_db {{/src/{os.path.basename(src)}}}\n"
            'puts "OT_CORE_STREAM_HAS_M14 [expr {[[ord::get_db_tech] findLayer M14] ne "NULL"}]"\n'
            "write_def /w/core.def\n"
        )
        sh += [f"{OPENROAD} -no_init -exit /w/w.tcl > /w/w.log 2>&1",
               "if grep -Fxq 'OT_CORE_STREAM_HAS_M14 1' /w/w.log; then",
               tech_command(legacy, "/w/legacy_stack"),
               "else",
               tech_command(work, "/w"),
               "fi"]
        d = "/w/core.def"
    else:
        stage_stack(work, "stack14" if def_uses_m14(src) else STACK_CURRENT)
        sh.append(tech_command(work, "/w"))
        d = "/src/" + os.path.basename(src)
    sh.append("D=$(awk '/^DESIGN /{print $2; exit}' %s); klayout -b -r /tool/merged_gds_drc_pya.py -rd mode=core -rd in_def=%s "
              "-rd design_name=$D -rd master=%s -rd tech_file=/w/k.lyt -rd gds_files=%s -rd out_file=/w/core.gds > /w/core.log 2>&1"
              % (d, d, a.master, shlex.quote(" ".join(STD_GDS))))
    sh.append(check_stream_vias("/w/core.log"))
    sh.append("echo OT_CORE_GDS_DONE")
    (work / "run.sh").write_text("\n".join(sh) + "\n")
    cmd = ["docker", "run", "--rm", "--memory", "%dg" % a.mem_gb, "--user", "%d:%d" % (os.getuid(), os.getgid()),
           "-v", "%s:/w" % work, "-v", "%s:/tool:ro" % HERE, "-v", "%s:/lefs:ro" % lefdir, "-v", "%s:/src:ro" % os.path.dirname(src),
           a.image, "bash", "/w/run.sh"]
    with open(work / "run.log", "w") as fh:
        rc = subprocess.call(cmd, stdout=fh, stderr=subprocess.STDOUT)
    if rc or "OT_CORE_GDS_DONE" not in (work / "run.log").read_text():
        print("CORE-GDS-FAIL %s rc %d (%s)" % (a.master, rc, work))
        return 2
    os.replace(work / "core.gds", out)
    meta = json.loads((work / "core.gds.json").read_text())
    meta.update(db=src, gds=str(out), db_sha256=sha256_file(src))
    if getattr(a, "view_lef", None):
        meta.update(view_lef=os.path.realpath(a.view_lef), view_lef_sha256=sha256_file(a.view_lef))
    out.with_suffix(".gds.json").write_text(json.dumps(meta, indent=1))
    print("CORE-GDS %s %s empty %s" % (a.master, out, meta.get("empty_cells")))
    return 0


def _binding_ok(v, kp):
    """F4/F5/F6: a PASS counts only for THIS parent DEF, the pinned deck, the fixed halo and the kit-derived allow-empty regex"""
    return _bound_selection(v, kp) is not None


def _bound_selection(v, kp):
    """the (cores, allow_empty) the verdict is bound to: today's choice, or the one made without database knowledge (a database
    named after the run must not unbind the verdict); None when neither"""
    for sel in [kp] + ([kp["first_selection"]] if kp.get("first_selection") else []):
        try:
            if (kp.get("parent_def") is not None and v.get("parent_def_sha256") == sha256_file(kp["parent_def"])
                    and v.get("deck_sha256") in set(DECK_PINS) | PRIOR_DECK_SHA256 and v.get("deck") == "beol"
                    and v.get("halo_um") == DEFAULT_HALO_UM and v.get("allow_empty") == (sel.get("allow_empty") or "")
                    and v.get("tool_sha256") in {tool_sha256()} | PRIOR_TOOL_SHA256       # N2: tool and core GDS content bound too
                    and v.get("core_sha256") == {m: sha256_file(g) for m, g in sel.get("cores", [])}):
                return sel
        except OSError:
            pass
    return None


def gate_check(kit):
    """signoff.py: None when the kit binds no exact-abstract view, else dict(verdict PASS/FAIL/NOT RUN, ...)"""
    kp = kit_plan(kit)
    if not kp["required"]:
        return None
    p = Path(kit) / "merged_gds_drc" / "verdict.json"
    cv = kp.get("corridor_views") or {}
    bad_cv = sorted(m for m, c in cv.items() if c.get("verdict") != "PASS")
    if kp.get("no_core_gds") or bad_cv:              # CORRIDOR-GATE 12-05: never judge a routed-over core as an empty cell
        why = []
        if kp.get("no_core_gds"):
            why.append("gated view(s) %s have no core GDS for these LEF bytes (the merged DRC would leave the core EMPTY): file it "
                       "with corridor_view.py make --pack or core_gds_pack.py" % kp["no_core_gds"])
        if bad_cv:
            why.append("corridor receipt of %s is not PASS for the bound LEF bytes (or has no cut-layer keep-out, rule "
                       "grow-before-clip-v2: remake it with corridor_view.py make --cut-layer V4=45 --cut-layer V5=55)" % bad_cv)
        return dict(verdict="NOT RUN", reason="; ".join(why), gated=[Path(g).name for g in kp["gated"]],
                    no_core_gds=kp.get("no_core_gds"), corridor_views=cv)
    try:
        v = json.loads(p.read_text())
    except (OSError, ValueError):
        return dict(verdict="NOT RUN", reason="exact-abstract views %s bound; no merged-GDS DRC verdict at %s"
                    % ([Path(g).name for g in kp["gated"]], p), corridor_views=cv)
    verdict = v.get("verdict")
    if verdict != "FAIL" and (verdict != "PASS" or v.get("mode") != FLAT_MODE or not _binding_ok(v, kp)):
        verdict = "NOT RUN"
    sel = _bound_selection(v, kp) or kp                   # flags of the layouts the verdict judged
    views = {}
    for l in kp.get("lefs") or []:
        try:
            views[macro_name(l)] = l
        except OSError:
            pass
    flags = {m: core_flag(views[m], g) for m, g in sel.get("cores", []) if m in views}
    return dict(verdict=verdict, exact=exact_of(flags), core_exact=flags,
                problems=v.get("problems"), new_hardcore=v.get("new_hardcore"), new_parent=v.get("new_parent"),
                new_unchecked=v.get("new_unchecked"), gated=[Path(g).name for g in kp["gated"]], source=str(p),
                **({"corridor_views": cv} if cv else {}))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--parent-def", required=True)
    r.add_argument("--design", required=True)
    r.add_argument("--core", action="append", default=[], help="MASTER=signed 6_final.odb or .def (repeat)")
    r.add_argument("--lef", action="append", default=[], help="every non-std-cell LEF the parent DEF uses (repeat)")
    r.add_argument("--hier", action="store_true", help="also run the hierarchical full-chip deck (report only, never gates)")
    r.add_argument("--allow-empty", default="", help="regex of generated macros without GDS (UNCHECKED, not gating)")
    r.add_argument("--halo-um", type=float, default=1.0)
    r.add_argument("--deck", choices=("beol", "full", "stack13-full"), default="beol",
                   help="beol (gate), full (platform), stack13-full (report only, assumed M10-M13 rules)")
    r.add_argument("--pg-overlays", help="stack13-full only, JSON array of {path, top, sha256}, relative to manifest")
    r.add_argument("--out", required=True)
    r.add_argument("--image", default="openroad/orfs:asap7lock")
    r.add_argument("--mem-gb", type=int, default=64)
    r.add_argument("--local", action="store_true", help="run klayout/openroad here (inside the ORFS image), no docker")
    c = sub.add_parser("core-gds")
    c.add_argument("--db", required=True, help="signed 6_final.odb or .def")
    c.add_argument("--master", required=True)
    c.add_argument("--lef", action="append", default=[], help="LEFs of macros inside the core (SRAM ...)")
    c.add_argument("--out", required=True)
    c.add_argument("--view-lef", help="the bound exact-abstract view this core GDS is for (its sha256 goes into .gds.json)")
    c.add_argument("--image", default="openroad/orfs:asap7lock")
    c.add_argument("--mem-gb", type=int, default=32)
    k = sub.add_parser("kit")
    k.add_argument("--kit", required=True)
    k.add_argument("--out")
    k.add_argument("--halo-um", type=float, default=1.0)
    k.add_argument("--deck", choices=("beol", "full"), default="beol")
    k.add_argument("--image", default="openroad/orfs:asap7lock")
    k.add_argument("--mem-gb", type=int, default=64)
    k.add_argument("--local", action="store_true")
    k.add_argument("--hier", action="store_true")
    t = sub.add_parser("selftest")
    t.add_argument("--core-gds", required=True)
    t.add_argument("--out", required=True)
    t.add_argument("--image", default="openroad/orfs:asap7lock")
    t.add_argument("--mem-gb", type=int, default=32)
    t.add_argument("--local", action="store_true")
    v = sub.add_parser("verdict")
    v.add_argument("--out", required=True)
    v.add_argument("--parent-def", default=None, help="default: the run's (run_meta.json)")
    v.add_argument("--lef", action="append", default=None, help="default: the LEF copies of the run (<out>/lefs)")
    v.add_argument("--image", default=None, help="default: the run's")
    v.add_argument("--mem-gb", type=int, default=None, help="default: the run's")
    v.add_argument("--local", action="store_const", const=True, default=None, help="default: the run's")
    q = sub.add_parser("pin-cuts", help="look the accepted pin cuts (PIN-CUT-GAPS.tsv) of a finished run up again")
    q.add_argument("--out", required=True)
    q.add_argument("--table", help="default: as in the run")
    q.add_argument("--parent-def", help="the run's parent DEF put back elsewhere (used only when its sha256 is the run's)")
    a = ap.parse_args(argv)
    return {"pin-cuts": pin_cuts, "run": run, "kit": kit_run, "core-gds": core_gds, "selftest": selftest}.get(a.cmd, verdict)(a)


if __name__ == "__main__":
    sys.exit(main())
