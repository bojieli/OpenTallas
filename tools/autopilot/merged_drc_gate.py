"""OWNER 11-30: a block that contains macros counts as signed off only after the full merged-layout (merged-GDS) DRC PASSes.

Which records: hard-core macros (our own hardened blocks; generated SRAM/ROM models and hard-IP PHY abstracts have no layout to
merge, so there is nothing to check).  Records signed off before SINCE stay counted until they have a verdict; records with a
real violation are held by mark-only KNOWN-DEFECT rows in lanes/COUNT-DO-NOT-COUNT.tsv.  Records signed off from SINCE on count
only with a PASS row in lanes/MERGED-DRC.tsv (tools/autopilot/merged_drc_queue.py writes it):

  odb_sha <tab> record_sha <tab> host:signoff_dir <tab> die <tab> element <tab> PASS|FAIL|LANDING-FAIL|UNVERIFIABLE|ERROR <tab> detail <tab> date

LANDING-FAIL (DECK-MARK 12-15): the landing check found a short / open pin while the merged deck passed or did not run; decisive and
never a PASS, exactly like FAIL.

Pure functions without imports from the checkout: the counter's remote record scan embeds them as source (REMOTE_PY).
"""
import os
import re

GENERATED = r"^(ot_sram_|ot_rom_|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g|ot_s81_pma_|ot_qkvd_ucie_)"
SINCE = "2026-11-30T09:30:00"          # UTC, the record's `generated` stamp
VERDICTS = "lanes/MERGED-DRC.tsv"


def mgd_hard_macros(record):
    """hard-core macro masters the record's STA loaded a Liberty model for"""
    import re
    names = set()
    corners = record.get("corners") if isinstance(record, dict) else None
    for corner in (corners or {}).values():
        if isinstance(corner, dict):
            for lib in corner.get("macro_libs") or []:
                names.add(re.sub(r"(_(tt|ff|ss))?\.lib(\.gz)?$", "", str(lib).rsplit("/", 1)[-1]))
    generated = r"^(ot_sram_|ot_rom_|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g|ot_s81_pma_|ot_qkvd_ucie_)"
    return sorted(n for n in names if not re.match(generated, n))


def mgd_blind(record):
    """BUG-1 12-14: True when the record carries no corners/macro_libs data at all (its STA was never loaded into this
    signoff.json, as with the S81 column stage-1 signoff population, 12-07), so mgd_hard_macros() returning [] is not
    evidence of "no hard macros" -- it is evidence of nothing.  A record whose corners DO carry macro_libs data (even an
    empty list, a real "this corner used no macros") is not blind: that [] is trustworthy."""
    corners = record.get("corners") if isinstance(record, dict) else None
    if not isinstance(corners, dict) or not corners:
        return True
    return not any(isinstance(corner, dict) and "macro_libs" in corner for corner in corners.values())


def mgd_needed(record, since="2026-11-30T09:30:00"):
    """True when this record counts only with a merged-DRC PASS"""
    from datetime import datetime, timezone
    # GATE-HOLES 12-05 (COORD): a record that itself says its merged-layout DRC is open or failed binds a hard-core view and
    # never counts without a PASS row, whatever its date (13 QC units still credited such records beside clean ones)
    checks = (record or {}).get("checks") if isinstance(record, dict) else None
    own = (checks or {}).get("merged_gds_drc") if isinstance(checks, dict) else None
    if isinstance(own, dict) and own.get("verdict") in ("NOT RUN", "FAIL", "LANDING-FAIL", "ERROR", "UNVERIFIABLE", "PENDING"):
        return True

    def as_utc(timestamp):
        stamp = datetime.fromisoformat(str(timestamp).replace("Z", "+00:00"))
        if stamp.tzinfo is None:
            return stamp.replace(tzinfo=timezone.utc)
        return stamp.astimezone(timezone.utc)

    try:
        generated = as_utc((record or {}).get("generated"))
        cutoff = as_utc(since)
    except ValueError:
        return False
    if generated < cutoff:
        return False
    # BUG-1 12-14: a blind record (no corners/macro_libs at all, e.g. the S81 column stage-1 signoff population) still
    # needs the check -- merged_drc_record.py finds the real hard macros from the ODB itself regardless of what the
    # signoff.json says; only a record that POSITIVELY shows zero hard macros is skipped as nothing-to-check.
    return bool(mgd_hard_macros(record)) or mgd_blind(record)


