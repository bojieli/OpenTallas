"""Map measured join/trunk stages to sink-side relay_depth fragments."""
import argparse
from collections import defaultdict
import hashlib
import json
import mmap
from pathlib import Path
import re


FINAL = re.compile(
    rb'"(pvfin\.p([01])_(beat|data|epoch|valid)\[(\d+)\])": '
    rb'\["pin", "pvw_([01])__u_RH_r0\.o_(beat|data|epoch|valid)\[(\d+)\]", (\d+), false\]'
)
FINAL_WIDTHS = {"beat": 5, "data": 512, "epoch": 16, "valid": 1}


def read(path):
    return json.loads(path.read_text())


def ident(name):
    return re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9_]", "_", name)).strip("_")


def finalizer_paths(bind, pipes):
    lanes = {}
    with (bind / "bind_sinks.json").open("rb") as handle:
        with mmap.mmap(handle.fileno(), 0, access=mmap.ACCESS_READ) as sinks:
            for match in FINAL.finditer(sinks):
                sink, pair, field, bit, producer, source_field, source_bit, depth = match.groups()
                assert (pair, field, bit) == (producer, source_field, source_bit), match[0]
                key = int(pair), field.decode(), int(bit)
                assert key not in lanes, key
                sink = sink.decode()
                lanes[key] = int(depth) + pipes.get(sink, pipes.get(sink.split("[")[0], 0))
    expected = {(pair, field, bit) for pair in range(2)
                for field, width in FINAL_WIDTHS.items() for bit in range(width)}
    assert lanes.keys() == expected, expected - lanes.keys()
    assert len(set(lanes.values())) == 1
    return {"bits": len(expected), "cycles_per_pair": [lanes[pair, "valid", 0] for pair in range(2)]}


def add_intervals(bind, plan, intervals, pipes):
    part_types = {ident(part["name"]): part["type"] for part in plan["partitions"]}
    members = defaultdict(list)
    for bound_name, inst in read(bind / "bind_names.json").items():
        part, _, leaf = bound_name.partition(".")
        leaf = leaf.rsplit(".", 1)[-1]
        if part in part_types and leaf.startswith("u_"):
            members[inst].append((part, ident(leaf.removeprefix("u_"))))
    by_partition = defaultdict(dict)
    for inst, port, lo, hi, delta in intervals:
        ((part, leaf),) = members[inst]
        assert 0 <= lo <= hi and delta > 0
        for bit in range(lo, hi + 1):
            row_key = (leaf, port, bit)
            if row_key in by_partition[part]:
                raise ValueError(f"measured overlap for {inst}.{port}[{bit}]")
            terminal = f"{inst}.{port}"
            existing_pipe = pipes.get(f"{terminal}[{bit}]", pipes.get(terminal, 0))
            by_partition[part][row_key] = delta, existing_pipe

    groups = defaultdict(list)
    for part, type_name in part_types.items():
        groups[type_name].append(part)
    type_rows = {}
    type_variants = {}
    for type_name, parts in sorted(groups.items()):
        if not any(by_partition.get(part) for part in parts):
            continue
        rows = plan["partition_types"][type_name].get("relay_depth", [])
        signatures = defaultdict(list)
        for part in parts:
            signature = tuple(sorted(by_partition.get(part, {}).items()))
            signatures[signature].append(part)
        if len(signatures) == 1:
            signature, owners = next(iter(signatures.items()))
            type_rows[type_name] = make_fragments(rows, dict(signature), owners)
        else:
            type_variants[type_name] = [
                make_fragments(rows, dict(signature), owners)
                for signature, owners in signatures.items()
            ]
    return type_rows, type_variants


