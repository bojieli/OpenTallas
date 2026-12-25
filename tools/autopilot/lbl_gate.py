"""lbl_gate.py -- LOOK-BEFORE-LAUNCH admission check (LAUNCH-GUARD 11-23, OWNER 11-22 23:2x, COORD Fable flow review FIX 1).

Rule: a NEW launch of an unsigned type -- a relaunch of a failed attempt, or the first attempt of a plan-event row -- starts only when the type's
row in ~/coord/lanes/VIS-COVERAGE.tsv (column 9, row_status) says the family was looked at and fixed:

  allowed   PROBE-PASS, NONE-NEEDED, and the later states IN-EVENT, SIGNED (the header orders DRAFT|PRE-PASS|PROBE-PASS|IN-EVENT|SIGNED|NONE-NEEDED;
            LAUNCH-GUARD ruling: a state past PROBE-PASS is not held, the less restrictive reading), and PROBE-THROUGH (COORD 11-24 08:04 ruling (2),
            VIS-REOWN: a DRAFT row past the 30-min visual-review SLA launches as a probe now; OWNER: probes never wait, review never blocks)
  refused   DRAFT, PRE-PASS (and any other status) -> reason LBL-<status>
  expired   P-LBL-STALE-VERDICT (11-29): a refusing row (FAIL/DRAFT/PRE-PASS) records in column 12 (judged_sha) the kit / form (plan) sha its verdict judged.  When the
            caller knows the live form sha and the row's judged_sha differs (prefix match), or the row has no judged_sha and the caller asked for expire_unsha, the
            verdict is UNSURE: admitted as probe-through with tag LBL-<status>-EXPIRED instead of refused.  A matching sha is refused as before.
  no row    not held (the tracker lists every unsigned type from OWNERS-SWEEP; a type it does not list has no verdict to wait for) -> LBL-NOROW, logged

Never refused: probe kits (OT_PROBE_THROUGH=1 in the gen env, or a private goal place / geom / cts / grt), and anything already running (callers only
ask at a NEW admission).  The table is data driven: read from the coord hub, cached in memory and on disk, refreshed every REFRESH_S (5 min); when no
copy can be read at all the gate does not hold (LBL-NOTABLE, logged by the caller).

Matching an item to a row: the item name, then without a leading 'ot_', then its variant base (cut at '__cl' / '__pv'): sibling rows of that base
decide (any allowed sibling allows).  The VIS die column (HEAD/KV/QC/S81) is matched to the wave die when the caller passes one.
MEASURED PROMOTION (SHARED-GATES 11-29, FABLE-FLOW 1.4 P-VISCOV-ROW-NO-WRITER): nothing wrote row_status, so an LBL-DRAFT row blocked every sign-off
launch of its type (S81 t12 PILOT arm) until a human edited the hub file.  Now a MEASURED final-stage probe (measured_ok: stage cts / grt / route /
signoff, TT setup >= -42 ps, internal FF hold >= 0, route DRC 0, GRT overflow 0; place numbers and geometric proxies never count) both
  * admits the type at once: check(..., measured=evidence) -> LBL-MEASURED-OK (kit_wave.private_lbl_refusal reads private.lbl_measured / OT_LBL_MEASURED), and
  * promotes the row: `python3 -I lbl_gate.py promote --die S81 --type T --evidence FILE [--coord DIR] [--commit]` rewrites a DRAFT / PRE-PASS / blank row
    to PROBE-PASS with the evidence in its verdict column (only those states; never a later one, never a BAD-evidence row), through bin/coord-commit.sh.
EVIDENCE file: {"stage","setup_wns_ps","hold_wns_ps","drc","overflow","source"} or a kit signoff.json (checks.setup_tt / hold_ff / route.drc, stage route).
Stdlib only; pure functions apart from load() and promote_file().
"""
import json
import os
import re
import subprocess
import sys
import time

REFRESH_S = 300
ALLOWED = ("PROBE-PASS", "NONE-NEEDED", "IN-EVENT", "SIGNED", "PROBE-THROUGH")
PROBE_GOALS = ("place", "geom", "cts", "grt")
REL = "lanes/VIS-COVERAGE.tsv"
CACHE = os.path.expanduser(os.environ.get("OT_LBL_CACHE", "~/.local/state/lbl/VIS-COVERAGE.tsv"))
DIE_MAP = {"s81": "S81", "s81_head": "HEAD", "head": "HEAD", "qwen_kvsys": "KV", "kv": "KV", "qwen_compute": "QC", "qc": "QC", "hbm": "HBM"}
_MEM = {"t": 0.0, "rows": None, "src": ""}