def _rows(path):
    rows = []
    try:
        with open(path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 6 and not line.startswith("#"):
                    rows.append(f)
    except OSError:
        pass
    return rows


def latest_verdicts(rows):
    """COREGDS-R2 (COORD 12-01): the LATEST decisive verdict per ODB wins (the ledger is append-only, so file order is time order).
    A FAIL from a tool older than the in-tool witness fix (3904d958155) is superseded by any newer PASS/FAIL row of the same ODB; UNVERIFIABLE /
    ERROR rows decide nothing.  Optional 9th column = the tool sha that judged the row (informative).  -> {odb_sha: row}"""
    last = {}
    for f in rows:
        if f[5] in ("PASS", "FAIL", "LANDING-FAIL") and f[0]:
            last[f[0]] = f
    return last


# DECK-ONLY 12-22 (OWNER "treat M4/M5 as deck-only, count them"; COUNT-AUDIT spec, OWNER-RULES entry sha 9d69e56c8245): the min-parallel-run rules M4.S.5 and M5.S.5 (deck line 392) are
# absent from the tech LEF, so a merged-DRC FAIL made of ONLY those rules does not stop the count.  One constant, one WHOLE-TEXT grammar (the one routed_tier.deck_mark_text applies to
# COLUMN-DECK rows, copied here because this module is a flat stdlib-only file the hub copies; test_merged_drc_deck_only_1222 pins the two to the same answers): the detail must be
#   "<N> new markers at hard cores {'<rule>': <n>, ...}" with every rule in DECK_ONLY_RULES, positive counts summing to N,
#   + the CLEAN landing statement, exactly once, in the form the measuring tool writes since 12-15 (0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal),
#   + nothing else but known provenance tokens (a date, the tool name, the host ...).
# Fail closed: a row that does not state the clean landing (an open pin is then not ruled out), states any landing count above 0, names another rule anywhere, or carries ANY unrecognised
# word or number blocks.  The row stays a FAIL for every measuring reader (it is never a PASS: DRC proven and the marks never read it as one); only the counter's gate / the holds treat it
# as passed, and the publish counts it as its own class.
DECK_ONLY_RULES = frozenset({"M4.S.5", "M5.S.5"})
DECK_CLEAN_LANDING = "landing check: 0 parent shapes on a macro pin of another net; 0 macro pins whose net never reaches the real pin metal"
_DECK_MARKERS = re.compile(r"\b([0-9]+) new markers at hard cores (\{[^{}]*\})")
_DECK_PAIR = re.compile(r"'([A-Za-z0-9.\-]+)': ([0-9]+)")
_DECK_LANDING_COUNTS = (re.compile(r"(\d+) parent shapes? on a macro pin"), re.compile(r"(\d+) macro pins? whose net never reaches"))
_DECK_DEFECT_WORDS = re.compile(r"short|open|float|connect|resolv|wrong|lvs|mismatch|antenna|missing|error|crash|fail|not run|measured|"
                                r"withdr|violat|gating|marker|\bnets?\b|\bpins?\b", re.I)
_DECK_COUNTED_PHRASE = re.compile(r"\b\d+\s+[A-Za-z]")
_DECK_TOKEN = re.compile(r"[^\s,;:()\[\]{}]+")
_DECK_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?)?\b")
_DECK_PROVENANCE_WORDS = frozenset((
    "merged_drc_record.py", "--need-all-cores", "--landing-check", "--rom-only-empty", "run", "rerun", "re-run", "on", "shared", "cache",
    "local-copy", "stage", "new", "row", "rows", "in", "of", "the", "same", "a", "first-run", "batch", "synced", "from", "no", "and",
    "after", "retry", "landing.json", "record.json", "lanes/merged-drc.tsv", "lanes/column-deck.tsv", "merged-drc.tsv", "dry", "scenario", "b"))
_DECK_PROVENANCE_FORMS = (
    re.compile(r"^col_[a-z0-9_]+$"),
    re.compile(r"^(?:epyc|intel|gold|ot-gold)\d+$"),
    re.compile(r"^\d+-master$"),
    re.compile(r"^\d{1,2}-\d{1,2}$"),
    re.compile(r"^[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)+$"),
)


def _deck_provenance_only(rest):
    for tok in _DECK_TOKEN.findall(rest):
        tok = tok.strip(".'\"")
        if tok and tok.lower() not in _DECK_PROVENANCE_WORDS and not any(rx.match(tok) for rx in _DECK_PROVENANCE_FORMS):
            return False
    return True


