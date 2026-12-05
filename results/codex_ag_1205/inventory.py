"""Inventory empty block masters in historical merged-DRC PASS rows.

Run from a fleet job. Input manifests bind signed-export files by the ledger ODB
digest. Preserve append-only row identity, including repeated ODBs. An archived
allow-list alone is never evidence of an instance.
"""
import argparse
from collections import Counter
import csv
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess


def read_json(path):
    return json.loads(path.read_bytes())


def routed_def(path):
    """Return the full DEF digest and component counts, in one streaming pass."""
    proc = None
    if path.suffix == ".zst":
        proc = subprocess.Popen(["zstd", "-qd", "-c", path], stdout=subprocess.PIPE)
        stream = proc.stdout
    else:
        stream = path.open("rb")
    digest = hashlib.sha256()
    counts = Counter()
    with stream:
        inside = False
        for line in stream:
            digest.update(line)
            stripped = line.lstrip()
            if stripped.startswith(b"COMPONENTS "):
                expected = int(stripped.split()[1])
                inside = True
            elif inside and stripped.startswith(b"END COMPONENTS"):
                break
            elif inside and stripped.startswith(b"- "):
                counts[line.split(None, 3)[2].decode()] += 1
        else:
            raise ValueError(f"{path} lacks a complete COMPONENTS section")
        if sum(counts.values()) != expected:
            raise ValueError(f"{path}: parsed {sum(counts.values())} of {expected} instances")
        for chunk in iter(lambda: stream.read(4 << 20), b""):
            digest.update(chunk)
    if proc and proc.wait():
        raise ValueError(f"{path} decompression failed")
    return digest.hexdigest(), counts


def core_views(root):
    """mdrc_extract emits one LEF per instantiated block master."""
    result = {}
    for directory in sorted(root.iterdir()):
        if (directory / "views.json").is_file():
            views = read_json(directory / "views.json")["views"]
            result[directory.name] = {k: v["insts"] for k, v in views.items()}
    return result


