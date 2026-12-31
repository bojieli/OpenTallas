#!/usr/bin/env python3
"""PC-GROUP-LD (KV-PC-LDPR 12-25): the group buses between the landing (slg) and the four cores of a KV pc partition, in the BOUND RTL.

One landing calendar serves the four cores of a kv3_pc type, so the landing works only when every core answers in the same cycle:
  go   = stages slg -> core, back = stages core -> slg: each equal over the four cores, and equal for the c and f part of one core;
  LD   = registers in the core + go + back <= range of the type's landing calendar (8, or 16 with LDX 1).
Reading is done by tools/qwen_kv_die/pc_group_depth.py; what it cannot follow is an error of the type, never a pass.

Checked types: every emitted type named kv3_pc* and every emitted type whose RTL holds a qkd_kvs_grp* module.  A bind without such a type
does nothing here.  OT_PC_GROUP_BIND_CHECK:
  unset   refuse (bind error of that type) when all emitted types of the bind are checked types, else report only: a bind error also makes a
          strict bind of other types return 1
  gate    always refuse        warn    report only        off    do not run (logged)
Receipt OUT/bind_pc_group.json."""
import json
import os
import re
import sys
from pathlib import Path

ENV = "OT_PC_GROUP_BIND_CHECK"
CODE = "PC_GROUP_LD"
_GROUP = re.compile(r"^\s*qkd_kvs_grp\w*\s", re.M)


def findings(r):
    """errors of one record of pc_group_depth.read()"""
    if r.get("errors"):
        return [f"not readable: {e}" for e in r["errors"]]
    bad = [f"{k} stages differ over the four cores: {r[k]}" for k in ("go", "back") if len(r[k]) != 4 or len(set(r[k])) != 1]
    lds = [r["core_edges"] + a + b for a, b in zip(r["go"], r["back"])]
    if max(lds) > r["ld_max"]:
        bad.append(f"LD {max(lds)} (core {r['core_edges']} + go + back) is above the range {r['ld_max']} of the landing calendar")
    return bad


def rebased_sources(out, base, extra=()):
    """asbuilt_sources.json with its paths on this tree (a bind may run on a copy of the tree that was elaborated)"""
    from bind import rebase_lib_paths
    j = json.loads((out / "asbuilt_sources.json").read_text())
    new = {k: rebase_lib_paths(j.get(k, []), base) for k in ("full", "lib")}
    sha = j.get("sha256") or {}
    rec = dict(new, sha256={n: sha[o] for k in new for o, n in zip(map(str, j.get(k, [])), new[k]) if o in sha})
    # the bind's own added files (substitute_inst variants): not in the elaboration's lists, but the bound RTL instantiates them
    seen = {str(Path(f).resolve()) for k in ("full", "lib") for f in rec[k]}
    for f in extra:
        if str(Path(f).resolve()) not in seen:
            seen.add(str(Path(f).resolve()))
            rec["lib"] = [*rec["lib"], str(f)]
    p = out / "bind_pc_group_sources.json"
    p.write_text(json.dumps(rec, indent=1) + "\n")
    return p


def check(out, files, emitted, base, modules=None, extra=()):
    """-> {type: record}; a record has `findings` (empty = pass).  modules: {type: module name}: bind writes a type as <module>.sv"""
    by_stem = {Path(f).stem: Path(f) for f in files}
    todo = {}
    for tn in sorted(emitted):
        mod = (modules or {}).get(tn) or tn
        f = by_stem.get(mod) or by_stem.get(re.sub(r"\W", "_", tn)) or by_stem.get(tn)
        if tn.startswith("kv3_pc") or mod.startswith("kv3_pc") or (f and _GROUP.search(f.read_text(errors="replace"))):
            todo[tn] = f
    if not todo:
        return {}
    recs, mods, why = {}, None, None
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "qwen_kv_die"))
        import pc_group_depth as D
        mods = D.bind_modules(rebased_sources(Path(out), base, extra))
    except Exception as exc:      # noqa: BLE001 - no reader or no sources: every checked type fails
        why = f"not readable: {type(exc).__name__}: {str(exc)[:300]}"
    for tn, f in todo.items():
        if why or f is None:
            recs[tn] = dict(findings=[why or "no bound RTL file of this type"])
            continue
        r = {}
        try:
            r = D.read(str(f), mods)
            bad = findings(r)
        except Exception as exc:  # noqa: BLE001
            bad = [f"not readable: {type(exc).__name__}: {str(exc)[:300]}"]
        recs[tn] = {k: r[k] for k in ("sha", "go", "back", "core_edges", "ld_max") if k in r} | dict(findings=bad)
    return recs


def bind_check(out, files, emitted, base, environ=None, modules=None, extra=()):
    """-> dict(mode, refuse, types, errors, lines), or None when the bind has no such type.  `errors` are bind errors naming their type."""
    given = (os.environ if environ is None else environ).get(ENV, "").strip().lower()
    emitted = set(emitted)
    if given == "off":
        hit = sorted(t for t in emitted if t.startswith("kv3_pc"))
        return dict(mode="off", refuse=False, types={}, errors=[], lines=[f"WARN {CODE} OFF ({ENV}=off): {len(hit)} kv3_pc types not checked"]) if hit else None
    recs = check(out, files, emitted, base, modules, extra)
    if not recs:
        return None
    lines = []
    if given not in ("", "gate", "warn"):
        lines.append(f"WARN {CODE} {ENV}={given!r} is not gate / warn / off: refusing")
        given = "gate"
    refuse = given == "gate" or (not given and set(recs) == emitted)
    msgs = [f"{CODE} {t}: {x}" for t, r in recs.items() for x in r["findings"]]
    failed = sum(bool(r["findings"]) for r in recs.values())
    lines.append(f"{CODE} {len(recs)} types checked, {failed} failed" + ("" if refuse or not failed else
                 f"; REPORT ONLY, these types are NOT refused ({ENV}=gate refuses them)"))
    if not refuse:
        lines += [f"WARN {m}" for m in msgs[:60]]
    res = dict(schema="opentallas.bind_pc_group.v1", mode=given or "default", refuse=refuse, checked=len(recs), failed=failed, types=recs)
    (Path(out) / "bind_pc_group.json").write_text(json.dumps(res, indent=1) + "\n")
    return dict(res, errors=msgs if refuse else [], lines=lines)
