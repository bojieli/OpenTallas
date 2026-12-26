"""Plan field ``whole_word_lanes``: put named as-built words whole onto one plan lane before the bind packs by order.

The packing pass of bind.py fills the lanes of a partition pair in the order of the source pins.  When an earlier, narrow
payload lands on the wide lane, the wide word behind it no longer fits and spills over lanes of other length: its bits then
arrive in different cycles (S81 svc_8 -> svc_10: tap, reset and ring words took 1058 of the 1077 bits of the attn lane, the
1077-bit exchange word was split 19 + 789 + 268 + 1 over lanes of 33, 18, 18 and 15 cycles).

    "whole_word_lanes": [{"lane": "attn__svc_8__svc_10", "pins": ["u_rsv_08\\..*"],
                          "rebuild": ["<type of the source partition>", "<type of the destination partition>"]}]

lane     id of one plan lane.  pins: full-match patterns on "<cell path>.<port>" of the source pins that cross between the
lane's two partitions; all their crossing bits go onto this lane, in path order.  rebuild: the types of both partitions, by
name.  The rule moves nets between pins, so a type that is already built must be rebuilt with its neighbour; naming both types
is the author's statement that they will be.  Absent field = nothing changes.  Every violation is an error, nothing is
packed partly.
"""
import re

FIELD = "whole_word_lanes"
KEYS = {"lane", "pins", "rebuild", "note"}


class WholeWordError(ValueError):
    pass


def _rules(rules):
    if not isinstance(rules, list) or not rules:
        raise WholeWordError(f"{FIELD} must be a non-empty list")
    seen = set()
    for r in rules:
        if not isinstance(r, dict) or set(r) - KEYS or not {"lane", "pins", "rebuild"} <= set(r):
            raise WholeWordError(f"{FIELD}: a row needs lane, pins, rebuild (and may have note): {r!r}")
        if not isinstance(r["lane"], str) or r["lane"] in seen:
            raise WholeWordError(f"{FIELD}: lane {r['lane']!r} is not a name or is listed twice")
        seen.add(r["lane"])
        for k in ("pins", "rebuild"):
            if not isinstance(r[k], list) or not r[k] or any(not isinstance(x, str) or not x for x in r[k]):
                raise WholeWordError(f"{FIELD} {r['lane']}: {k} must be a non-empty list of names")
    return rules


def prefill(b, rules, allL, put):
    """Reserve and fill the listed lanes.  All rules are checked before the first bit is placed.  Returns the receipt."""
    byid = {}
    for L in allL:
        byid.setdefault(L["id"], []).append(L)
    todo, taken = [], {}
    for r in _rules(rules):
        ls = byid.get(r["lane"], [])
        if len(ls) != 1:
            raise WholeWordError(f"{FIELD} {r['lane']}: {len(ls)} plan lanes with this id")
        L = ls[0]
        if L.get("plan") or L["items"]:
            raise WholeWordError(f"{FIELD} {r['lane']}: the lane already carries a planned or frozen payload")
        types = {b.parts[L["src"]]["type"], b.parts[L["dst"]]["type"]}
        if types != set(r["rebuild"]):
            raise WholeWordError(f"{FIELD} {r['lane']}: rebuild must name exactly the types of both ends {sorted(types)}, "
                                 f"it names {sorted(set(r['rebuild']))}")
        try:
            rx = [re.compile(x) for x in r["pins"]]
        except re.error as exc:
            raise WholeWordError(f"{FIELD} {r['lane']}: bad pattern: {exc}") from exc
        hit, keys = set(), []
        for (sci, spn), bits in sorted(b.cross.get((L["src"], L["dst"]), {}).items(),
                                       key=lambda kv: (b.F.cells[kv[0][0]].path, kv[0][1])):
            pin = f"{b.F.cells[sci].path}.{spn}"
            m = [i for i, x in enumerate(rx) if x.fullmatch(pin)]
            if not m:
                continue
            hit.update(m)
            for bit in sorted(bits):
                key = (sci, spn, bit)
                if (L["dst"], key) in taken:
                    raise WholeWordError(f"{FIELD} {r['lane']}: {pin}[{bit}] is already on lane {taken[(L['dst'], key)]}")
                taken[(L["dst"], key)] = r["lane"]
                keys.append(key)
        dead = [r["pins"][i] for i in range(len(rx)) if i not in hit]
        if dead:
            raise WholeWordError(f"{FIELD} {r['lane']}: no crossing source pin {L['src']} -> {L['dst']} matches {dead}")
        if len(keys) > L["left"]:
            raise WholeWordError(f"{FIELD} {r['lane']}: {len(keys)} bits do not fit the lane of {L['left']}")
        todo.append((L, keys))
    for L, keys in todo:
        for key in keys:
            put(L, key, None)
    return dict(lanes={L["id"]: dict(src=L["src"], dst=L["dst"], bits=len(keys), width=L["cap"]) for L, keys in todo},
                bits=sum(len(k) for _, k in todo))