def deck_markers(note):
    """-> (N, {rule: count}) of the ONE "<N> new markers at hard cores {...}" of a row's detail, or None when there is none, more than one dict, or a dict that is not exactly {'str': int, ...}"""
    note = str(note or "")
    found = _DECK_MARKERS.findall(note)
    if len(found) != 1 or note.count("{") != 1 or note.count("}") != 1:
        return None
    body = found[0][1][1:-1]
    pairs = _DECK_PAIR.findall(body)
    if not pairs or ", ".join("'%s': %s" % p for p in pairs) != body.strip() or len({k for k, _ in pairs}) != len(pairs):
        return None
    d = {k: int(v) for k, v in pairs}
    if not all(v > 0 for v in d.values()):
        return None
    return int(found[0][0]), d


# PIN-CUT-PLACES 12-26: the queue's note on the accepted pin cuts (merged_drc_queue.pin_cut_mark).  Exactly ONE well-formed note that says the places are clean, or that the table
# lists none for these cores, is dropped before the grammar; every other form (MARKER, NOT LOOKED AT, no table sha, a second note) stays in the text and so blocks (fail closed).
_PIN_CUT_NOTE = re.compile(r"(?:^|(?<=\s))PIN-CUTS (?:none listed for these cores|[1-9][0-9]* places clean)(?:: (?P<cores>[A-Za-z0-9_$]+ [0-9]+(?:, [A-Za-z0-9_$]+ [0-9]+)*))?"
                           r"(?:; in the direct parent: [A-Za-z0-9_$]+ in [A-Za-z0-9_$]+@[0-9a-f]{12}(?:, [A-Za-z0-9_$]+ in [A-Za-z0-9_$]+@[0-9a-f]{12})*)? \[table [0-9a-f]{12}\](?=\s|$)")


def _drop_pin_cut_note(note):
    return _PIN_CUT_NOTE.sub(" ", note) if note.count("PIN-CUTS") == 1 else note


def pin_cut_cores(detail):
    """-> {core: clean places} of the row's one well-formed note (0 = this version of the core has no accepted cut), None when the note is missing or says anything else"""
    note = str(detail or "")
    m = _PIN_CUT_NOTE.search(note) if note.count("PIN-CUTS") == 1 else None
    return None if m is None else {c.split()[0]: int(c.split()[1]) for c in (m["cores"] or "").split(", ") if c}


def deck_only(detail):
    """True only for a row detail that the grammar above reads completely: deck rules only, the clean landing stated, no unknown token"""
    note = _drop_pin_cut_note(str(detail or ""))
    got = deck_markers(note)
    if not got:
        return False
    total, marks = got
    if total != sum(marks.values()) or not marks or not all(k in DECK_ONLY_RULES for k in marks):
        return False
    if note.count(DECK_CLEAN_LANDING) != 1 or any(len(rx.findall(note)) != 1 for rx in _DECK_LANDING_COUNTS):
        return False
    rest = _DECK_MARKERS.sub(" ", note).replace(DECK_CLEAN_LANDING, " ")
    rest = _DECK_DATE.sub(" ", rest)
    return not (_DECK_DEFECT_WORDS.search(rest) or _DECK_COUNTED_PHRASE.search(rest) or not _deck_provenance_only(rest))


# ledger column 10 as merged_drc_queue.exact_mark writes it: "exact=<true|false|unknown>;<master>=<view odb|->:<judged odb|->;...[;reason=<text>]" (557 of 672 live rows, 12-22).  It is
# provenance, not a verdict: the strict form is dropped from the deck text, except its free-text reason=, which still goes through the whole-text grammar.  Anything that is not that
# exact form (a hand-written note, another writer's tag) stays in the text and so blocks unless the grammar knows every token (fail closed).
_EXACT_MARK = re.compile(r"exact=(?:true|false|unknown)(?:;[A-Za-z0-9_.\-]+=(?:-|[0-9a-f]{64}):(?:-|[0-9a-f]{64}))*")


_CORE_PAIR = re.compile(r"([A-Za-z0-9_.\-]+)=(-|[0-9a-f]{64}):(-|[0-9a-f]{64})\Z")


