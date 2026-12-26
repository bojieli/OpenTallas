"""OT_TAP_OFFSET_FILE = "/PATH:SHA256" (opt-in, KV-PV / DIE-KV 12-26): the kit takes the clock tap offsets of its ONE type from a released table.

A kit reads its tap arrival offsets from the plan row clock.tap_offset.per_port_ps[TYPE] (gen_phys.tap_offset_table).  A table measured after
the bind can't go into the plan: its sha would no longer fit the bind record.  With this setting gen phys replaces that row in memory, before
anything is computed from it, so every reader sees the new values.  The plan file is not touched.  Unset or empty = unchanged kits.

Stops: more than one type, no plan row for the type, a trunk type, other tap names than the row's, a missing / extra / empty value, another
sha of the table, a refusal of clock_table_release.check(..., "kit"), and after generation any kit file that still carries an old offset."""
import copy
import hashlib
import json
import math
import os
import re
from pathlib import Path

KEYS = ("TT", "FF", "tol")
RECORD = "tap_offset_file.json"
LAT = re.compile(r"^\s*set_clock_latency\s+-source\s+-(early|late)\s+-clock\s+\S+\s+(-?[\d.]+)\s+\[get_ports\s+\{?([^}\]]*)\}?\]", re.M)


class TapOffsetError(ValueError):
    pass


def spec(env=None):
    """(path, sha256) or None when unset"""
    raw = ((os.environ if env is None else env).get("OT_TAP_OFFSET_FILE") or "").strip()
    if not raw:
        return None
    m = re.fullmatch(r"(/[^:,\s]+):([0-9a-f]{64})", raw)
    if not m:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE={raw!r} is not /absolute/path:<64-digit sha256>")
    return m.groups()


def apply(raw, types, plan_path, env=None):
    """-> (raw, None) when unset, else (a copy of raw with the type's row replaced, record)"""
    sp = spec(env)
    if sp is None:
        return raw, None
    path, sha = sp
    if not types or len(list(types)) != 1:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE needs exactly one type, got {sorted(types or ())}")
    tn = list(types)[0]
    try:
        data = Path(path).read_bytes()
    except OSError as e:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {path}: {e}")
    if hashlib.sha256(data).hexdigest() != sha:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {path}: sha256 differs from the named {sha[:12]}")
    if plan_path is None:
        raise TapOffsetError("OT_TAP_OFFSET_FILE: the plan file is not known")
    import clock_table_release as CR
    bad, notes = CR.check(path, plan_path, "kit")
    if bad:
        raise TapOffsetError("OT_TAP_OFFSET_FILE refused by clock_table_release: " + "; ".join(bad))
    old = ((((raw.get("clock") or {}).get("tap_offset") or {}).get("per_port_ps")) or {}).get(tn)
    import clock_htree as CH
    if not old or CH.cfg(raw.get("clock"), tn):
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE: {tn} has no per-tap offset row in the plan")
    new = (json.loads(data).get("per_port_ps") or {}).get(tn)
    if not isinstance(new, dict) or not new:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {path}: no row for {tn}")
    miss, extra = sorted(set(old) - set(new)), sorted(set(new) - set(old))
    if miss or extra:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {tn}: tap names differ from the plan row: {len(miss)} missing {miss[:4]}, {len(extra)} extra {extra[:4]}")
    for n, v in new.items():
        if not isinstance(v, dict) or set(v) != set(KEYS) or any(isinstance(v[k], bool) or not isinstance(v[k], (int, float)) or not math.isfinite(v[k]) for k in KEYS) \
                or v["tol"] < 0:
            raise TapOffsetError(f"OT_TAP_OFFSET_FILE {tn} {n}: {v!r} is not {{TT, FF, tol >= 0}}")
    out = copy.deepcopy(raw)
    out["clock"]["tap_offset"]["per_port_ps"][tn] = {n: {k: float(new[n][k]) for k in KEYS} for n in old}
    big = {c: max((abs(new[n][c] - old[n][c]), n) for n in old) for c in ("TT", "FF")}
    rec = dict(type=tn, table=path, table_sha256=sha, release_sha256=hashlib.sha256(Path(path).with_suffix(".release.json").read_bytes()).hexdigest(),
               plan_sha256=hashlib.sha256(Path(plan_path).read_bytes()).hexdigest(), taps=len(old),
               taps_changed=sum(any(float(new[n][k]) != float(old[n][k]) for k in KEYS) for n in old),
               largest_change_ps={c: dict(ps=round(big[c][0], 4), tap=big[c][1]) for c in big}, release_notes=notes,
               old={n: {k: float(old[n][k]) for k in KEYS} for n in old}, new={n: {k: float(new[n][k]) for k in KEYS} for n in old})
    print(f"TAP-OFFSET-FILE {sha[:12]} {tn}: {rec['taps_changed']} of {rec['taps']} taps changed, largest TT {rec['largest_change_ps']['TT']['ps']:g} ps, "
          f"FF {rec['largest_change_ps']['FF']['ps']:g} ps {path}", flush=True)
    return out, rec


