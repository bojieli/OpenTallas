"""OWNER 11-30: a block that contains macros counts as signed off only after the full merged-layout (merged-GDS) DRC PASSes.

Which records: hard-core macros (our own hardened blocks; generated SRAM/ROM models and hard-IP PHY abstracts have no layout to
merge, so there is nothing to check).  Records signed off before SINCE stay counted until they have a verdict; records with a
real violation are held by mark-only KNOWN-DEFECT rows in lanes/COUNT-DO-NOT-COUNT.tsv.  Records signed off from SINCE on count
only with a PASS row in lanes/MERGED-DRC.tsv (tools/autopilot/merged_drc_queue.py writes it):

  odb_sha <tab> record_sha <tab> host:signoff_dir <tab> die <tab> element <tab> PASS|FAIL|UNVERIFIABLE|ERROR <tab> detail <tab> date

Pure functions without imports from the checkout: the counter's remote record scan embeds them as source (REMOTE_PY).
"""
import re

GENERATED = r"^(ot_sram_|ot_rom_4096|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g)"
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
    generated = r"^(ot_sram_|ot_rom_4096|ctl_sram_|d2d_sram_|ot_rf_|fakeram|qkd_hbm3e_phy|ot_qfd_serdes_112g)"
    return sorted(n for n in names if not re.match(generated, n))


def mgd_needed(record, since="2026-11-30T09:30:00"):
    """True when this record counts only with a merged-DRC PASS"""
    from datetime import datetime, timezone
    # GATE-HOLES 12-05 (COORD): a record that itself says its merged-layout DRC is open or failed binds a hard-core view and
    # never counts without a PASS row, whatever its date
    checks = (record or {}).get("checks") if isinstance(record, dict) else None
    own = (checks or {}).get("merged_gds_drc") if isinstance(checks, dict) else None
    if isinstance(own, dict) and own.get("verdict") in ("NOT RUN", "FAIL", "ERROR", "UNVERIFIABLE", "PENDING"):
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
    return generated >= cutoff and bool(mgd_hard_macros(record))


def load_failed(path):
    """-> set of ODB shas with a FAIL row: every record of such a routed database is a known defect, whatever directory it sits in"""
    out = set()
    try:
        with open(path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 6 and not line.startswith("#") and f[5] == "FAIL" and f[0]:
                    out.add(f[0])
    except OSError:
        pass
    return out


def load_passed(path):
    """-> set of identities (odb sha, record sha, host:signoff_dir/) with a PASS and no later FAIL of the same ODB"""
    rows = []
    try:
        with open(path) as fh:
            for line in fh:
                f = line.rstrip("\n").split("\t")
                if len(f) >= 6 and not line.startswith("#"):
                    rows.append(f)
    except OSError:
        return set()
    failed = {f[0] for f in rows if f[5] == "FAIL" and f[0]}
    out = set()
    for f in rows:
        if f[5] == "PASS" and f[0] not in failed:
            out.update(x for x in (f[0], f[1]) if x)
            if ":" in f[2]:
                out.add(f[2].rstrip("/") + "/")
    return out


def passed(identities, done):
    return any(i and i in done for i in identities)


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
                if len(f) >= 6 and not line.startswith("#") and f[5] in ("PASS", "FAIL") and any(
                        f[0].startswith(k) or f[1].startswith(k) for k in keys):
                    last = f
    except OSError:
        return False
    return bool(last) and last[5] == "PASS" and "nested_logic=filled" in "\t".join(last[6:])


assert re.match(GENERATED, "ot_sram_1r1w_32x64_m1")
