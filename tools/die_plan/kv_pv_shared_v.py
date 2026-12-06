#!/usr/bin/env python3
"""Derive KV PV V phase rows and replay their source-shared taps at 833 ps.

The source data are an unmodified native-composite bind, the full halfword
manifest from rtl/test/kv_pvalign_path/extract.py, and the ingress-strip map
from rtl/test/kv_pvalign_strip/sim_strip.py. Treat the output as a candidate
land_r8_extra table, applied after the existing V rows. The INNER rows retime
the original local paths (including an earlier tap), while crossing rows
preserve the actual bound member and change only its landing pad.

The replay exercises the actual binder delay cell, exact source bit identity,
and checked receiver ages. It models existing crossing transport at its output
cut point. A fresh full bind is needed to check implementation and geometry.
"""

import argparse
import collections
import hashlib
import json
import re
import subprocess
from pathlib import Path

import r8

HALF = 128
BANKS = 512
AS_BUILT_NETLIST = "die_bound_native_mission_lc_kst2.v"


def read_json(path):
    return json.loads(path.read_bytes())


def digest(path):
    with path.open("rb") as src:
        return hashlib.file_digest(src, "sha256").hexdigest()


def derive(bind, manifest, strip_map):
    sinks_path = bind / "bind_sinks.json"
    groups_path = bind / "bus_groups.json"
    sinks = read_json(sinks_path)
    names = {leaf: path.split(".", 1)[0]
             for path, leaf in read_json(bind / "bind_names.json").items()}
    paths = read_json(manifest)
    strips = read_json(strip_map)
    ports = {(m["sink"], m["port"]) for m in paths}
    halves = {(m["sink"], m["port"], m["lo"], m["hi"]) for m in paths}
    if (len(ports) != BANKS or len(paths) != 2 * BANKS
            or halves != {(s, p, lo, lo + HALF - 1) for s, p in ports for lo in (0, HALF)}
            or set(strips) != {f"{s}.{p}" for s, p in ports}
            or {v[0] for v in strips.values()} != {0, 1, 2}
            or len({v[1] for v in strips.values()}) != BANKS):
        raise ValueError("Expected both V halves and one traced strip for every bank")

    bound = collections.defaultdict(list)
    for group in read_json(groups_path)["landing"]:
        for member in group["members"]:
            if (group["sink"], member["sink_port"]) in ports:
                bound[group["sink"], member["sink_port"]].append((group, member))

    records, members = [], []
    local = collections.defaultdict(list)
    for path in paths:
        sink, port, lo, hi = (path[name] for name in ("sink", "port", "lo", "hi"))
        source, source_port = path["source"].rsplit(".", 1)
        part = names[sink]
        if path["intra"] != (part == names[source]):
            raise ValueError(f"{sink}.{port}: inconsistent source partition for {source}")
        vector = []
        for i in range(lo, hi + 1):
            kind, pin, stages, inverted = sinks[f"{sink}.{port}[{i}]"]
            stem, bit = pin.rsplit("[", 1)
            if (kind, stem, stages, inverted) != (
                    "pin", path["source"], path["land_v"] - path["pipe_v"], False):
                raise ValueError(f"{sink}.{port}[{i}]: source or transport differs from the manifest")
            vector.append(int(bit[:-1]))
        if vector != list(range(vector[0], vector[0] + HALF)):
            raise ValueError(f"{sink}.{port}: unsupported permuted halfword")
        strip, bank = strips[f"{sink}.{port}"]
        target = path["asb_v"] + path["land_c"] - path["asb_c"] + path["land_h"] - path["asb_h"] + strip
        delta = target - path["land_v"]
        if delta != strip - path["vdh"] or target < path["pipe_v"]:
            raise ValueError(f"{sink}.{port}: inconsistent target")
        row = dict(path, delta=delta, target=target, strip_depth=strip, bank=bank,
                   source_lo=vector[0], source_hi=vector[-1], part=part)
        records.append(row)
        if path["intra"]:
            local[part, source, source_port, tuple(vector)].append(row)
            if delta:
                asbuilt = path["asb_v"]
                if asbuilt != path["land_v"] - path["pipe_v"]:
                    raise ValueError(f"{sink}.{port}: unexpected existing INNER resize")
                members.append(dict(id=f"INNER:{part}:{sink}.{port}<-{source}@{asbuilt}",
                                    sink=sink, sink_part=part, src_part=part, sink_port=port,
                                    sink_bits=[[lo, hi]], source=source, source_port=source_port,
                                    asbuilt=asbuilt, landed=target - path["pipe_v"]))
            continue
        if delta < 0:
            raise ValueError(f"{sink}.{port}: crossing V needs an earlier tap")
        covered = set()
        for group, member in bound[sink, port]:
            bits = {i for a, b in member["sink_bits"] for i in range(a, b + 1)}
            if not bits.intersection(range(lo, hi + 1)):
                continue
            if (covered.intersection(bits) or not bits.issubset(range(lo, hi + 1))
                    or member["source"] != path["source"]
                    or member["asbuilt_stages"] != path["asb_v"]
                    or member["landed_stages"] + path["pipe_v"] != path["land_v"]):
                raise ValueError(f"{sink}.{port}: inconsistent crossing fragment")
            covered.update(bits)
            if delta:
                minimum = member["bound_stages"]
                landed = member["landed_stages"] + delta
                members.append(dict(id=r8.mkey(group, member), sink=sink, sink_part=part,
                                    src_part=group["src_part"], sink_port=port,
                                    sink_bits=member["sink_bits"], source=path["source"],
                                    asbuilt=member["asbuilt_stages"], bound=minimum,
                                    pad=landed - minimum, landed=landed, lane=member["lane"]))
        if covered != set(range(lo, hi + 1)):
            raise ValueError(f"{sink}.{port}[{lo}:{hi}]: incomplete crossing coverage")

    if len(members) != len({m["id"] for m in members}):
        raise ValueError("Repeated pad member")
    # A chain with several tap depths can share the common prefix. These prices
    # exclude physical tail replication and retain the original shortest path
    # in the baseline rather than claiming a saving from earlier taps.
    shared = sum(max(0, max(r["target"] - r["pipe_v"] for r in rs)
                        - max(r["land_v"] - r["pipe_v"] for r in rs))
                 for rs in local.values()) * HALF
    crossing = sum(r["delta"] for r in records if not r["intra"]) * HALF
    direct = sum(max(0, r["delta"]) for r in records if r["intra"]) * HALF
    summary = dict(halves=len(records), ports=len(ports), local_sources=len(local),
                   changed_local_halves=sum(r["intra"] and r["delta"] != 0 for r in records),
                   changed_crossing_halves=sum(not r["intra"] and r["delta"] != 0 for r in records),
                   estimated_added_shared_local_flops=shared,
                   estimated_added_unshared_local_flops=direct,
                   estimated_added_crossing_flops_upper=crossing,
                   estimated_added_v_flops_before_tail_replication=shared + crossing)
    table = dict(schema=r8.SCHEMA, die="qwen_kvsys", kind="kv_pv_shared_v",
                 inputs={p.name: digest(p) for p in (sinks_path, groups_path, manifest, strip_map,
                                                    bind / AS_BUILT_NETLIST)},
                 summary=summary, members=members)
    return table, records



