"""Opt-in ECO2 preparation for paired ASAP7 M4/M5 projection markers on 24 nm tracks.

Run openroad -python merged_seam_pairs.py with ODB, RECORD (merged_drc_record),
MARKERS (new_markers.jsonl), WITNESS (net_witness.json), CLOCK_NETS (one frozen
net name per line) and OUT (a new directory). Pass OUT/obs.tcl to OT_ECO2_SEAM_TCL.
Every spacing edge must have a mate and the pair must have a parent owner.
Only a one-nm patch tip on a signal net may be trimmed. All other pairs and
cuts go to the ECO2 obstruction and rip list. The clock reroute opt-in is
separate. This prepares a private candidate only. Recheck actual core identities,
landing, full merged DRC, routing, power, clock geometry and timing after routing.
"""
from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(globals().get("__file__", "/tool/merged_seam_pairs.py"))))
import merged_seam_obs as seam


def digest(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def checked(markers, witness, record, odb_hash):
    if record['schema'] != 'opentallas.merged_drc_record.v1' or witness['schema'] != 'opentallas.merged_net_witness.v1':
        raise ValueError('unknown evidence schema')
    v = record["mgd"]
    for value in (record['odb_sha256'], v['parent_def_sha256']):
        if not isinstance(value, str) or not re.fullmatch('[0-9a-f]{64}', value):
            raise ValueError("malformed parent identity")
    if record['odb_sha256'] != odb_hash or v['parent_def_sha256'] != witness["parent_def_sha256"]:
        raise ValueError("parent mismatch")
    if hashlib.sha256(markers).hexdigest() != witness['markers_sha256']:
        raise ValueError("markers mismatch")
    for master in v["hard_cores"]:
        h = witness['core_odb_sha256'].get(master)
        measured = v['core_db_sha256'].get(master)
        static = record.get('static', {}).get(master, {}).get('core_odb_sha256')
        if (not isinstance(h, str) or not re.fullmatch('[0-9a-f]{64}', h)
                or {d for d in (measured, static) if d is not None} != {h}):
            raise ValueError(f"core mismatch for {master}")

    def key(r):
        return r["window"], r["category"], tuple(r["bbox_dbu"]), r["master"]

    accepted = Counter(key(r) for r in witness['witnessed'])
    rows = []
    for line in markers.splitlines():
        r = json.loads(line)
        if r['master'] not in v['hard_cores']:
            raise ValueError("unknown hard core")
        if r['zone'] != 'HARDCORE' or r['count'] != 1:
            raise ValueError("expected individual hard-core markers")
        if r['category'].startswith("SHORT.") and accepted[key(r)]:
            accepted[key(r)] -= 1
        else:
            rows.append(r)
    if any(accepted.values()) or Counter(r['category'] for r in rows) != v['gating_categories']:
        raise ValueError("same-pin witness or category mismatch")
    if not rows or len(rows) != v['new_hardcore'] or v['new_parent'] or v['new_unchecked']:
        raise ValueError("expected a nonempty hard-core-only failure")
    return rows


def groups(rows):
    """Return projection pairs or singleton cut groups. The deck uses 4 DBU/nm."""
    edges = {}
    for i, r in enumerate(rows):
        cat = r["category"]
        if cat in ('V4.S.1-2-3', 'SHORT.V4'):
            yield (i,)
            continue
        if cat not in ('M4.S.5', 'M5.S.5'):
            raise ValueError(f"unsupported {cat}")
        x, y, u, v = r['bbox_dbu']
        if cat == "M5.S.5":
            x, y, u, v = y, x, v, u
        key = (r['window'], r['master'], cat, x, u, y)
        if any(q % 4 for q in (x, y, u, v)) or y != v or x >= u or key in edges:
            raise ValueError(f"bad edge {key}")
        edges[key] = i
    for k in sorted(edges):
        if k in edges:
            mate = (*k[:-1], k[-1] + 96)
            if mate not in edges:
                raise ValueError(f"missing mate for {k}")
            yield edges.pop(k), edges.pop(mate)


class Plan:
    def __init__(self, rows, clocks):
        self.groups = list(groups(rows))
        self.idx = seam.Index(seam.select(rows))
        self.clocks = set(clocks)
        self.tips = defaultdict(list)

    def patch(self, net, slot, layer, pt, data, sig_type, matched):
        if sig_type == 'CLOCK':
            self.clocks.add(net)
        if sig_type != 'SIGNAL' or net in self.clocks:
            return
        for i in matched:
            m = self.idx.m[i]
            x0, y0, x1, y1 = map(int, m["nm"])
            if max(x1 - x0, y1 - y0) != 1:
                continue
            new = seam.trim_edit(layer, pt, data, [(layer, x0, y0, x1, y1, m['master'])])
            if new:
                self.tips[i].append((net, slot, data, tuple(new)))

    def emit(self):
        edits = {}
        rip = []
        for group in self.groups:
            hits = [(i, h) for i in group for h in self.idx.hits[i]]
            if not hits:
                raise ValueError(f"no parent for {self.idx.m[group[0]]}")
            wanted = Counter((i, h[0]) for i, h in hits)
            tips = [(i, t) for i in group for t in self.tips[i]]
            if (len(group) != 2 or len({h[0] for i, h in hits}) != 1
                    or any(h[2] != 'rect_patch' for i, h in hits)
                    or Counter((i, t[0]) for i, t in tips) != wanted):
                rip.extend(group)
                continue
            for i, t in tips:
                if edits.setdefault(t[:2], t) != t:
                    raise ValueError(f"conflicting edits for {t[:2]}")
        sub = seam.Index([self.idx.m[i] for i in rip])
        sub.hits = [self.idx.hits[i] for i in rip]
        tcl, report = seam.emit(sub, list(edits.values()))
        report['trim_edges'] = len(self.idx.m) - len(rip)
        report['protected_rips'] = sorted({n for hits in sub.hits for n, _, _ in hits} & self.clocks)
        # Check the live ECO2 inventory before creating obstructions. Its
        # clock opt-in only governs nets already present in ::clk_names.
        checks = []
        for name in report['protected_rips']:
            checks.append('if {![dict exists $::clk_names {%s}]} {error "missing protected clock in ECO2"}' % name)
        for name in sorted({e[0] for e in edits.values()}):
            checks.append('if {[dict exists $::clk_names {%s}]} {error "unexpected frozen clock in seam trim"}'
                          % name)
        tcl = '\n'.join(checks + [tcl])
        return tcl, report


def main():
    e = os.environ
    record = json.loads(Path(e['RECORD']).read_bytes())
    witness = json.loads(Path(e['WITNESS']).read_bytes())
    rows = checked(Path(e['MARKERS']).read_bytes(), witness, record, digest(e['ODB']))
    clocks = set(Path(e['CLOCK_NETS']).read_text().splitlines())
    if not clocks or '' in clocks:
        raise ValueError("provide a frozen clock inventory")
    plan = Plan(rows, clocks)
    seam.walk(e['ODB'], plan.idx, on_patch=plan.patch, clock_nets=plan.clocks)
    tcl, report = plan.emit()
    report.update(odb_sha256=record['odb_sha256'], markers_sha256=witness['markers_sha256'],
                  exact=record['exact'], core_odb_sha256=witness['core_odb_sha256'])
    out = Path(e['OUT'])
    out.mkdir()
    (out / 'obs.json').write_text(json.dumps(report, indent=1))
    (out / 'obs.tcl').write_text(tcl)


if __name__ in ('__main__', 'builtins'):
    main()