def _bounds(row, corner, fmt):
    return {"early": fmt(row[corner] - row["tol"]), "late": fmt(row[corner] + row["tol"])}


def _latest(text):
    """{(port, early|late): [values in file order]} of the literal per-port source latency lines"""
    out = {}
    for side, v, ports in LAT.findall(text):
        for p in ports.split():
            out.setdefault((p, side), []).append(v)
    return out


def verify_kit(kd, table, rec, fmt):
    """After generation.  `table` is what the generator used (gen_phys.tap_offset_table of its plan object); it must be the file's row, kept in rec at
    apply: a generator that still held the plan's row would otherwise be compared with itself.  Then constraint.sdc carries the TT and core_taps_ff.sdc the FF bounds of every tap, sdc_lint.json the TT bounds, and no
    file of the kit an old bound that is not also a new one.  Writes the kit record; -> list of files with offset lines."""
    kd, bad, seen = Path(kd), [], []
    old, new = rec["old"], rec["new"]
    w = sorted(n for n in set(new) | set(table) if table.get(n) != new.get(n))
    if w:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {rec['type']}: the generator did not use the file's row: {len(w)} of {len(new)} taps differ, first {w[0]} {table.get(w[0])} instead of {new.get(w[0])}")
    want = {c: {(n, s): v for n, r in new.items() for s, v in _bounds(r, c, fmt).items()} for c in ("TT", "FF")}
    was = {c: {(n, s): v for n, r in old.items() for s, v in _bounds(r, c, fmt).items()} for c in ("TT", "FF")}
    for name, c in (("constraint.sdc", "TT"), ("core_taps_ff.sdc", "FF")):
        got = _latest((kd / name).read_text()) if (kd / name).is_file() else {}
        w = [k for k, v in want[c].items() if (got.get(k) or [None])[-1] != v]
        if w:
            bad.append(f"{name}: {len(w)} of {len(want[c])} {c} offset bounds are not the table's, first {w[0][0]} {w[0][1]} {(got.get(w[0]) or [None])[-1]} instead of {want[c][w[0]]}")
    for f in sorted(p for p in kd.rglob("*") if p.suffix in (".sdc", ".tcl") and p.is_file() and "run" not in p.relative_to(kd).parts[:1]):
        got = _latest(f.read_text(errors="replace"))
        got = {k: v for k, v in got.items() if k in want["TT"]}
        if not got:
            continue
        seen.append(str(f.relative_to(kd)))
        o = [(k, x) for k, v in got.items() for x in v if x in (was["TT"][k], was["FF"][k]) and x not in (want["TT"][k], want["FF"][k]) and float(x) != 0]
        if o:
            bad.append(f"{seen[-1]}: {len(o)} old offset(s), first {o[0][0][0]} {o[0][0][1]} {o[0][1]}")
    lint = kd / "sdc_lint.json"
    if lint.is_file():
        t = json.loads(lint.read_text()).get("tap_offset_ps") or {}
        w = [n for n, r in new.items() if n not in t or any(abs(float(a) - b) > 1e-6 for a, b in zip(t[n], (r["TT"] - r["tol"], r["TT"] + r["tol"])))]
        if w:
            bad.append(f"sdc_lint.json: {len(w)} tap(s) without the table's offset, first {w[0]}")
    if bad:
        raise TapOffsetError(f"OT_TAP_OFFSET_FILE {rec['type']}: " + "; ".join(bad))
    (kd / RECORD).write_text(json.dumps(dict({k: v for k, v in rec.items() if k not in ("old", "new")}, files_with_offsets=seen), indent=1) + "\n")
    return seen