def core_pairs(row):
    """MDRC-CORE 12-24 (COORD): the cores a ledger row names in column 10 (the queue's exact mark).  -> [(master, view_odb|'', judged_odb|'')] ('' for '-');
    [] when the row has no column 10, no exact mark, or no master pair in it.  A token that is not exactly <master>=<64 hex|->:<64 hex|-> is skipped (never guessed)."""
    col = str(row[9]).strip() if len(row) > 9 else ""
    if not col.startswith("exact="):
        return []
    out = []
    for tok in col.split(";")[1:]:
        if tok.startswith("reason="):
            break
        m = _CORE_PAIR.match(tok)
        if m:
            out.append((m.group(1), "" if m.group(2) == "-" else m.group(2), "" if m.group(3) == "-" else m.group(3)))
    return out


def _col10_text(col):
    col = str(col).strip()
    m = _EXACT_MARK.match(col)
    if not m:
        return col
    rest = col[m.end():]
    if not rest:
        return ""
    return rest[len(";reason="):] if rest.startswith(";reason=") else col


def _deck_text(f):
    """the row's detail column plus any column beyond the tool sha (col 7 = date, col 8 = tool sha are provenance, read apart; col 10 = the queue's exact mark, see _col10_text)"""
    return " ".join([f[6]] + ([_col10_text(f[9])] if len(f) > 9 else []) + list(f[10:]))


def deck_free(rows, f):
    """True when `f`, the LATEST decisive row of its database in `rows`, is a deck-only FAIL that may free the database.  A later NARROWER deck result must not free an earlier FULL-deck
    failure (R100): every EARLIER blocking FAIL / LANDING-FAIL row of the same database must carry the SAME non-empty tool sha (optional 9th column, the tool that judged the row) as
    this row; a missing or different sha means the two rows may not judge the same deck scope, and the earlier failure stands (fail closed)"""
    if f[5] != "FAIL" or not deck_only(_deck_text(f)):
        return False
    tool = f[8].strip() if len(f) > 8 else ""
    for g in rows:
        if g is f:
            break
        if g[0] != f[0] or g[5] not in ("FAIL", "LANDING-FAIL"):
            continue
        if g[5] == "FAIL" and deck_only(_deck_text(g)):
            continue
        if not tool or tool != (g[8].strip() if len(g) > 8 else ""):
            return False
    return True


def deck_only_rows(rows):
    """-> [row] of the databases whose LATEST decisive verdict is a FAIL (never a LANDING-FAIL) that deck_free frees"""
    return [f for f in latest_verdicts(rows).values() if deck_free(rows, f)]


def load_deck_only(path):
    """-> set of identities (odb sha, record sha, host:signoff_dir/) of the deck-only FAIL rows (see deck_only_rows)"""
    out = set()
    for f in deck_only_rows(_rows(path)):
        out.update(x for x in (f[0], f[1]) if x)
        if ":" in f[2]:
            out.add(f[2].rstrip("/") + "/")
    return out


def load_failed(path):
    """the routed databases with ANY FAIL / LANDING-FAIL row, as the hub's flat counter holds them (a later PASS of the same database does not release it: that is a separate change with its
    own evidence), except the databases whose deck-only FAIL the owner accepted (deck_free, #639): every record of such a database is a known defect, whatever directory it sits in"""
    rows = _rows(path)
    freed = {f[0] for f in deck_only_rows(rows)}
    return {f[0] for f in rows if f[5] in ("FAIL", "LANDING-FAIL") and f[0]} - freed


def load_passed(path):
    """-> set of identities (odb sha, record sha, host:signoff_dir/) whose LATEST decisive verdict is PASS"""
    out = set()
    for f in latest_verdicts(_rows(path)).values():
        if f[5] == "PASS":
            out.update(x for x in (f[0], f[1]) if x)
            if ":" in f[2]:
                out.add(f[2].rstrip("/") + "/")
    return out


# MERGED-DRC WAIVED 12-22 (OWNER "4. yes.", COORD): the owner waived the merged-DRC gate for seven QC parents signed on another database and QC325.  A WAIVED row is NEVER a PASS:
#   * it is accepted by the COUNTER'S GATE only (load_gate_passed -> count_hourly / autopilot), and only when lanes/MDRC-WAIVER-ALLOW.tsv (COORD-issued, like PLATEAU-ALLOW-REFS) lists
#     the database: `odb_sha256 <tab> unit <tab> coord_ref ("OWNER MM-DD ...") <tab> registered_by <tab> record_sha12`, the record sha12 pinning the row to its record;
#   * every other reader (load_passed, latest_verdicts, DRC proven, the merged-deck marks, retire, queue) keeps reading PASS | FAIL | LANDING-FAIL only: WAIVED is not PASS for them;
#   * a LATER decisive FAIL / LANDING-FAIL row of the same database ends the waiver (file order is time order); a hand-typed WAIVED row alone passes nothing.
WAIVED = "WAIVED"
WAIVER_ALLOW = "lanes/MDRC-WAIVER-ALLOW.tsv"
_OWNER_REF = re.compile(r"^OWNER \d\d-\d\d\b")