def inventory(parts, by_core, record, cells, sidecars):
    paths = {}
    sources = {}
    gaps = []
    flags = set()
    for master, count in sorted(parts.items()):
        if record:
            chosen = record.get("static", {}).get(master, {}).get("core")
            candidates = [chosen] if chosen else []
        else:
            candidates = [k for k in by_core if k.rsplit("__", 1)[0] == master]
        if cells is not None and master not in cells["filled"]:
            actual = sum(item["master"] == master for item in cells["empty_allowed"])
            if actual != count:
                gaps.append(master + " top-level stream count mismatch")
            if actual:
                paths[master] = actual
            continue
        if master in sidecars:
            for child in sidecars[master]:
                n = by_core.get(candidates[0], {}).get(child) if len(candidates) == 1 else None
                paths[master + ">" + child] = count * n if n is not None else None
            flags.add("core stream sidecar")
        elif candidates and all(c in by_core for c in candidates):
            options = [by_core[c] for c in candidates]
            if any(set(o) != set(options[0]) for o in options):
                gaps.append(master + " ambiguous child inventories")
            else:
                for child, number in options[0].items():
                    values = {o[child] for o in options}
                    paths[master + ">" + child] = count * number if len(values) == 1 else None
            flags.add("selected core ODB" if record else "candidate core ODB")
        elif re.fullmatch(r"ot_(?:sram|rom)_.*", master):
            paths[master] = count
        else:
            gaps.append(master + " lacks core inventory")
        if candidates:
            sources[master] = candidates
    return paths, sources, gaps, sorted(flags)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("lane", "archive", "out"):
        parser.add_argument("--" + key, required=True, type=Path)
    parser.add_argument("--prepare", action="store_true", help="cache available routed DEF inventories")
    a = parser.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    meta = read_json(a.lane / "export.json") | read_json(a.lane / "odb-extra.json")
    intermediate = a.lane / "component-inventories"
    intermediate.mkdir(exist_ok=True)
    by_core = {} if a.prepare else core_views(a.archive / "out/cores")
    if not a.prepare:
        for directory in sorted((a.lane / "extra-core").glob("*")):
            _, counts = routed_def(directory / "6_final.def.zst")
            by_core[directory.name] = {k: n for k, n in counts.items() if "ASAP7" not in k.upper()}
    cache = {}
    records = []
    for i, r in enumerate(csv.reader((a.lane / "ledger.tsv").open(), delimiter="\t"), 1):
        if len(r) < 6 or r[5] != "PASS":
            continue
        odb, signoff, where, die, element = r[:5]
        key = "__".join((die, element, odb[:8]))
        run = a.archive / "out/drc" / key
        unit = meta[odb]
        recfile = run / "record.json"
        rec = read_json(recfile) if recfile.exists() else {}
        mgd = rec.get("mgd") or {}
        timely = recfile.is_file() and datetime.fromtimestamp(recfile.stat().st_mtime, timezone.utc).date() <= (
            datetime.fromisoformat(r[7]).date() + timedelta(days=1))
        tool_matches = len(r) < 9 or not r[8] or (mgd.get("tool_sha256") or "").startswith(r[8])
        same_odb = rec.get("odb_sha256") == odb
        archive_pass = timely and tool_matches and rec.get("verdict") == "PASS"
        # Older records bind only the DEF. A digest of that full exported DEF can
        # also identify the archived ODB instance dump even when no stream survives.
        digest_file = a.lane / "def-inventories" / (odb + ".json")
        digest_match = (not a.prepare and archive_pass and digest_file.is_file() and
                        read_json(digest_file)["sha256"] == mgd.get("parent_def_sha256"))
        if not a.prepare and archive_pass and (same_odb or digest_match):
            cache[odb] = mgd.get("parent_def_sha256"), rec["macros"]
        if odb not in cache:
            choices = list((a.archive / "rec" / key).glob("6_final.def*"))
            f = choices[0] if choices else a.lane / "export" / unit["export"]
            saved = intermediate / (odb + ".json")
            if a.prepare and (f.suffix == ".odb" or not f.exists()):
                continue
            if saved.is_file():
                result = read_json(saved)
                cache[odb] = result["sha256"], result["counts"]
            elif f.suffix == ".odb":
                ext = read_json(a.lane / "instances" / (odb + ".json"))
                if ext["odb"] != odb:
                    raise ValueError(f"ODB digest mismatch in {key}")
                cache[odb] = None, ext["instances"]
            else:
                cache[odb] = routed_def(f)
                if a.prepare:
                    saved.write_text(json.dumps(dict(sha256=cache[odb][0], counts=cache[odb][1])))
        if a.prepare:
            continue
        defsha, all_parts = cache[odb]
        parts = {k: n for k, n in all_parts.items() if k in unit["libs"] or "ASAP7" not in k.upper()}
        bound = archive_pass and (same_odb or defsha and defsha == mgd.get("parent_def_sha256"))
        cells = None
        sidecars = {}
        if bound:
            if parts != rec["macros"]:
                raise ValueError(f"DEF/ODB master counts disagree for {key}: {parts} vs {rec['macros']}")
            p = run / "mgd/parent_cells.json"
            meta_file = p.parent / "run_meta.json"
            stream = read_json(meta_file) if meta_file.is_file() else {}
            same_run = all(mgd.get(k) and mgd.get(k) == stream.get(k)
                           for k in ("parent_def_sha256", "core_sha256", "tool_sha256"))
            if p.is_file() and same_run:
                cells = read_json(p)
                for master in cells["filled"]:
                    side = p.parent / ("core_" + master + ".gds.json")
                    if side.is_file():
                        sidecars[master] = [c for c in read_json(side)["empty_cells"]
                                            if not c.startswith("VIA_") and not c.endswith("_DEF_FILL")]
        paths, sources, gaps, flags = inventory(parts, by_core, rec if bound else None, cells, sidecars)
        regexp = None
        if bound:
            command = read_json(run / "mgd_cmd.json")
            regexp = command[command.index("--allow-empty")+1] if "--allow-empty" in command else None
            for path in paths:
                if not regexp or not re.match(regexp, path.split(">")[-1]):
                    gaps.append(path + " disagrees with archived stream allowance")
        names = sorted({p.split(">")[-1] for p in paths})
        rom = [n for n in names if re.fullmatch(r"ot_rom_\d+x\d+_m\d+", n)]
        nonrom = sorted(set(names) - set(rom))
        status = "UNKNOWN" if gaps else "NON_ROM_EMPTY" if nonrom else "ROM_ONLY_EMPTY" if rom else "NO_EMPTY"
        basis = "static reconstruction"
        if bound:
            basis = "matched run and placed masters"
            if cells is not None and set(sidecars) == set(cells["filled"]):
                basis = "matched stream metadata"
        records.append(dict(row=i, odb=odb, record=signoff, die=die, element=element, coverage=status, basis=basis,
                            empty_non_rom=nonrom, empty_rom=rom, hierarchy=paths, parent_instances=parts,
                            parent_def_sha256=defsha, core_sources=sources, gaps=gaps, evidence=flags,
                            archive_record_sha256=hashlib.sha256(recfile.read_bytes()).hexdigest() if bound else None,
                            archive_allow_empty=regexp, archive_tool_sha256=mgd.get("tool_sha256") if bound else None,
                            judged_inputs=mgd.get("core_sha256") if bound else None,
                            ledger_tool=r[8] if len(r)>8 else "", export=unit["export"], ledger_date=r[7]))
    if a.prepare:
        print("cached DEFs", len(list(intermediate.glob("*.json"))))
        return
    (a.out / "hierarchy.json").write_text(json.dumps(records, indent=1) + "\n")
    keys = ["row","odb","record","die","element","coverage","basis","empty_non_rom","empty_rom","gaps"]
    with (a.out / "pass-coverage.tsv").open("w") as out:
        writer = csv.writer(out, delimiter="\t", lineterminator="\n")
        writer.writerow(keys)
        for row in records:
            writer.writerow([",".join(row[k]) if isinstance(row[k], list) else row[k] for k in keys])
    print(len(records), Counter((r["coverage"],r["basis"]) for r in records))


if __name__ == "__main__":
    main()
