"""codex_lift: the OWNER 12-13 Codex lift on the export paths (EXPORT-NOW 12-15).

OWNER 2026-12-13 17:55 PST "yes, lift every codex unit" (posts/OPS-LANE.md:938): the lift is recorded per database sha256 in
lanes/CODEX-DNC-LIFT.tsv (hub), one row per database:

    <db sha256, 64 hex> <TAB> <unit> <TAB> <written lift reference>        ('#' lines are comments)

A record whose kit dir carries the Codex DO_NOT_COUNT marker ("Codex private canary, never export") is accepted by the export
paths (signoff.py auto_export_enqueue, auto_export.py enqueue / host probe / drain) only when
  - EVERY DO_NOT_COUNT marker beside the record (report dir and its parent) is that Codex marker and names no defect, and
  - the record's database sha256 (inputs.odb_sha256 / short scan odb_sha256, all present values equal) has a row in the lift file.
Any other marker, a marker that also names a defect, a database not in the file, or no readable lift file: refused as before.
The evidence gates (short scan, PG, DRC, stage-1 checks) are not touched here; they still decide.

The ONE reader of the lift file for the export paths: signoff.py imports it, auto_export.py imports it and embeds this module's
source in its host probe (so only os / re / json here, no repo imports).  The drain re-checks the hashed database against the
lifted sha and writes the lift row (file:line, unit, reference) into the exported INDEX row and ledger unit.

File lookup: $OT_CODEX_DNC_LIFT if set (only that file), else ~/coord/lanes/CODEX-DNC-LIFT.tsv (hub), else the host copy
~/.local/state/ot-auto-export/CODEX-DNC-LIFT.tsv; the first readable file is used.
"""
import os
import re
import sys

LIFT_NAME = "CODEX-DNC-LIFT.tsv"
CODEX_MARKER_RE = r"\A\s*Codex private canary, never export\b"
# a DO_NOT_COUNT text that names a real defect (auto_export.marker_defect imports this and adds canary / never export)
DEFECT_RE = r"KNOWN-DEFECT|unpowered|open[^.\n]{0,40}(power|supply)|power[- ]rail|PG[- ]OPEN|NOT EQUIVALENT|\bshort(s|ed)?\b"
_SHA_RE = r"[0-9a-f]{64}"


def lift_paths():
    env = os.environ.get("OT_CODEX_DNC_LIFT")
    if env:
        return [env]
    h = os.path.expanduser("~")
    return [os.path.join(h, "coord/lanes", LIFT_NAME), os.path.join(h, ".local/state/ot-auto-export", LIFT_NAME)]


def read_lift(path=None):
    """-> {db sha256: dict(sha, unit, ref, file, line)} from the first readable lift file ({} when none is readable).
    A lift row needs a full 64-hex sha256 in column 1 (no prefix matching); the first row of a sha wins.
    A WITHDRAWAL row is a row whose reference column (3rd) starts with WITHDRAWN (any case, as a word): it withdraws every lifted sha
    that starts with its column-1 value (case-folded; a full sha or a 12+ hex prefix), whatever the row order.  Prose that merely
    mentions a withdrawal later in the reference ('previous hold WITHDRAWN, OWNER lift') does not withdraw.
    Host copies follow the hub file lazily (at the next spool probe with a readable hub file); the drain always re-reads the hub file."""
    for p in ([path] if path else lift_paths()):
        rows = read_lift_file(p)
        if rows is not None:
            return rows
    return {}


def read_lift_file(p):
    """-> the lift rows of file p, or None when p cannot be read (a missing file is not an empty lift).
    Withdrawal rows that are not well formed are never silently ignored (COORD 12-16): a misplaced WITHDRAWN (unit column, a later or
    empty-preceded column, a space-separated row) whose first token is a full sha or a 12+ hex prefix still withdraws (the safe
    direction) and is reported; one with no usable sha, and a well-formed withdrawal that matches no lift row, are reported (_malformed)."""
    try:
        fh = open(p, errors="replace")
    except OSError:
        return None
    for k in [k for k in MALFORMED if k[0] == p]:          # this read's report replaces the last one for p
        del MALFORMED[k]
    out, withdrawn = {}, []
    W = r"\s*WITHDRAWN\b"
    with fh:
        for n, ln in enumerate(fh, 1):
            if not ln.strip() or ln.startswith("#"):
                continue
            c = ln.rstrip("\n").split("\t")
            s = c[0].strip().lower()
            if len(c) > 2 and re.match(W, c[2], re.I):      # checked before the strict sha test: a withdrawal is never dropped
                if re.fullmatch(r"[0-9a-f]{12,64}", s):
                    withdrawn.append((s, n, ln))
                else:
                    _malformed(p, n, ln, "ignored: column 1 %r is not a sha256 or a 12+ hex prefix" % c[0][:80])
                continue
            misplaced = ((len(c) > 1 and re.match(W, c[1], re.I))                                   # WITHDRAWN in the unit column
                         or any(re.match(W, x, re.I) for x in c[3:])                                 # in a column after the reference
                         or (len(c) == 1 and re.search(r"\bWITHDRAWN\b", ln, re.I)))               # no tabs at all (space-separated)
            if misplaced:
                tok = (ln.split() or [""])[0].lower()
                if re.fullmatch(r"[0-9a-f]{12,64}", tok):
                    withdrawn.append((tok, n, ln))
                    _malformed(p, n, ln, "applied as a withdrawal of %s, but WITHDRAWN belongs at the start of the 3rd tab-separated column" % tok[:16])
                else:
                    _malformed(p, n, ln, "ignored: misplaced WITHDRAWN and no sha256 / 12+ hex prefix as the first token")
                continue
            if re.fullmatch(_SHA_RE, s) and s not in out:
                out[s] = dict(sha=s, unit=c[1].strip() if len(c) > 1 else "", ref=c[2].strip() if len(c) > 2 else "",
                              file=p, line=n)
    lifted = list(out)
    for w, n, ln in withdrawn:
        hit = [k for k in lifted if k.startswith(w)]
        for k in hit:
            out.pop(k, None)
        if not hit:
            _malformed(p, n, ln, "withdraws nothing: no lift row starts with %s" % w[:16])
    return out