DIRECT = "lanes/COUNT-DIRECT.tsv"
DIRECT_FLAG = "+direct"


def parse_waiver_allow(lines):
    """-> {odb sha256: (unit, coord_ref, registered_by, record_sha12, direct_flag)} of the valid lines (iterable of text lines) of the COORD-issued allowlist.  The optional 6th column
    `+direct` (exactly) says COORD accepts this database without a COUNT-DIRECT row (see waived_in_force); the FIRST valid line of a database wins"""
    out = {}
    for line in lines:
        f = [x.strip() for x in line.rstrip("\n").split("\t")]
        if line.startswith("#") or len(f) < 5:
            continue
        if re.fullmatch(r"[0-9a-f]{64}", f[0]) and f[1] and _OWNER_REF.match(f[2]) and len(f[3]) >= 3 and re.fullmatch(r"[0-9a-f]{12}", f[4]) and f[0] not in out:
            out[f[0]] = (f[1], f[2], f[3], f[4], len(f) > 5 and f[5] == DIRECT_FLAG)
    return out


def load_waiver_allow(path):
    """-> the parsed allowlist (parse_waiver_allow) of the file at `path`; a missing or unreadable file allows nothing"""
    try:
        with open(path) as fh:
            return parse_waiver_allow(fh)
    except OSError:
        return {}


def direct_ids(path):
    """-> {first 12 hex of every 12+ hex token of the THIRD column} of lanes/COUNT-DIRECT.tsv.  A row is `host <tab> signoff.json path <tab> record-or-database id(s)`: the third column
    (several ids separated by blanks or commas) names the INDEX record / database the direct count stands for, so the QC325 rule's "this record has a COUNT-DIRECT row" is a real match
    and not "some 12-hex substring occurs on some line" (a path, a comment or another column proves nothing).  A row with fewer than three columns, a comment line and a missing file
    name nothing (fail closed)"""
    try:
        text = open(path).read()
    except OSError:
        return set()
    out = set()
    for ln in text.splitlines():
        f = ln.split("\t")
        if ln.startswith("#") or len(f) < 3:
            continue
        out |= {t[:12] for t in re.split(r"[\s,;]+", f[2]) if re.fullmatch(r"[0-9a-f]{12,64}", t)}      # whole tokens only
    return out


WAIVER_RULED = "lanes/MDRC-WAIVER-RULED.tsv"


def parse_waiver_ruled(lines):
    """-> {odb sha256} of the CLOSED list of databases the owner ruled on (R100, COORD-written lanes/MDRC-WAIVER-RULED.tsv: the seven QC parents + QC325): the first column of every
    non-comment line, 64 lowercase hex.  The allowlist must be a SUBSET of it: an allowlist line for any other database does nothing"""
    out = set()
    for line in lines:
        f = line.rstrip("\n").split("\t")
        if not line.startswith("#") and f and re.fullmatch(r"[0-9a-f]{64}", f[0].strip()):
            out.add(f[0].strip())
    return out


def load_waiver_ruled(path):
    """-> the ruled set of the file at `path`; a missing or unreadable file rules NOTHING (fail closed: no waiver passes)"""
    try:
        with open(path) as fh:
            return parse_waiver_ruled(fh)
    except OSError:
        return set()


