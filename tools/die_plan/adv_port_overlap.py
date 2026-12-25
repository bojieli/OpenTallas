"""ADV-PORT-OVERLAP (TOOLFIX for HEAD-START-SOLVE, port_overlap_check_v2.py; an estimator, never a gate).

Two DIFFERENT die-level ports must not hold the same (layer, coordinate) on one partition face: that is two nets on one
pin site (the RS-ATT clash; t6_rs kit io.tcl doubled 568 place_pin positions).  For every port that declares face and
window_um, schema.Plan.port_pins(id) -> (bit, layer, coord) is the very call gen_phys.type_pins uses for BOTH ends of a
port, so this sees what the generator emits.  The src end sits on the port face, the dst end on the opposite face (when the
src is a partition; with a @die src both ends use the port face).  A (partition, face, layer, coord) claimed by 2+ ports is a
collision.

Severity: WARN only (plan_advisory exits 0 always).  A block already BUILT keeps its real pins, so a collision between two
built types in the plan is an artefact: every line names the type and the counts, never an error, and it can not make a
valid plan invalid.  One line per (type, face) group plus one summary line.

    findings(raw, plan_path, tree=None, **kw) -> ["WARN ADV-PORT-OVERLAP ..."]
"""
import collections
import sys
from pathlib import Path

CHECK = "PORT-OVERLAP"
DIE_PART = "@die"
OPP = dict(N="S", S="N", E="W", W="E")
MAX_LINES = 20


def _ports(raw):
    ports = raw.get("ports") or []
    return ports if isinstance(ports, list) else [dict(v, id=k) for k, v in ports.items()]


def collisions(raw, plan_path):
    """-> (n_ports, [errors (port id, msg)], {(part, face, portA, portB): n_shared positions})"""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import schema as S
    P = S.Plan(raw, Path(plan_path))
    ports = _ports(raw)
    occ, err = collections.defaultdict(set), []
    # a partition without a type (a scoped PRE keeps every port, so an out-of-scope partition has no type) is not checked:
    # a port whose both ends are such partitions / @die never reaches the expensive port_pins call
    typed = {q["name"] for q in raw.get("partitions") or [] if q.get("type")}
    for x in ports:
        if "face" not in x or "window_um" not in x:
            continue
        s, d = x["src"]["part"], x["dst"]["part"]
        if s not in typed and d not in typed:
            continue
        try:
            v = P.port_pins(x["id"])
        except Exception as e:  # noqa: BLE001 a port whose pins cannot be computed is named, never clean
            err.append((x["id"], f"{type(e).__name__}: {str(e)[:100]}"))
            continue
        for _b, ln, c in v:
            if s != DIE_PART and s in typed:
                occ[(s, x["face"], ln, round(c, 4))].add(x["id"])
            if d != DIE_PART and d in typed:
                occ[(d, OPP[x["face"]] if s != DIE_PART else x["face"], ln, round(c, 4))].add(x["id"])
    pair = collections.Counter()
    for (part, face, _ln, _c), ids in occ.items():
        if len(ids) > 1:
            ids = sorted(ids)
            for i in range(len(ids)):
                for j in range(i + 1, len(ids)):
                    pair[(part, face, ids[i], ids[j])] += 1
    return len(ports), err, pair


def findings(raw, plan_path, tree=None, **kw):
    n_ports, err, pair = collisions(raw, plan_path)
    ptype = {q["name"]: q.get("type") for q in raw.get("partitions") or []}
    grp = collections.OrderedDict()
    for (part, face, a, b), n in sorted(pair.items()):
        g = grp.setdefault((ptype.get(part), face), [0, 0, set(), (part, a, b)])
        g[0] += 1
        g[1] += n
        g[2].add(part)
    out = []
    for (t, face), (npair, npos, parts, (ex_p, ex_a, ex_b)) in grp.items():
        out.append(f"WARN ADV-{CHECK} type {t} face {face}: {npair} colliding port pair(s), {npos} shared (layer, coord) position(s) "
                   f"on {len(parts)} partition(s), e.g. {ex_p}: {ex_a} x {ex_b}; two nets on one pin site "
                   f"(an already BUILT type keeps its real pins: then an artefact of the plan, not of the block)")
    for pid, msg in err[:5]:
        out.append(f"WARN ADV-{CHECK} port {pid}: pin positions not computed ({msg})")
    if pair or err:
        out.append(f"WARN ADV-{CHECK} summary: {n_ports} ports, {len(pair)} colliding port pair(s), {sum(pair.values())} colliding "
                   f"position(s), {len(err)} port(s) not computed")
    else:
        out.append(f"# ADV-{CHECK}: {n_ports} ports, no two ports share a pin site")
    return out if len(out) <= MAX_LINES + 1 else out[:MAX_LINES] + out[-1:]
