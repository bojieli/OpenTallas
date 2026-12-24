"""export_gate: the OWNER 12-11 rule for exporting a NEW HEAD / QC unit as SIGNED (EXPORT-GATE, review R46-04/06).

A NEW HEAD (s81_head) or QC (qwen_compute) unit counts as signed only with
  (1) a fresh drc_truth record bound to the exported database sha (odb_sha256 == that sha), measured (no error), real_candidates == 0;
  (2) no recorded netlist identity that differs from the exported database: a LEC proof of another 6_final.v sha (when no recorded proof
      matches), or a recorded instance count (kit_min_selfcheck netlist section) that differs from the cell count of the record.
      No recorded identity at all is NOT a mismatch (equivalence PENDING is not a problem, OWNER 12-10).
Otherwise the unit is exported as TIER-ROUTED with the marks DRC-FAIL real N / DRC-NOT-RUN / NETLIST-MISMATCH ..., never as signed.
Pure functions, no file access; no environment opt-out.  Shared by tools/autopilot/auto_export.py (hub drain) and signoff.py (exit code)."""

GATE_DIES = ("s81_head", "qwen_compute")


def _int(x):
    return x if isinstance(x, int) and not isinstance(x, bool) else None


def drc_mark(truths, osha, waived=None):
    bound = [t for t in truths or [] if isinstance(t, dict) and isinstance(osha, str) and t.get("odb_sha256") == osha and not t.get("error")
             and _int(t.get("real_candidates")) is not None and t["real_candidates"] >= 0]
    # LOAD-BOX 12-22: a record made with the load-box rule (drc_truth OT_DRC_TRUTH_LOAD_BOX=1: keys load_box / class_l) is not a measured
    # record here until the owner has ruled on that rule; it never makes a unit signed, whatever its real count says.
    ruled = [t for t in bound if "load_box" not in t and "class_l" not in t]
    if not ruled:
        return "DRC-NOT-RUN (record made with the load-box rule, not ruled by the owner)" if bound else "DRC-NOT-RUN"
    bound = ruled
    worst = max(t["real_candidates"] for t in bound)
    # COORD 12-23: real candidates pass ONLY when the owner's window-edge dismissal row for exactly this database sha (tally_marks._edge_waive, the one check; the
    # caller hands its result in as {sha: markers dismissed}) covers EXACTLY them (== real_candidates: a row for more or fewer markers is another database state).  No row, or a row for fewer markers: it stays FAIL.  Never loosened here.
    if worst and isinstance(waived, dict) and isinstance(waived.get(osha), int) and waived[osha] == worst:
        return None
    return "DRC-FAIL real %d" % worst if worst else None


def netlist_mark(netlist, final_v_sha):
    """netlist: dict(lec_shas=[netlist sha of every recorded LEC proof], counts=[dict(instances_in_odb, recorded_cells)]) -> mark or None"""
    nl = netlist if isinstance(netlist, dict) else {}
    lec = [s for s in nl.get("lec_shas") or [] if isinstance(s, str)]
    if lec and isinstance(final_v_sha, str) and final_v_sha not in lec:
        return "NETLIST-MISMATCH recorded LEC proof is of another 6_final.v (%s)" % lec[0][:12]
    for c in nl.get("counts") or []:
        a, b = _int(c.get("instances_in_odb")), _int(c.get("recorded_cells"))
        if a is not None and b is not None and a != b:
            return "NETLIST-MISMATCH %d instances in the database, %d recorded" % (a, b)
    return None


def gate(u, osha, die, final_v_sha=None, waived=None):
    """u: evidence dict (drc_truth list, netlist dict, counted, tier) -> None (signed export allowed / not subject) or the mark text"""
    if die not in GATE_DIES or u.get("counted") or u.get("tier") == "ROUTED":
        return None
    marks = [m for m in (drc_mark(u.get("drc_truth"), osha, waived), netlist_mark(u.get("netlist"), final_v_sha)) if m]
    return ", ".join(marks) or None


# ---- NOT-REAL masters (S81 START placeholders, tools/die_plan/start_clk_anchor.py) ------------------------------------------------------------
# A database that holds a master named OT_NOTREAL_* contains stand-ins for cells that do not exist yet: it is never exported as counted and never
# signed, in ANY die and tier (the gate above is for two dies and exempts tier ROUTED; this one has no exemption and no environment opt-out).
# The test is on the database's own bytes (the master names are strings in an ODB / DEF / LEF / verilog / GDS), not on a manifest.
import re as _re

NOTREAL_PREFIX = b"OT_NOTREAL_"
_NOTREAL_NAME = _re.compile(rb"OT_NOTREAL_[A-Za-z0-9_]*")
NOTREAL_CARRY = 160          # bytes kept between chunks: longer than any master name


# NOTREAL-TARBALL 12-24 (COORD): a kit tarball (stage1/stage2_kit.tar.gz) carries the kit's TOOL SOURCE, and signoff.py / export_gate.py there hold the
# literal text rb"OT_NOTREAL_[A-Za-z0-9_]*" -- the bare prefix, not a master.  NOTREAL-SOURCE-SCAN 12-24 (COORD, follow-up of #1029): a member that is tool
# source or documentation is scanned like any other member, and the ONLY match ignored there is the bare prefix OT_NOTREAL_ with no name character after
# it, so a real placeholder name (OT_NOTREAL_<name>) can not hide in a .py / .sh / .tcl / .mk / .md / .txt member.  Every other member (netlist .v/.sv,
# .def, .lef, .lib, db, json, unknown types) counts the bare prefix too (fail closed).  Member NAMES are always scanned.  auto_export.PROBE carries an
# inline copy of the rules below (it runs standalone on the hosts): test_auto_export_notreal_1222.py pins the copy to this module.
NOTREAL_SOURCE_SUFFIXES = (".py", ".pyc", ".sh", ".bash", ".tcl", ".md", ".rst", ".txt", ".html", ".htm", ".mk")
NOTREAL_SOURCE_NAMES = ("Makefile", "makefile")