def parse(text):
    """VIS-COVERAGE text -> [(die, type, family, row_status)] (comment / header lines skipped)"""
    out = []
    for ln in (text or "").splitlines():
        if not ln.strip() or ln.startswith("#"):
            continue
        f = ln.split("\t")
        if len(f) < 9 or f[0] == "die":
            continue
        out.append((f[0].strip(), f[1].strip(), f[2].strip(), f[8].strip().upper(), (f[11].strip() if len(f) > 11 else ""), f[3].strip()))
    return out


def _read_local():
    for base in (os.environ.get("OT_COORD_DIR"), os.path.expanduser("~/coord")):
        if base:
            try:
                with open(os.path.join(base, REL), encoding="utf-8", errors="replace") as f:
                    return f.read(), os.path.join(base, REL)
            except OSError:
                pass
    return None, ""


def _read_hub(hub):
    try:
        p = subprocess.run(["ssh", "-n", "-o", "ControlPath=none", "-o", "BatchMode=yes", "-o", "ConnectTimeout=15", hub, f"cat ~/coord/{REL}"],
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.SubprocessError):
        return None
    return p.stdout if p.returncode == 0 and p.stdout.strip() else None


def _write_cache(text):
    try:
        os.makedirs(os.path.dirname(CACHE), exist_ok=True)
        tmp = f"{CACHE}.{os.getpid()}"
        with open(tmp, "w") as f:
            f.write(text)
        os.replace(tmp, CACHE)
    except OSError:
        pass


def load(reader=None, hub=None, now=None, refresh_s=REFRESH_S):
    """-> (rows or None, source).  reader() -> text is the only source when given (the wave / autopilot pass their read_coord).  Otherwise (run-item on any host),
    after the memory cache (refresh_s): the local coord file, the disk cache when it is younger than refresh_s, the hub over ssh, the disk cache of any age."""
    now = time.time() if now is None else now
    if _MEM["rows"] is not None and now - _MEM["t"] < refresh_s:
        return _MEM["rows"], _MEM["src"]
    text, src = None, ""
    if reader is not None:                               # the caller's coord view is the only source (the wave / autopilot read origin/coord/state)
        try:
            text = reader() or None
        except Exception:
            text = None
        rows = parse(text) if text else None
        _MEM.update(t=now, rows=rows, src="reader" if rows is not None else "")
        return rows, _MEM["src"]
    if text is None:
        text, src = _read_local()
    if text is None:
        try:
            if now - os.path.getmtime(CACHE) < refresh_s:
                text, src = open(CACHE).read(), CACHE
        except OSError:
            pass
    if text is None:
        text = _read_hub(hub or os.environ.get("OT_HUB_NAME") or "intel2")
        src = f"{hub or os.environ.get('OT_HUB_NAME') or 'intel2'}:~/coord/{REL}" if text else ""
    if text is None:
        try:
            text, src = open(CACHE).read(), CACHE + " (stale)"
        except OSError:
            pass
    if text is None:
        _MEM.update(t=now, rows=None, src="")
        return None, ""
    rows = parse(text)
    if src and not src.startswith(CACHE):
        _write_cache(text)
    _MEM.update(t=now, rows=rows, src=src)
    return rows, src


def reset_cache():
    _MEM.update(t=0.0, rows=None, src="")


def variant_base(name):
    return re.split(r"__(?:cl|pv)[0-9a-f]{6,}", name, maxsplit=1)[0]


def lookup(rows, item, die=None):
    """-> (status, matched type) or (None, '') when no row covers the item"""
    r = lookup_row(rows, item, die)
    return (r[3], r[1] + (" (variant sibling)" if r[1] not in (item, item[3:] if item.startswith("ot_") else item) else "")) if r else (None, "")


def lookup_row(rows, item, die=None):
    """-> the matching row tuple (die, type, family, status, judged_sha, vis_lane) or None"""
    vd = DIE_MAP.get(str(die or "").lower())
    rs = [r for r in rows if not vd or r[0].upper() == vd] or ([] if vd else rows)
    names = [item] + ([item[3:]] if item.startswith("ot_") else [])
    for n in names:
        hit = [r for r in rs if r[1] == n]
        if hit:
            return hit[-1]
    for n in names:
        b = variant_base(n)
        sib = [r for r in rs if r[1] == b or r[1].startswith(b + "__")]
        if sib:
            ok = [r for r in sib if r[3] in ALLOWED]
            return (ok or sib)[-1]
    return None