def waived_in_force(rows, allow, direct=None, ruled=None):
    """-> [row] of the WAIVED rows in force in `rows`: the LATEST of {PASS, FAIL, LANDING-FAIL, WAIVED} of the database is that WAIVED row, the database is on the allowlist, the row's
    record sha starts with the allowlist's record_sha12, the database is in the CLOSED ruled list (R100: when `ruled` is a set, the allowlist must be a subset of it), and (COORD 12-22, QC325 b46255cf0c0a) -- when `direct` is a set -- the database's INDEX record has a COUNT-DIRECT row (its
    record id or database id, 12 hex, is named in lanes/COUNT-DIRECT.tsv) unless the allowlist line carries `+direct`.  direct=None skips that test (the measurement queue)"""
    last = {}
    for f in rows:
        if f[0] and f[5] in ("PASS", "FAIL", "LANDING-FAIL", WAIVED):
            last[f[0]] = f
    out = []
    for odb, f in last.items():
        a = allow.get(odb)
        if f[5] != WAIVED or not a or not (f[1] or "").startswith(a[3]):
            continue
        if ruled is not None and odb not in ruled:
            continue
        if direct is not None and not a[4] and not ({(f[1] or "")[:12], odb[:12]} & direct):
            continue
        out.append(f)
    return out


def waived_rows(verdicts_path, allow_path=None, direct_path=None, ruled_path=None):
    """-> [row] of the WAIVED rows in force (waived_in_force) of the verdicts ledger, the allowlist, the COUNT-DIRECT ledger and the closed ruled list beside it"""
    d = os.path.dirname(str(verdicts_path))
    allow = load_waiver_allow(allow_path or os.path.join(d, os.path.basename(WAIVER_ALLOW)))
    return waived_in_force(_rows(verdicts_path), allow, direct_ids(direct_path or os.path.join(d, os.path.basename(DIRECT))),
                           load_waiver_ruled(ruled_path or os.path.join(d, os.path.basename(WAIVER_RULED))))


def load_waived(verdicts_path, allow_path=None, direct_path=None, ruled_path=None):
    """-> set of identities (odb sha, record sha, host:signoff_dir/) of the waived rows in force (see waived_rows)"""
    out = set()
    for f in waived_rows(verdicts_path, allow_path, direct_path, ruled_path):
        out.update(x for x in (f[0], f[1]) if x)
        if ":" in f[2]:
            out.add(f[2].rstrip("/") + "/")
    return out


def load_gate_passed(verdicts_path, allow_path=None, direct_path=None, ruled_path=None):
    """what the counter's GATE accepts: measured PASS identities plus the waived rows in force plus the deck-only FAIL rows (DECK_ONLY_RULES).  DRC proven and every measuring reader use load_passed instead"""
    return load_passed(verdicts_path) | load_waived(verdicts_path, allow_path, direct_path, ruled_path) | load_deck_only(verdicts_path)


# ECO-SHORT 12-05 (COORD decision): a HOLD row is written beside ONE copy of a record (host:dir/), and a scan copy of the same record
# elsewhere stayed counted (cbx_q10__cl89936551 9c80533da34d through an ot-jobs work dir).  Every HOLD row therefore also holds by the
# RECORD ID its text names ("record <hex>", 12+ digits, prefix match).  A hold for a defect of the GEOMETRY itself (a real route short,
# a shorted child core) additionally holds by the DATABASE hash it names ("ODB <hex>"): every record signing the same bytes carries the
# same metal.  Evidence holds (merged DRC not run, LEC, timing, PG census ...) never match by database hash: another record of the same
# database can bring the missing evidence (S81 gapped wing 7458e2d025a5: same ODB as held 2c87809913eb, with a passing merged DRC).
GEOMETRY_HOLDS = ("KNOWN-DEFECT[C-ROUTE-DRC-REAL]", "KNOWN-DEFECT[C-CHILD-CORE-SHORT]")


REPLACEMENT_MARK = re.compile(r"\b(replaced by|replacement|superseded by|supersedes|replaces|new record|successor)\b", re.I)


def held_text(reason):
    """COORD R36 (Codex) 12-10: a hold names what it holds in its own typed ids; an id after a replacement phrase ('replaced by record X') is the
    record that REPLACES the held one and must never be held with it (the dsdv_eng_rr_h0 case: both records were held for one run)"""
    reason = str(reason or "")
    m = REPLACEMENT_MARK.search(reason)
    return reason[:m.start()] if m else reason


def hold_ids(reason):
    """-> (record id prefixes, ODB sha prefixes) by which a HOLD row with this text holds, beside its host:dir/ key"""
    reason = held_text(reason)
    recs = set(re.findall(r"\brecord ([0-9a-f]{12,64})\b", reason))
    odbs = set(re.findall(r"\bODB (?:sha )?([0-9a-f]{12,64})\b", reason)) if reason.lstrip().startswith(GEOMETRY_HOLDS) else set()
    if reason.lstrip().startswith("KNOWN-DEFECT[C-MDRC-LOGIC-EMPTY]"):     # COUNT-INTEG 12-05: a re-sign inherits a database's PASS, so the
        odbs |= set(re.findall(r"\bdatabase ([0-9a-f]{12,64})\b", reason))  # hold on a FALSE pass is of the database too (ends the same way)
    return recs, odbs


