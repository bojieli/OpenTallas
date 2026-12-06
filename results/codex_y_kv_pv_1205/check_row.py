"""Check the type, geometry and receiver reset invariants of a generated row."""
import argparse
import json
from pathlib import Path

TYPE = "kv3_pv_v7e"
EAST = {f"pvg3_p{i}" for i in range(4)} | {"pv__u_g3_j"}
DX = -17.28


def check(baseline, candidate, report):
    old_types = baseline["partition_types"]
    new_types = candidate["partition_types"]
    assert old_types.keys() == new_types.keys()
    assert {t for t in old_types if old_types[t] != new_types[t]} == {TYPE}
    old, new = old_types[TYPE], new_types[TYPE]
    assert old["outline_um"] == new["outline_um"]
    assert old["hard_cores"] and len(old["hard_cores"]) == len(new["hard_cores"])
    moved = set()
    for before, after in zip(old["hard_cores"], new["hard_cores"]):
        name = before["inst"]
        if name not in EAST:
            assert before == after, name
            continue
        x, y = before["origin_um"]
        assert after == {**before, "origin_um": [round(x + DX, 4), y]}, name
        moved.add(name)
    assert moved == EAST

    rows = report["log"]
    reset = next(r for r in rows if r["rule"] == "FT0-ORIGIN")
    assert new["clock"]["landing_origin_raw"] == reset["new"]
    old_branches = old["clock"]["landing_raw_branches"]
    new_branches = new["clock"]["landing_raw_branches"]
    assert reset["chains"] == len(old_branches) == len(new_branches) == 38
    parents = {r["q"]: r["d"] for r in new["clock"]["landing_contract"]["collector_tree"]["relays"]}
    for before, after in zip(old_branches, new_branches):
        assert before["name"] == after["name"] and before["consumers"] == after["consumers"]
        assert [s["xy_um"] for s in before["stages"]] == [s["xy_um"] for s in after["stages"]]
        names = [after["base"], *(s["original"] for s in after["stages"])]
        assert all(parents[b] == a for a, b in zip(names, names[1:]))
        assert before["stages"][-1]["original"] == reset["old"]
        assert after["stages"][-1]["original"] == reset["new"]
    assert not next(r["receipt"] for r in rows if r["rule"] == "LANDING-REMAP")["rstnode_unresolved"]

    total = 0
    assert len(old["ft_slots"]) == len(new["ft_slots"])
    for before, after in zip(old["ft_slots"], new["ft_slots"]):
        assert before["name"] == after["name"] and before["stations"] == after["stations"]
        old_sites, new_sites = before.get("bit_sites_um", []), after.get("bit_sites_um", [])
        assert len(old_sites) == len(new_sites)
        for a, b in zip(old_sites, new_sites):
            if a != b:
                assert [[round(x + DX, 4), y] for x, y in a] == b
                total += 1
    assert total == sum(r["stations_moved"] for r in rows if r["rule"] == "RIDE-FT")
    print(f"PASS {TYPE}: {len(moved)} macros, {total} translated bit-site rows, {len(new_branches)} reset branches")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "candidate", "report"):
        parser.add_argument(name, type=Path)
    paths = vars(parser.parse_args()).values()
    check(*(json.loads(p.read_text()) for p in paths))