def notreal_member_is_source(name):
    """True for a tarball member that is tool source / documentation (its text is not a database); matched on the member's own file name"""
    base = str(name).rsplit("/", 1)[-1]
    return base.endswith(NOTREAL_SOURCE_SUFFIXES) or base in NOTREAL_SOURCE_NAMES


def notreal_reduce(found):
    """sorted master names of a set of matches.  A name that is a prefix of another found name is folded into the longer one (a name cut by a chunk edge,
    or the bare prefix OT_NOTREAL_ -- the regex text itself -- beside a real master): the longest spelling is kept, so the bare prefix never hides a real
    name.  A bare prefix alone is still returned: a master spelled exactly OT_NOTREAL_ is a placeholder by the prefix rule (fail closed)."""
    found = set(found)
    return sorted(n for n in found if not any(m != n and m.startswith(n) for m in found))


def _notreal_stream(fh, found, chunk, ignore_bare=False):
    """add the OT_NOTREAL_* names in a byte stream to found; ignore_bare (tool-source members): drop a match that is exactly the bare prefix.  A name cut by
    a chunk edge shows complete in the next window (the carry), so a bare hit at the edge can only be the bare prefix or a shorter spelling of a longer hit"""
    tail = b""
    for b in iter(lambda: fh.read(chunk), b""):
        w = tail + b
        found.update(m.group(0).decode() for m in _NOTREAL_NAME.finditer(w) if not (ignore_bare and m.group(0) == NOTREAL_PREFIX))
        tail = w[-NOTREAL_CARRY:]


def notreal_scan_file(path, chunk=1 << 22):
    """sorted OT_NOTREAL_* master names found anywhere in the file's bytes (streamed; a name cut by a chunk edge is found in the next window).
    A .tar.gz / .tgz is read as a stream too: member names, and the bytes of every member; in a tool-source member (notreal_member_is_source)
    only the bare prefix OT_NOTREAL_ is ignored, a real name there refuses; an unreadable tarball adds the pseudo-name UNSCANNED:tar-unreadable (fail closed)."""
    found = set()
    with open(path, "rb") as fh:
        _notreal_stream(fh, found, chunk)
    if str(path).endswith((".tar.gz", ".tgz")):
        import tarfile
        try:
            with tarfile.open(path, "r|gz") as tf:
                for m in tf:
                    found.update(x.group(0).decode() for x in _NOTREAL_NAME.finditer(m.name.encode()))
                    if not m.isfile():
                        continue
                    ef = tf.extractfile(m)
                    if ef is not None:
                        _notreal_stream(ef, found, chunk, ignore_bare=notreal_member_is_source(m.name))
        except Exception:
            found.add("UNSCANNED:tar-unreadable")
    return notreal_reduce(found)


def notreal_mark(masters):
    """masters: names found in the exported files (list), or None = not scanned -> mark text or None"""
    if masters is None:
        return "NOTREAL-NOT-SCANNED the database was not scanned for OT_NOTREAL_ masters"
    return "NOTREAL-MASTER %s: placeholder cells, not a countable database" % ",".join(sorted(masters)[:4]) if masters else None


# ---- STA_CA for WHOLE-DIE sign-off records (DIE-HEAD 12-22, COORD): the landed timing of the clock crossings must have a PASS verdict ----------
# The switch is this tuple, in source (no environment opt-out): OFF while empty.  Add a die only after it has had a PASS once
# (tools/die_plan/die_chain_ca.sh writes sta_ca.verdict.json).  Applies to the HEAD / QC DIE sign-off record only, never to unit exports:
# gate() above is unchanged and knows nothing of it.
STA_CA_REQUIRED_DIES = ()


def sta_ca_mark(verdict, die, plan_sha=None, tree_sha=None, bind_sha=None, required=None):
    """verdict: the parsed sta_ca.verdict.json of this die's chain (or None) -> None (not required / PASS for these inputs) or the mark text.
    A PASS counts only for the plan / tree / bind it was made for: a given sha that differs from the one in the verdict is STALE."""
    if die not in (STA_CA_REQUIRED_DIES if required is None else required):
        return None
    if not isinstance(verdict, dict) or verdict.get("schema") != "ot_sta_ca_verdict/1":
        return "STA_CA-NOT-PROVEN no verdict file"
    v = verdict.get("verdict")
    if v == "PASS_CONTRACT":     # STA_CA returned 0 but some core or type was timed on its contract, not a real view: proves less, never a die sign-off
        return "STA_CA-PASS-CONTRACT (%s)" % str(verdict.get("reason"))[:120]
    if v != "PASS":
        return "STA_CA-%s (%s)" % ("FAIL" if v == "FAIL" else "NOT-PROVEN", str(verdict.get("reason"))[:120])
    sh = verdict.get("sha256") or {}
    for name, given in (("plan", plan_sha), ("tree", tree_sha), ("bind", bind_sha)):
        if given is not None and sh.get(name) != given:
            return "STA_CA-STALE the PASS is for another %s (%s)" % (name, str(sh.get(name))[:12])
    return None


def die_gate(u, osha, die, final_v_sha=None, sta_ca=None, plan_sha=None, tree_sha=None, bind_sha=None, required=None):
    """gate() plus the STA_CA mark: for the WHOLE-DIE sign-off record only"""
    marks = [m for m in (gate(u, osha, die, final_v_sha), sta_ca_mark(sta_ca, die, plan_sha, tree_sha, bind_sha, required)) if m]
    return ", ".join(marks) or None
