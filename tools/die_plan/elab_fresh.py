"""ELAB-FRESH 12-25 (COORD, PVSO, SVC-HI): a bind may reuse an elaborated die netlist (OUT/asbuilt.json).  Two S81 binds took one of 12-03: errors 0, but the service slices had
none of the new stages; only the kits showed it, by an unconnected input l_th.  unbound / undriven do not prove anything here: another old netlist had 0 of both.

Before the netlist is read, the bind selects the sources again, from its own tree and manifest, and compares
    sources     by content: every file the elaboration would read now against the checksums in OUT/asbuilt_sources.json (paths do not matter, the record may name another tree)
    includes    every file those pull in with `include, transitively, against `includes` of the record
    settings    defines, top, dissolve ... : asbuilt_sources.json `settings`; an older record has them in OUT/asbuilt.ys
and, on the netlist itself, every port the modules of the tree declare against the elaborated modules.

    stop     a difference; a port of the tree the elaborated module lacks, or the other way round
    report   no record, or one without checksums, included files or settings: NOT CHECKED, never "clean"; the port check still runs
    trial    bind.py --trial: no stop, OUT/DO_NOT_COUNT_OLD_ELABORATION.json marks the bind and its kits"""
import hashlib
import json
import re
import tempfile
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bind_files as BF  # noqa: E402  (asbuilt.json / bind_sinks.json: plain, .zst or .gz)

import bind_elab as E

CLASS = "ELAB_OLD"
MARKER = "DO_NOT_COUNT_OLD_ELABORATION.json"
RECORD = "bind_elab_fresh.json"
REFRESH = "run bind.py elab with this plan (or `all`); --trial or OT_BIND_TRIAL=1 binds without counting"


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def current(ab, base):
    """-> {sha256: path} of the files an elaboration of this manifest reads in this tree now, and the same of the files they include"""
    with tempfile.TemporaryDirectory(prefix="elab_fresh_") as td:
        ab = dict(ab, netlist=E.stage_netlists(ab, base, Path(td)))
        tops, full, lib, _rec = E.plan_sources(ab, base, None, shim_dir=Path(td))
        text = lambda f: str(f) if not str(f).startswith(td) else "generated " + Path(f).name      # noqa: E731
        return {_sha(f): text(f) for f in tops + full + lib}, {h: text(f) for f, h in E.include_files(tops + full + lib)[0].items()}


def _short(paths):
    return Path(str(paths)).name


def sources(old, now, what="source"):
    """old: {path: sha256} of the record, now: {sha256: path} -> lines, one per file that differs.  A file is its content; names only pair old and new for the text"""
    old = {h: p for p, h in (old or {}).items() if Path(p).name != E.KEEP_TOP}
    gone, new = {h: old[h] for h in old if h not in now}, {h: now[h] for h in now if h not in old}
    by = {}
    for h, p in gone.items():
        by.setdefault(_short(p).removeprefix("aliased_"), [[], []])[0].append((h, p))
    for h, p in new.items():
        by.setdefault(_short(p).removeprefix("generated ").removeprefix("aliased_"), [[], []])[1].append((h, p))
    out = []
    for name, (a, b) in sorted(by.items()):
        o, n = ", ".join(sorted(h[:12] for h, _ in a)), ", ".join(sorted(h[:12] for h, _ in b))
        where = (b or a)[0][1]
        out.append(f"{what} {name}: elaborated {o or 'without it'}, the tree of this bind has {n or 'none / does not read it'} ({where})")
    return out


def from_script(text):
    """the settings a Yosys script of bind_elab.yosys_script shows (records before 12-25 have no `settings`)"""
    lines = text.splitlines()
    keep = next((x for x in lines if x.startswith("select -set keep ")), "")
    top = next((x for x in lines if x.startswith("hierarchy ")), "")
    return dict(defines=sorted(set(re.findall(r"(?:^|\s)-D(\S+)", text))), frontend="slang" if re.search(r"^read_slang\b", text, re.M) else "native",
                keep=sorted(set(re.findall(r"=A:hdlname=(\S+)", keep))), top=top.split(" -top ")[-1].strip(), collect_memories="memory_collect" in lines)


def settings(rec, out, ab, base):
    """-> (lines that differ, why nothing could be compared or None)"""
    want = E.elab_settings(ab, base)
    if rec.get("settings"):
        got = rec["settings"]
    else:
        ys = Path(out) / "asbuilt.ys"
        if not ys.is_file():
            return [], "no settings in asbuilt_sources.json and no asbuilt.ys"
        got = from_script(ys.read_text(errors="replace"))
        want = {k: want[k] for k in got}
        if (rec.get("hard_params") or {}).get("masters") is not None:
            got["hard_params"], want["hard_params"] = rec["hard_params"]["masters"], E.load_hard_params(ab.get("hard_params", []), base=base)
    # both through JSON: a tuple or an integer key is the same setting
    got, want = json.loads(json.dumps(got)), json.loads(json.dumps(want))
    res = []
    for k in sorted(set(got) | set(want)):
        a, b = got.get(k), want.get(k)
        if a == b:
            continue
        if isinstance(a, list) and isinstance(b, list) and all(isinstance(x, str) for x in a + b):
            res.append(f"{k}: the manifest adds {sorted(set(b) - set(a)) or 'nothing'}, the elaboration has besides {sorted(set(a) - set(b)) or 'nothing'}"
                       + (" (other order)" if set(a) == set(b) else ""))
        else:
            res.append(f"{k}: elaborated {str(a)[:160]}, the manifest says {str(b)[:160]}")
    return res, None


