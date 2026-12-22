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


def drc_mark(truths, osha):
    bound = [t for t in truths or [] if isinstance(t, dict) and isinstance(osha, str) and t.get("odb_sha256") == osha and not t.get("error")
             and _int(t.get("real_candidates")) is not None and t["real_candidates"] >= 0]
    # LOAD-BOX 12-22: a record made with the load-box rule (drc_truth OT_DRC_TRUTH_LOAD_BOX=1: keys load_box / class_l) is not a measured
    # record here until the owner has ruled on that rule; it never makes a unit signed, whatever its real count says.
    ruled = [t for t in bound if "load_box" not in t and "class_l" not in t]
    if not ruled:
        return "DRC-NOT-RUN (record made with the load-box rule, not ruled by the owner)" if bound else "DRC-NOT-RUN"
    bound = ruled
    worst = max(t["real_candidates"] for t in bound)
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


def gate(u, osha, die, final_v_sha=None):
    """u: evidence dict (drc_truth list, netlist dict, counted, tier) -> None (signed export allowed / not subject) or the mark text"""
    if die not in GATE_DIES or u.get("counted") or u.get("tier") == "ROUTED":
        return None
    marks = [m for m in (drc_mark(u.get("drc_truth"), osha), netlist_mark(u.get("netlist"), final_v_sha)) if m]
    return ", ".join(marks) or None
