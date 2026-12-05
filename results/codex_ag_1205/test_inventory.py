from inventory import inventory, routed_def
import hashlib


def test_indented_components_have_counts_and_full_digest(tmp_path):
    text = b"DESIGN example ;\nCOMPONENTS 2 ;\n    - a sram + PLACED ( 0 0 ) N ;\n - b sram ;\nEND COMPONENTS\nNETS 0 ;\n"
    f = tmp_path / "test.def"
    f.write_bytes(text)
    assert routed_def(f) == (hashlib.sha256(text).hexdigest(), {"sram": 2})


def test_ambiguous_candidates_do_not_become_a_clean_row():
    parts = {"lane": 2}
    cores = {"lane__abc": {"ram": 3}, "lane__def": {"different_ram": 1}}
    paths, _, gaps, _ = inventory(parts, cores, None, None, {})
    assert gaps and not paths


def test_nested_occurrences_and_top_level_sram():
    parts = {"lane": 4, "ot_sram_top": 2}
    cores = {"lane__abc": {"ot_sram_child": 3, "ot_qwen_tile_romleaf": 1}}
    record = {"static": {"lane": {"core": "lane__abc"}}}
    paths, _, gaps, _ = inventory(parts, cores, record, None, {})
    assert not gaps
    assert paths == {"lane>ot_sram_child": 12, "lane>ot_qwen_tile_romleaf": 4, "ot_sram_top": 2}


def test_sidecar_can_expose_cells_missing_from_candidate_inventory():
    cells = {"filled": {"lane": "core.gds"}, "empty_allowed": []}
    paths, _, gaps, _ = inventory({"lane": 1}, {}, {}, cells, {"lane": ["ot_qwen_tile_node"]})
    assert paths == {"lane>ot_qwen_tile_node": None}
    assert not gaps


def test_published_table_has_one_entry_per_ledger_pass():
    import csv
    import json
    import re
    from collections import Counter
    from pathlib import Path

    root = Path(__file__).parent
    baseline = list(csv.reader((root / "ledger.tsv").read_text().splitlines(), delimiter="\t"))
    passes = [(n, f[0], f[1]) for n, f in enumerate(baseline, 1) if f[5] == "PASS"]
    rows = json.loads((root / "hierarchy.json").read_text())
    table = list(csv.DictReader((root / "pass-coverage.tsv").open(), delimiter="\t"))
    assert passes == [(r["row"], r["odb"], r["record"]) for r in rows]
    assert passes == [(int(r["row"]), r["odb"], r["record"]) for r in table]
    assert Counter(r["die"] for r in rows) == {"qwen_compute": 85, "qwen_kvsys": 11, "s81": 2, "s81_head": 20}
    for rec, tsv in zip(rows, table):
        empty = {p.split(">")[-1] for p in rec["hierarchy"]}
        rom = {c for c in empty if re.fullmatch(r"ot_rom_\d+x\d+_m\d+", c)}
        assert set(rec["empty_rom"]) == rom
        assert set(rec["empty_non_rom"]) == empty - rom
        assert tsv["empty_non_rom"] == ",".join(sorted(empty - rom))
        if rec["gaps"]:
            assert tsv["coverage"] == "UNKNOWN"
        else:
            assert tsv["coverage"] == ("NON_ROM_EMPTY" if empty - rom else "ROM_ONLY_EMPTY" if rom else "NO_EMPTY")


def test_first_affected_family_regenerated_stream():
    import json
    from pathlib import Path

    root = Path(__file__).parent
    rows = json.loads((root / "hierarchy.json").read_text())
    first = next(row for row in rows if row["empty_non_rom"])
    assert first["row"] == 20
    stream = root / "strict-family" / "row20" / "merged"
    cells = json.loads((stream / "parent_cells.json").read_bytes())
    assert cells["missing"] == first["empty_non_rom"]
    assert not cells["empty_allowed"]
    assert set(cells["filled"]) == set(first["parent_instances"]) - set(cells["missing"])
    assert json.loads((stream / "run_meta.json").read_bytes())["parent_def_sha256"] == first["parent_def_sha256"]
    assert json.loads((stream / "verdict.json").read_bytes())["verdict"] == "ERROR"


def test_placed_replacement_signal_and_supply_geometry():
    import json
    from pathlib import Path

    lane = Path(__file__).parent / "replacement-sram" / "retry32"
    first = json.loads((lane / "initial-pins.json").read_text())
    fixed = json.loads((lane / "fixed-pins.json").read_text())
    assert first["signal_rectangles_differ"] == fixed["signal_terms"] == 1651
    assert fixed["signal_rectangles_differ"] == 0 and not fixed["missing_terms"]
    assert all(s["expected"] == s["actual"] == 105 and not s["exact"] for s in fixed["supply_shapes"].values())
