"""Pure ROUTED predicate shared by standalone stage 1 and the export probe.

Fresh die measurements need current evidence. Only historical export can use
the explicitly grandfathered kv3_sys_c decision. Keep the function standalone
because auto_export embeds its source in the isolated host probe.
"""


def routed_tier_check(rec, receipt_ok=False, *, fresh_die=False):
    """TIER-ROUTED 12-06 (OWNER, narrowest path; OWNER tier ruling 12-06 b: router DRC ANY, 0 included, independent of timing): True when a record that is NOT a clean sign-off (router DRC count from 5_2_route.json, any value >= 0) still meets
    tier ROUTED: all-layer short scan of its own database = 0, macros powered (pg_connectivity / pg evidence), database hash bound (64 hex in
    the short-scan report, equal to inputs.odb_sha256 when the record carries one).  Such a record is exported with tier ROUTED and its DRC
    count, never as signed off (the counter's gates are untouched: the record's verdict stays NOT SIGNED and the INDEX source carries no
    R-MINIMAL).  The same text runs on the build hosts (embedded in PROBE), so no percent formatting here."""
    ch = rec.get("checks") or {}
    def d(x):
        return x if isinstance(x, dict) else {}
    drc = d(ch.get("drc"))
    n = drc.get("count")
    ss = d(ch.get("short_scan")) or d(rec.get("short_scan"))
    # OWNER 12-12 (receipt rule): receipt_ok takes a router receipt bound to the same database bytes (route_binding BOUND-RECEIPT: an ECO router report whose
    # drt.rpt is empty; the count is the receipt's) instead of a 5_2_route.json count.  The export calls it with receipt_ok=True: TIER-ROUTED only, never signed;
    # the short scan on that sha, PG and the macro landing result must still pass (below).  A DRC mark is not cleared by it.
    bound_receipt = receipt_ok and drc.get("binding") == "BOUND-RECEIPT" and drc.get("odb_sha256") == ss.get("odb_sha256") and isinstance(drc.get("odb_sha256"), str)
    if not isinstance(n, (int, float)) or isinstance(n, bool) or n < 0 or not ("5_2_route" in str(drc.get("source") or "") or bound_receipt):
        return False
    if d(ch.get("m9_reservation")).get("verdict") == "FAIL":      # M9-RESERVE 12-07: an M9 route without the die reservation is never exported
        return False
    if d(ch.get("route_layer")).get("verdict") == "FAIL":         # ROUTE-LAYER 12-07: routed above the kit ceiling, never exported
        return False
    ss = d(ch.get("short_scan")) or d(rec.get("short_scan"))
    h = ss.get("odb_sha256")
    ok_hex = lambda x: isinstance(x, str) and len(x) == 64 and all(c in "0123456789abcdef" for c in x)
    if ss.get("verdict") != "PASS" or ss.get("shorts") != 0 or not ok_hex(h):
        return False
    own = d(rec.get("inputs")).get("odb_sha256")
    if own is not None and own != h:
        return False
    pgc, pg = d(rec.get("pg_connectivity")) or d(ch.get("pg_connectivity")), d(ch.get("pg"))
    # R24 INGEST 12-08: a database with hard macros whose record never looked where its wires land on macro pins (written by a kit's
    # older sign-off copy) is not exported; stage1_backfill re-runs it with the current tool
    # stage 2 keeps only a summary under checks.short_scan; the macro pin landing result sits in the top-level short_scan
    land = ss.get("macro_pin_landing") if ss.get("macro_pin_landing") is not None else d(rec.get("short_scan")).get("macro_pin_landing")
    if pgc.get("macros") and land is None:
        return False
    # a PRESENT landing result that is itself failing (open connections on abstract metal, listed suspects, or unreadable) is never routed
    if land is not None and not (isinstance(land, dict) and land.get("open_on_suspect") == 0 and not land.get("first")):
        return False
    if pgc:
        # A new raw die measurement must be proved on its own. In particular a
        # contradictory legacy rail finding must not authorize a die verdict.
        if pgc.get("verdict") == "PASS-WITH-DIE-OBLIGATION" and pgc.get("finding_verdict") not in (None, pgc["verdict"]):
            return False
        ob = d(pgc.get("block_rail_obligation"))      # TOOL-DIEPG 12-06 die mode (as explorer record_meta)
        rail = (pgc.get("verdict") != "FAIL" and "PASS-WITH-BLOCK-RAIL-OBLIGATION" in (pgc.get("verdict"), pgc.get("finding_verdict"))
                and bool(ob.get("accepted")) and ob.get("rejected") == 0)
        # PER-RECORD RULING (COORD 12-07, kv3_sys_c): this one database's die obligation is proven by DIE-S81-KV on the gP1c die
        # (lanes/evidence/DIE-S81-KV/kv3_sys_c, 92/92 boxes TIED; only the kit's older plan sha differed).  Not a general rule.
        # PG-SUPPLY-JOIN 12-18: in general a PASS-WITH-DIE-OBLIGATION verdict counts when it carries the die evidence it was accepted
        # with (pg_connectivity.apply_obligation embeds die_obligation_evidence = dict(file, sha256, content) only on acceptance), bound to
        # THIS database: the PG result's odb_sha256 is the short-scan sha, and evidence content that names a database names this one.
        evid = d(pgc.get("die_obligation_evidence"))
        body = d(evid.get("content"))
        bound = (ok_hex(evid.get("sha256")) and body.get("schema") == "opentallas.pg_die_obligation.v1" and bool(body.get("die_plan_sha256"))
                 and ok_hex(pgc.get("odb_sha256")) and pgc.get("odb_sha256") == h
                 and all(body.get(k) in (None, h) for k in ("odb_sha256", "record_odb_sha256")))
        ruled = pgc.get("verdict") == "PASS-WITH-DIE-OBLIGATION" and (
            bound or h in ("f948c5ee885352a71d6d667bcb92ba2effbe66c2516a4bf97420974536ddfb5a",))
        if fresh_die and not (pgc.get("verdict") == "PASS-WITH-DIE-OBLIGATION" and bound):
            return False
        if not (pgc.get("verdict") == "PASS" or rail or ruled) or pgc.get("macros_without_supply_pin") or pgc.get("open_macro_supply_iterms"):
            return False
    elif fresh_die or not (pg and pg.get("verdict") == "PASS" and not pg.get("open_terms")):
        return False
    return True