def id_match(value, prefixes):
    value = str(value or "")
    return len(value) >= 12 and any(value.startswith(p) for p in prefixes)


def key_ids(key):
    """-> (record ids, ODB shas) named by an identity KEY itself: 'RECORD:<id>/' holds that record, 'db:<sha>/' that database, whatever the
    class of the hold (12-08: a db: row of an evidence class named its database only in the key, held nothing and stopped the count)"""
    kind, _, value = str(key or "").strip().partition(":")
    value = value.strip("/")
    if kind not in ("RECORD", "db") or len(value) < 12 or not set(value) <= set("0123456789abcdef"):
        return set(), set()
    return ({value}, set()) if kind == "RECORD" else (set(), {value})


def check_holds(dnc_path, known):
    """R22 12-08, fail closed: -> list of problems.  The hold file must be readable, and a hold keyed by identity (db: / RECORD:)
    must name an id that exists: a hold that matches nothing lets the record it meant count."""
    try:
        with open(dnc_path) as fh:
            lines = fh.read().split("\n")
    except (OSError, UnicodeError) as e:
        return ["hold file unreadable: %s" % e]
    bad = []
    for line in lines:
        f = line.split("\t")
        if line.startswith("#") or len(f) < 3 or f[1].strip() != "HOLD" or not f[0].startswith(("db:", "RECORD:")):
            continue
        recs, odbs = hold_ids(f[2])
        key_recs, key_odbs = key_ids(f[0])
        ids = recs | odbs | key_recs | key_odbs
        if not any(k.startswith(i) for i in ids if len(i) >= 12 for k in known):
            bad.append("hold matches nothing: %s" % f[0])
    return bad