MALFORMED = {}       # (file, line) -> reason, for the last read of each file
_LOGGED = set()      # (file, line, row text) already written to stderr by this process


def _malformed(p, n, ln, why):
    """report a withdrawal row that is not well formed: stderr once per (file, line, row text) per process (the drain journal, the signoff log;
    the host probe gets parsed rows from the hub, so it does not re-report) and MALFORMED for callers"""
    MALFORMED[(p, n)] = why
    key = (p, n, ln.rstrip("\n"))
    if key not in _LOGGED:
        _LOGGED.add(key)
        try:       # a closed stderr / broken pipe never breaks the reader (the drain, the hook); MALFORMED still holds the report
            sys.stderr.write("CODEX-LIFT malformed withdrawal row %s:%d (%s): %s\n" % (p, n, why, ln.rstrip("\n")[:200]))
        except (OSError, ValueError):
            pass


def hub_lift_path():
    """the hub's lift file ($OT_CODEX_DNC_LIFT, else ~/coord/lanes/CODEX-DNC-LIFT.tsv): the drain reads only this one, never a host copy"""
    return lift_paths()[0]


def record_db_sha(rec):
    """the database sha256 a record names: inputs.odb_sha256 and the short scan's odb_sha256.  '' when none, or when they differ."""
    if not isinstance(rec, dict):
        return ""
    inp = rec.get("inputs") if isinstance(rec.get("inputs"), dict) else {}
    ch = rec.get("checks") if isinstance(rec.get("checks"), dict) else {}
    vals = []
    for src in (inp, ch.get("short_scan"), rec.get("short_scan")):
        v = src.get("odb_sha256") if isinstance(src, dict) else None
        if v is not None:
            vals.append(v)
    if not vals or any(not isinstance(v, str) or not re.fullmatch(_SHA_RE, v) for v in vals) or len(set(vals)) != 1:
        return ""
    return vals[0]


def is_codex_marker(text):
    """the Codex private-canary marker, naming no defect besides"""
    if not isinstance(text, str):
        return False
    m = re.match(CODEX_MARKER_RE, text, re.I)
    # the text after the Codex phrase must add nothing that blocks on its own: a defect, another canary / never-export reason, a superseded unit
    return bool(m) and not re.search(DEFECT_RE + r"|canary|never export|supersed", text[m.end():], re.I)


def dnc_markers(report_dir):
    """[(path, text)] of the DO_NOT_COUNT files in report_dir and its parent (the dirs both export entry points look at)"""
    out = []
    for d in (report_dir, os.path.dirname(report_dir)):
        p = os.path.join(d, "DO_NOT_COUNT")
        if os.path.isfile(p):
            try:
                with open(p, errors="replace") as fh:
                    out.append((p, fh.read(4000)))
            except OSError:
                out.append((p, ""))
    return out


def codex_lift_hit(report_dir, rec, lift):
    """-> None, or the lift row + dict(db_sha, markers) when the record's DO_NOT_COUNT markers are all the Codex marker and its
    database sha256 is lifted.  None when there is no marker at all (nothing to lift)."""
    markers = dnc_markers(report_dir)
    if not markers or not all(is_codex_marker(t) for _p, t in markers):
        return None
    db = record_db_sha(rec)
    row = (lift or {}).get(db) if db else None
    if not row:
        return None
    return dict(row, db_sha=db, markers=[p for p, _t in markers])


def citation(row):
    """one-line audit text of a lift row for INDEX src / logs (no tabs or newlines)"""
    ref = re.sub(r"[\t\r\n]+", " ", str(row.get("ref") or "")).replace("[", "(").replace("]", ")")
    return "CODEX-LIFT[db %s, %s:%s %s: %s]" % (str(row.get("db_sha") or row.get("sha") or "")[:16], os.path.basename(str(row.get("file") or LIFT_NAME)),
                                               row.get("line", "?"), row.get("unit") or "-", ref[:200])