def is_probe(env=None, goal=None):
    """a probe kit: OT_PROBE_THROUGH=1 in its gen env, or a private goal that stops before sign-off"""
    if str((env or {}).get("OT_PROBE_THROUGH", "")).strip() == "1":
        return "OT_PROBE_THROUGH=1"
    if goal and str(goal).strip().lower() in PROBE_GOALS:
        return f"goal {str(goal).strip().lower()}"
    return ""


FINAL_STAGES = ("cts", "grt", "route", "signoff")      # measured final-stage evidence only: route > GRT > CTS > place (place never counts)
PROMOTABLE = ("DRAFT", "PRE-PASS", "")


def _num(x):
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return x if abs(x) < 1e6 else None


def evidence_from(d):
    """normalise an evidence dict: its own keys, or a kit signoff.json (stage route)"""
    if not isinstance(d, dict):
        return {}
    if "checks" in d:
        ch = d.get("checks") or {}
        hf = ch.get("hold_ff") or {}
        drc = (ch.get("drc") or {}).get("count") if isinstance(ch.get("drc"), dict) else (d.get("route") or {}).get("drc")
        hold = hf.get("wns_ps")
        if _num(hold) is not None and _num(hold) < 0 and hf.get("verdict") == "PASS" and hf.get("port_only_needs_parent") is True:
            hold = 0.0                                   # input-port-start-only misses are deferred to the parent (R-MINIMAL INTERNAL hold)
        return {"stage": "route", "setup_wns_ps": (ch.get("setup_tt") or {}).get("wns_ps"), "hold_wns_ps": hold, "drc": drc,
                "overflow": 0, "source": "signoff.json"}
    return dict(d)


def measured_ok(ev):
    """-> (ok, why).  R-MINIMAL numbers on a final-stage probe: setup >= -42 ps, hold >= 0, DRC 0 (route), overflow 0 (when given)"""
    ev = evidence_from(ev)
    stage = str(ev.get("stage") or "").lower()
    if stage not in FINAL_STAGES:
        return False, f"stage {stage or '?'} is not a final stage ({'/'.join(FINAL_STAGES)})"
    su, ho, drc, ov = _num(ev.get("setup_wns_ps")), _num(ev.get("hold_wns_ps")), _num(ev.get("drc")), _num(ev.get("overflow"))
    if su is None or su < -42.0:
        return False, f"setup {ev.get('setup_wns_ps')} not >= -42 ps"
    if stage in ("route", "signoff") and (ho is None or ho < 0.0):
        return False, f"hold {ev.get('hold_wns_ps')} not >= 0"
    if ho is not None and ho < 0.0:
        return False, f"hold {ho} < 0"
    if stage in ("route", "signoff") and (drc is None or drc != 0):
        return False, f"DRC {ev.get('drc')} not 0"
    if ov is not None and ov != 0:
        return False, f"GRT overflow {ov}"
    return True, f"{stage} setup {su} hold {ho} drc {drc}"


def promote_text(text, die, typ, note, stamp):
    """-> (new text, [promoted types]).  Rewrites the exact (die, type) row (and nothing else) from a PROMOTABLE state to PROBE-PASS: column 9
    row_status, column 10 updated, an evidence tag appended to column 6.  Other states, other rows and every comment line are kept byte for byte."""
    out, hit = [], []
    for ln in (text or "").splitlines(keepends=True):
        body = ln.rstrip("\n")
        f = body.split("\t")
        if not body.startswith("#") and len(f) >= 9 and f[0].strip() == die and f[1].strip() == typ and f[8].strip().upper() in PROMOTABLE:
            f[8] = "PROBE-PASS"
            if len(f) > 9:
                f[9] = stamp
            f[5] = (f[5] + " " if f[5] not in ("", "-") else "") + f"[LBL-PROMOTE {stamp} measured: {note}]"
            ln = "\t".join(f) + ln[len(body):]
            hit.append(typ)
        out.append(ln)
    return "".join(out), hit


