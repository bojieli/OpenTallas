"""Regenerate PV V landing overrides from the current gate's crossing census."""
import hashlib
import json

import r8

KIND = "kv_pv_shared_v"


def bits(ranges):
    return {bit for lo, hi in ranges for bit in range(lo, hi + 1)}


def signature(sink, sink_part, src_part, port, source, asbuilt):
    return sink, sink_part, src_part, port, source, asbuilt


def regenerate(table, groups, census_sha256):
    """Rebind the requested ages to this census, including split R8 members."""
    if groups["die"] != table["die"]:
        raise ValueError("PV V recipe and crossing census describe different dies")
    requested = {}
    for row in table["receiver_targets"]:
        key = signature(row["sink"], row["sink_part"], row["src_part"],
                        row["sink_port"], row["source"], row["asbuilt"])
        ages = requested.setdefault(key, {})
        for bit in bits(row["sink_bits"]):
            if bit in ages:
                raise ValueError(f"Duplicate PV V target for {key}, bit {bit}")
            ages[bit] = row["landed"]

    members = table["inner_targets"].copy()
    for group in groups["landing"]:
        for member in group["members"]:
            key = signature(group["sink"], group["sink_part"], group["src_part"],
                            member["sink_port"], member["source"], member["asbuilt_stages"])
            if key not in requested:
                continue
            ages = requested[key]
            seen = bits(member["sink_bits"])
            overlap = seen & ages.keys()
            if not overlap:
                continue
            if overlap != seen or len({ages[bit] for bit in seen}) != 1:
                raise ValueError(f"New R8 member crosses PV V target boundaries: {r8.mkey(group, member)}")
            target = ages[next(iter(seen))]
            bound = member["bound_stages"]
            if target < bound:
                raise ValueError(f"PV V target {target} precedes bound depth {bound}: {r8.mkey(group, member)}")
            members.append(dict(
                id=r8.mkey(group, member), sink=group["sink"], sink_part=group["sink_part"],
                src_part=group["src_part"], sink_port=member["sink_port"],
                sink_bits=member["sink_bits"], source=member["source"],
                asbuilt=member["asbuilt_stages"], bound=bound, pad=target - bound,
                landed=target, lane=member["lane"],
            ))
            for bit in seen:
                del ages[bit]
    missing = [(key, len(ages)) for key, ages in requested.items() if ages]
    if missing:
        raise ValueError(f"PV V targets missing from fresh R8 census: {missing[:5]}")
    return dict(table, members=members, census_sha256=census_sha256)


def from_census(table, census):
    raw = census.read_bytes()
    return regenerate(table, json.loads(raw), hashlib.sha256(raw).hexdigest())