def make_fragments(rows, adjustments, owners):
    affected_ports = {(leaf, port) for leaf, port, _ in adjustments}
    replaced = [row for row in rows
                if row.get("side") == "sink" and
                (ident(row["inst"]), row.get("port", "i")) in affected_ports]
    old_per_bit = {}
    for row in replaced:
        if "bits" not in row or row.get("lockup"):
            raise ValueError(f"explicit bits and no lockup required to extend {row}")
        lo, hi = row["bits"]
        for bit in range(lo, hi + 1):
            key = ident(row["inst"]), row.get("port", "i"), bit
            if key in old_per_bit:
                raise ValueError(f"overlapping baseline relay_depth row for {key}")
            old_per_bit[key] = row
    merged = []
    other_baseline_pipes = []
    for key in sorted(old_per_bit.keys() | adjustments.keys()):
        leaf, port, bit = key
        old_row = old_per_bit.get(key)
        delta, recorded = adjustments.get(key, (0, 0))
        old_depth = old_row["D"] if old_row else 0
        if delta and recorded != old_depth:
            other_baseline_pipes.append(
                {"inst": leaf, "port": port, "bit": bit,
                 "bound_stages": recorded, "matched_relay_depth": old_depth})
        row = dict(old_row) if old_row else {"side": "sink", "inst": leaf, "port": port}
        row.pop("bits", None)
        row["D"] = old_depth + delta
        if delta:
            old_note = row.get("note")
            note = "CODEX3-KVPVFIX: align PV join, flag or result trunk stage"
            row["note"] = f"{old_note}; {note}" if old_note else note
        if merged and merged[-1][0] == row and merged[-1][2] + 1 == bit:
            merged[-1][2] = bit
        else:
            merged.append([row, bit, bit])
    addition = sum(delta for delta, _ in adjustments.values())
    new_rows = [dict(row, bits=[lo, hi]) for row, lo, hi in merged]
    return {
        "partitions": sorted(owners),
        "added_register_bits_per_instance": addition,
        "replace_exact_rows": replaced,
        "insert_rows": new_rows,
        "baseline_stage_sources_to_reconcile": other_baseline_pipes,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bind", type=Path)
    parser.add_argument("join", type=Path)
    parser.add_argument("trunk", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--plan", type=Path, help="preserved copy of the exact bound plan")
    args = parser.parse_args()
    provenance = read(args.bind / "provenance_bind.json")["provenance"]
    plan = (args.plan or Path(provenance["plan"])).read_bytes()
    digest = hashlib.sha256(plan).hexdigest()
    assert digest == provenance["plan_sha256"]
    join_raw = args.join.read_bytes()
    join = json.loads(join_raw)
    trunk = read(args.trunk)
    assert digest == join["plan_sha256"] == trunk["plan_sha256"]
    assert hashlib.sha256(join_raw).hexdigest() == trunk["held_join_rows_sha256"]
    intervals = join["intervals"] + [row for pair in trunk["pairs"].values() for row in pair["intervals"]]
    assert sum((hi - lo + 1) * d for _, _, lo, hi, d in intervals) == (
        join["added_register_bits"] + sum(pair["added_register_bits"] for pair in trunk["pairs"].values())
    )
    pipes = read(args.bind / "bind_core_input_pipe.json")
    rows, variants = add_intervals(args.bind, json.loads(plan), intervals, pipes)
    all_fragments = list(rows.values()) + [f for fs in variants.values() for f in fs]
    combined = sum(f["added_register_bits_per_instance"] * len(f["partitions"])
                   for f in all_fragments)
    assert combined == sum((hi - lo + 1) * d for _, _, lo, hi, d in intervals)
    finalizer = finalizer_paths(args.bind, pipes)
    result = {
        "plan_sha256": digest,
        "measured_join_sha256": hashlib.sha256(join_raw).hexdigest(),
        "measured_trunk_sha256": hashlib.sha256(args.trunk.read_bytes()).hexdigest(),
        "added_register_bits": combined,
        "common_header_first_edge": trunk["common_first_edge"],
        "finalizer_paths": finalizer,
        "schema_cap_16_rows": sum(row["D"] > 16 for f in all_fragments for row in f["insert_rows"]),
        "split_type_candidates": variants,
        "type_rows": rows,
    }
    args.output.write_text(json.dumps(result, indent=2) + "\n")
    print("types", len(rows), "split candidates", len(variants), "added registers", combined, "finalizer", finalizer)


if __name__ == "__main__":
    main()