def check_record(out, ab, base):
    """before the netlist is read -> dict(stop=[], report=[], checked=[])"""
    p = Path(out) / "asbuilt_sources.json"
    res = dict(stop=[], report=[], checked=[], sources=0)
    if not p.is_file():
        res["report"].append(f"{CLASS} NOT CHECKED: {p} is missing, nobody can tell what this netlist was elaborated from")
        return res
    try:
        rec = json.loads(p.read_text())
    except ValueError as e:
        res["stop"].append(f"{CLASS} {p} cannot be read: {e}")
        return res
    if rec.get("sha256"):
        try:
            now, inc = current(ab, base)
        except (E.ElabError, OSError) as e:
            res["stop"].append(f"{CLASS} this tree and manifest cannot be elaborated: {e}")
            return res
        res["sources"] = len(now)
        res["stop"] += [f"{CLASS} {x}" for x in sources(rec["sha256"], now)]
        res["checked"].append("sources")
        if isinstance(rec.get("includes"), dict):
            res["stop"] += [f"{CLASS} {x}" for x in sources(rec["includes"], inc, "included file")]
            res["checked"].append("includes")
        elif inc:
            names = sorted({_short(p) for p in inc.values()})
            res["report"].append(f"{CLASS} included files NOT CHECKED: {p} is older than their checksums ({len(names)}: {', '.join(names[:8])})")
    else:
        res["report"].append(f"{CLASS} NOT CHECKED: {p} has no source checksums")
    try:
        diff, why = settings(rec, out, ab, base)
    except (E.ElabError, OSError, KeyError, ValueError) as e:
        res["stop"].append(f"{CLASS} the settings of this manifest cannot be read: {type(e).__name__} {e}")
        return res
    res["stop"] += [f"{CLASS} {x}" for x in diff]
    if why:
        res["report"].append(f"{CLASS} NOT CHECKED: {why}")
    else:
        res["checked"].append("settings")
    return res


def type_defines(out):
    """defines of the partition types the netlist in OUT was elaborated with besides the manifest's (OT_BIND_TYPE_DEFINES=on puts such a variant in place)"""
    import type_define_effect as TDE
    p, js = Path(out) / TDE.RECEIPT, Path(out) / "asbuilt.json"
    if not p.is_file():
        return []
    rec = json.loads(p.read_text())
    return sorted(rec.get("added") or []) if rec.get("asbuilt_sha256") and BF.exists(js) and rec["asbuilt_sha256"] == BF.sha256(js) else []


def ports(yjs, ab, base, extra=()):
    """-> (lines, modules compared).  Ports by name: every module of the netlist against its declaration in the tree of this bind.  extra: type_defines(OUT)"""
    import elab_port_width as W
    defs = [d.removeprefix("-D") for d in [*ab.get("defines", []), *extra]]
    with tempfile.TemporaryDirectory(prefix="elab_fresh_") as td:
        ab = dict(ab, netlist=E.stage_netlists(ab, base, Path(td)))
        tops, full, lib, _rec = E.plan_sources(ab, base, None, shim_dir=Path(td))
        decl = {}
        for f in dict.fromkeys(lib + full + tops):             # the order the front end reads them: the last definition counts
            for name, d in W.declarations(E._strip(Path(f).read_text(errors="replace")), defs).items():
                decl[name] = dict(d, file=str(f))
    bad, seen = {}, set()
    for ct, m in yjs["modules"].items():
        name = W.master_of(ct, yjs["modules"])
        d = decl.get(name)
        if d is None or d.get("error"):
            continue
        seen.add(name)
        have, want = set(m.get("ports", {})), set(d["ports"])
        if have != want:
            bad[name] = (sorted(want - have), sorted(have - want), d["file"])
    return ([f"{CLASS} module {n}: " + "; ".join(x for x in (f"the elaborated module lacks port(s) {', '.join(a[:12])}" if a else "",
                                                          f"the tree does not declare port(s) {', '.join(b[:12])}" if b else "") if x) + f" ({f})"
             for n, (a, b, f) in sorted(bad.items())], len(seen))


def finish(out, res, trial):
    """write record and marker -> the lines that stop this bind"""
    out = Path(out)
    (out / MARKER).unlink(missing_ok=True)
    verdict = "STOP" if res["stop"] else "NOT CHECKED" if res["report"] else "OK"
    (out / RECORD).write_text(json.dumps(dict(schema="opentallas.bind_elab_fresh.v1", verdict=verdict, trial=bool(trial and res["stop"]), **res), indent=1) + "\n")
    if res["stop"] and trial:
        (out / MARKER).write_text(json.dumps(dict(do_not_count=True, flag="netlist elaborated from other sources (--trial)", findings=res["stop"]), indent=1) + "\n")
        return []
    return res["stop"]