def verify(bind, records):
    """Check source bit identity and the strip-aware V-D-H equation on a rebound view."""
    sinks = read_json(bind / "bind_sinks.json")
    pipes = read_json(bind / "bind_core_input_pipe.json")

    def observed(pin):
        kind, source, cycles, inverted = sinks[pin]
        if kind != "pin" or inverted:
            raise ValueError(f"{pin}: expected a non-inverted source pin")
        return source, cycles + pipes.get(pin, pipes.get(pin.rsplit("[", 1)[0], 0))

    header = collections.defaultdict(set)
    for pin in sinks:
        if not re.fullmatch(r"pvw_[01]__u_ctl\.in_(?:t|valid)\[\d+\]", pin):
            continue
        src, cycles = observed(pin)
        header[pin.split(".")[0], src.split(".")[0]].add(cycles)

    command = {}
    for pin in sinks:
        match = re.fullmatch(r"(native_composite_pv_\w+\.s[01])__bc\[\d+\]", pin)
        if match:
            src, cycles = observed(pin)
            command.setdefault(match[1], set()).add((src.split(".")[0], cycles))

    faults = []
    for row in records:
        src = row["source"]
        sink = row["sink"]
        port = row["port"]
        ((ctl, cmd),) = command[f"{sink}.{port[:2]}"]
        (hdr,) = header[ctl, src.split(".")[0]]
        want = row["asb_v"] + cmd - row["asb_c"] + hdr - row["asb_h"] + row["strip_depth"]
        reasons = set()
        if want != row["target"]:
            reasons.add("changed header or command phase")
        for off in range(HALF):
            pin = f'{sink}.{port}[{row["lo"] + off}]'
            driver, cycles = observed(pin)
            if driver != f'{src}[{row["source_lo"] + off}]':
                reasons.add("changed source bit")
            if cycles != want:
                reasons.add(f"observed {cycles}, want {want}")
        if reasons:
            faults.append(dict(sink=sink, port=port, lo=row["lo"], issues=sorted(reasons)))
    return dict(halfwords=len(records), failed_halfwords=len(faults), faults=faults)