def hold_identities(dnc_path, superseded=()):
    """-> (record id prefixes, ODB sha prefixes) of every HOLD row of the file (a C-MERGED-DRC hold whose key is superseded by a newer
    PASS holds nothing); an unreadable file holds nothing by identity"""
    import os
    recs, odbs = set(), set()
    try:
        with open(dnc_path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if line.startswith("#") or len(f) < 3 or f[1].strip() != "HOLD":
                    continue
                if "KNOWN-DEFECT[C-MERGED-DRC]" in line and f[0].strip().rstrip("/") + "/" in superseded:
                    continue
                if logic_released(f[2], os.path.join(os.path.dirname(str(dnc_path)), "MERGED-DRC.tsv")):
                    continue
                r, o = hold_ids(f[2])
                key_recs, key_odbs = key_ids(f[0])
                recs |= r | key_recs
                odbs |= o | key_odbs
    except (OSError, UnicodeError):
        return set(), set()
    return recs, odbs


# COUNT-INTEG 12-05 (COORD): a merged-DRC PASS is FALSE when a filled hard core leaves LOGIC cells empty (qfd_tile_nk_a0c with
# ot_qwen_tile_node / ot_qwen_tile_lsl_rawfault_m3 empty while the parent verdict listed no empty cell).  Such records are held
# by evidence rows of class LOGIC_EMPTY_HOLD naming "record <id>" (and optionally "database <odb>"); a hold of that class ends by
# itself once the LATEST decisive verdict of that record / database is a PASS the queue marked FILLED_MARK.  The row is never edited.
LOGIC_EMPTY_HOLD = "KNOWN-DEFECT[C-MDRC-LOGIC-EMPTY]"
FILLED_MARK = "nested_logic=filled"


def logic_released(reason, verdicts_path):
    import re
    reason = str(reason or "")
    if "KNOWN-DEFECT[C-MDRC-LOGIC-EMPTY]" not in reason:
        return False
    keys = re.findall(r"\b(?:record|database) ([0-9a-f]{12,64})\b", reason)
    last = None
    try:
        with open(verdicts_path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 6 and not line.startswith("#") and f[5] in ("PASS", "FAIL", "LANDING-FAIL") and any(
                        f[0].startswith(k) or f[1].startswith(k) for k in keys):
                    last = f
    except OSError:
        return False
    return bool(last) and last[5] == "PASS" and "nested_logic=filled" in "\t".join(last[6:])


def hold_key(where, die, element):
    """the COUNT-DO-NOT-COUNT key the queue writes for a FAIL (host:dir/, or INDEX:die/element/ for an export without a host dir)"""
    return (where.rstrip("/") if where and where != "-" else "INDEX:%s/%s" % (die, element)) + "/"


def superseded_holds(path):
    """-> set of hold keys whose every ODB now has a LATEST verdict PASS (a KNOWN-DEFECT[C-MERGED-DRC] HOLD on such a key no longer holds;
    the HOLD row itself is never edited)"""
    rows = _rows(path)
    latest = latest_verdicts(rows)
    by_key = {}
    for f in latest.values():
        by_key.setdefault(hold_key(f[2], f[3], f[4]), []).append("PASS" if deck_free(rows, f) else f[5])     # DECK-ONLY: a deck-only FAIL holds nothing
    return {k for k, v in by_key.items() if v and all(x == "PASS" for x in v)}


def index_held_by_key(dnc_path, verdicts_path):
    """-> {"INDEX:<die>/<element>/": {odb sha, record sha, ...}} of the records each such merged-DRC HOLD stops: the key names an
    export with no host directory, so it is resolved through the ledger to exactly those ODBs whose LATEST decisive verdict
    under that key is a measured FAIL (UNVERIFIABLE / ERROR / no row never hold; another build of the element with a PASS stays
    counted).  A hold file or ledger that cannot be read holds nothing: the count then reads as it did before these keys."""
    keys = set()
    try:
        with open(dnc_path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 3 and f[1].strip() == "HOLD" and f[0].startswith("INDEX:") and "KNOWN-DEFECT[C-MERGED-DRC]" in line:
                    keys.add(f[0].strip().rstrip("/") + "/")
    except (OSError, UnicodeError):
        return {}
    if not keys:
        return {}
    try:
        rows = _rows(verdicts_path)             # a missing / unreadable ledger reads as no rows
    except UnicodeError:
        return {}
    out = {k: set() for k in keys}
    for odb, f in latest_verdicts(rows).items():
        k = hold_key(f[2], f[3], f[4])
        if f[5] in ("FAIL", "LANDING-FAIL") and k in out and not deck_free(rows, f):      # DECK-MARK 12-15: a landing short / open is measured too; DECK-ONLY: a deck-only FAIL holds nothing
            out[k] |= {odb} | {r[1] for r in rows if r[0] == odb and r[1]}
    return out


def index_held(dnc_path, verdicts_path):
    return set().union(*index_held_by_key(dnc_path, verdicts_path).values())


def record_db_sha(record, record_id="", sidecar=None):
    """COUNT-INTEG 12-05 (COORD): the sha256 of the routed database a sign-off record judged, so a RE-SIGN record inherits that
    database's merged-DRC FAIL / geometry hold.  qkd_ahub 2b8090627b37 re-signed a merged-DRC-failed database and carried no hash.
    From the record itself (inputs, route binding, short scan), else from lanes/RECORD-DB.tsv (record id <tab> database sha) for
    records signed before the field existed.  Disagreeing hashes -> None (nothing is guessed)."""
    got = set()
    if isinstance(record, dict):
        checks = record.get("checks") if isinstance(record.get("checks"), dict) else {}
        route = record.get("route") if isinstance(record.get("route"), dict) else {}
        for box in (record.get("inputs"), checks.get("drc"), checks.get("short_scan"), route.get("binding")):
            v = box.get("odb_sha256") if isinstance(box, dict) else None
            if isinstance(v, str) and len(v) == 64:
                got.add(v)
        own = record.get("inputs") if isinstance(record.get("inputs"), dict) else {}
        if isinstance(own.get("odb_sha256"), str) and len(own["odb_sha256"]) == 64:
            return own["odb_sha256"]
    if len(got) == 1:
        return got.pop()
    if sidecar and record_id:
        return sidecar.get(record_id) or sidecar.get(record_id[:12])
    return None


def load_record_dbs(path):
    """lanes/RECORD-DB.tsv -> {record id or its 12-digit prefix: database sha256}"""
    out = {}
    try:
        with open(path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 2 and not line.startswith("#") and len(f[0]) >= 12 and len(f[1]) == 64:
                    out[f[0]] = f[1]
    except OSError:
        pass
    return out


def passed(identities, done):
    return any(i and i in done for i in identities)


assert re.match(GENERATED, "ot_sram_1r1w_32x64_m1")