def promote_file(coord, die, typ, evidence, commit=False, stamp=None):
    """measured evidence -> row writer.  -> (ok, message).  commit=True runs bin/coord-commit.sh (hub only; writes go through it)"""
    ok, why = measured_ok(evidence)
    if not ok:
        return False, f"LBL-PROMOTE refused {die}/{typ}: {why}"
    path = os.path.join(coord, REL)
    with open(path, encoding="utf-8") as f:
        text = f.read()
    stamp = stamp or time.strftime("%m-%d %H:%M")
    new, hit = promote_text(text, die, typ, why, stamp)
    if not hit:
        return False, f"LBL-PROMOTE {die}/{typ}: no DRAFT / PRE-PASS / blank row of that exact type (nothing written)"
    tmp = f"{path}.{os.getpid()}.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(new)
    os.replace(tmp, path)
    if commit:
        r = subprocess.run(["bash", os.path.join(coord, "bin/coord-commit.sh"), f"LBL-PROMOTE {die}/{typ} PROBE-PASS ({why})", REL],
                           cwd=coord, capture_output=True, text=True, timeout=600)
        if r.returncode != 0:
            return False, f"LBL-PROMOTE {die}/{typ}: row written, commit failed: {(r.stdout + r.stderr).strip()[-200:]}"
    return True, f"LBL-PROMOTE {die}/{typ} -> PROBE-PASS ({why})"


def load_measured(private=None, env=None):
    """the measured evidence a private spec names (private.lbl_measured path, or OT_LBL_MEASURED), else None; unreadable -> None"""
    path = (private or {}).get("lbl_measured") or (env if env is not None else os.environ).get("OT_LBL_MEASURED")
    if not path:
        return None
    try:
        with open(os.path.expanduser(path), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def sha_matches(judged, form):
    a, b = (judged or "").strip().lower(), (form or "").strip().lower()
    return bool(a and b and (a.startswith(b) or b.startswith(a)))


def check(item, die=None, env=None, goal=None, rows=None, reader=None, hub=None, now=None, measured=None, form_sha=None, expire_unsha=False, integrator=""):
    """-> (refused: bool, reason 'LBL-<status>' / 'LBL-NOROW' / 'LBL-NOTABLE' / 'LBL-PROBE' / 'LBL-<status>-OK', detail)"""
    pr = is_probe(env, goal)
    if pr:
        return False, "LBL-PROBE", f"probe kit ({pr}): never held"
    if rows is None:
        rows, src = load(reader=reader, hub=hub, now=now)
        if rows is None:
            return False, "LBL-NOTABLE", f"{REL} unreadable here and on the hub: not held"
    row = lookup_row(rows, item, die)
    status, typ = lookup(rows, item, die)
    if status is None:
        return False, "LBL-NOROW", f"no {REL} row for {item}: not held"
    if status in ALLOWED:
        return False, f"LBL-{status}-OK", f"{REL} {typ} {status}"
    if measured:
        ok, why = measured_ok(measured)
        if ok:
            return False, "LBL-MEASURED-OK", f"{REL} {typ} is {status or 'blank'} but a measured final-stage probe passes R-MINIMAL ({why})"
    judged = row[4] if row and len(row) > 4 else ""
    vis = row[5] if row and len(row) > 5 else ""
    if (judged and form_sha and not sha_matches(judged, form_sha)) or (not judged and expire_unsha):
        why = (f"judged_sha {judged[:12]} != live form {str(form_sha)[:12]}" if judged else "no judged_sha recorded")
        return False, f"LBL-{status or 'BLANK'}-EXPIRED", (f"{REL} row {typ} is {status or 'blank'} but its verdict is stale ({why}): UNSURE, admitted as probe-through "
                                                           f"[vis_lane {vis or '-'}; integrator {integrator or '-'}]")
    return True, f"LBL-{status or 'BLANK'}", (f"{REL} row {typ} is {status or 'blank'}: no relaunch / first attempt until its family row is PROBE-PASS or NONE-NEEDED "
                                              f"(LOOK-BEFORE-LAUNCH, OWNER 11-22; probe kits OT_PROBE_THROUGH=1 / goal place|geom|grt run) "
                                              f"[vis_lane {vis or '-'}; integrator {integrator or '-'}]")


def main(argv=None):
    import argparse
    ap = argparse.ArgumentParser(description="LOOK-BEFORE-LAUNCH row writer: promote a VIS-COVERAGE row on measured final-stage evidence")
    sub = ap.add_subparsers(dest="cmd", required=True)
    pr = sub.add_parser("promote")
    pr.add_argument("--die", required=True)
    pr.add_argument("--type", required=True)
    pr.add_argument("--evidence", required=True)
    pr.add_argument("--coord", default=os.path.expanduser("~/coord"))
    pr.add_argument("--commit", action="store_true")
    a = ap.parse_args(argv)
    try:
        with open(a.evidence, encoding="utf-8") as f:
            ev = json.load(f)
        ok, msg = promote_file(a.coord, a.die, a.type, ev, commit=a.commit)
    except (OSError, ValueError) as e:
        ok, msg = False, f"LBL-PROMOTE {a.die}/{a.type}: {e}"
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