def replay(bind, records, out):
    """Use one real shift chain per local source and keep terminal pipes separate."""
    modules = ["""`timescale 1ps/1ps
module tb;
reg clk = 0;
always begin #416 clk = 1; #417 clk = 0; end
integer tick = 0;
integer checks = 0;
integer early_bad = 0, late_bad = 0, crossing_bad = 0;
wire mut_early = $test$plusargs("early");
wire mut_late = $test$plusargs("late");
wire mut_crossing = $test$plusargs("crossing");
function automatic [127:0] tag(input integer tick, input integer src);
    reg [31:0] a;
    begin
        a = (tick + 19) * 32'h374a7c15 ^ src * 32'h27d4eb2f;
        tag = {a, ~a, a ^ 32'h925ba850, a + src};
    end
endfunction
"""]

    def delay(name, signal, depth):
        if depth == 0:
            return signal
        modules.append(f"wire [127:0] {name};")
        modules.append(f"ot_dp_dly #(.W(128), .D({depth})) "
                       f"u_{name} (.clk(clk), .d({signal}), .q({name}));")
        return name

    groups = collections.defaultdict(list)
    for r in records:
        # Crossing paths retain distinct landing sites, even if their source
        # payloads match. Local paths share exactly the same producer bit vector.
        k = (r["part"], r["source"], r["source_lo"])
        if not r["intra"]:
            k += (r["sink"], r["port"], r["lo"])
        groups[k].append(r)

    max_target = max(r["target"] for r in records)
    for g, rows in enumerate(groups.values()):
        taps = {}
        if rows[0]["intra"]:
            depths = {r["target"] - r["pipe_v"] for r in rows}
            depths.update(r["land_v"] - r["pipe_v"] for r in rows)
            current = f"tag(tick,{g})"
            previous = 0
            for depth in sorted(depths):
                current = delay(f"shared_{g}_{depth}", current, depth - previous)
                taps[depth] = current
                previous = depth
        for i, r in enumerate(rows):
            stem = f"pin_{g}_{i}"
            if r["intra"]:
                pad = r["pipe_v"]
                fixed = delay(stem, taps[r["target"] - pad], pad)
                raw = delay(stem + "_old", taps[r["land_v"] - pad], pad)
                mutant = "mut_early" if r["delta"] > 0 else "mut_late"
                misses = "early_bad" if r["delta"] > 0 else "late_bad"
            else:
                # Existing crossed transport, including any declared input
                # pipe, is represented by the independently read landing age.
                raw = f"tag(tick-{r['land_v']},{g})"
                fixed = delay(stem, raw, r["delta"])
                mutant, misses = "mut_crossing", "crossing_bad"
            observed = f"({mutant} ? {raw} : {fixed})" if r["delta"] else fixed
            where = f'{r["sink"]}.{r["port"]}[{r["lo"]}]'
            modules.append(f"""always @(posedge clk) if (tick >= {max_target + 4}) begin
    checks = checks + 1;
    if ({observed} !== tag(tick-{r["target"]},{g})) begin
        if (!{mutant}) $fatal(1, "incorrect {where} at %0d", tick);
        {misses} = {misses} + 1;
    end
end""")

    samples = 32
    faults = {
        "early": sum(r["intra"] and r["delta"] > 0 for r in records),
        "late": sum(r["intra"] and r["delta"] < 0 for r in records),
        "crossing": sum(not r["intra"] and r["delta"] != 0 for r in records),
    }
    modules.append(f"""initial begin
    repeat ({max_target + 4 + samples}) begin @(negedge clk); tick = tick + 1; end
    $display("KV_SHARED_V checked=%0d early_errors=%0d late_errors=%0d strip_errors=%0d",
             checks, early_bad, late_bad, crossing_bad);
    if (checks != {samples * len(records)}
        || early_bad != (mut_early ? {samples * faults["early"]} : 0)
        || late_bad != (mut_late ? {samples * faults["late"]} : 0)
        || crossing_bad != (mut_crossing ? {samples * faults["crossing"]} : 0))
        $fatal(1, "unexpected coverage or negative-control count");
    $finish;
end
endmodule""")
    sv = out / "shared_v_tb.sv"
    sv.write_text("\n".join(modules) + "\n")
    sim = out / "shared_v.vvp"
    subprocess.run(["iverilog", "-g2012", "-s", "tb", "-o", sim, sv, bind / "rtl/bind_cells.sv"], check=True)
    for case in ("repaired", "+early", "+late", "+crossing"):
        print(case, flush=True)
        subprocess.run(["vvp", sim, *([case] if case.startswith("+") else [])], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("bind", "manifest", "strip_map", "out"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--replay", action="store_true")
    parser.add_argument("--verify", type=Path, help="fresh candidate bind directory")
    args = parser.parse_args()
    table, records = derive(args.bind, args.manifest, args.strip_map)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "v-r8-extra.json").write_text(json.dumps(table, indent=2) + "\n")
    (args.out / "v-paths.json").write_text(json.dumps(records, indent=2) + "\n")
    print(json.dumps(table["summary"], sort_keys=True), flush=True)
    if args.replay:
        replay(args.bind, records, args.out)
    if args.verify:
        if digest(args.verify / AS_BUILT_NETLIST) != table["inputs"][AS_BUILT_NETLIST]:
            raise ValueError("As-built netlist changed; retrace the command-strip map")
        result = verify(args.verify, records)
        (args.out / "v-verify.json").write_text(json.dumps(result, indent=2) + "\n")
        print(f'V verification failed halfwords={result["failed_halfwords"]}/{len(records)}')
        if result["failed_halfwords"]:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
