#!/usr/bin/env python3
"""seam_trim_odb: DEF -> ODB step of a merged_seam_trim ECO that cannot silently lose power connectivity (COL-TILES 12-06).

merged_seam_trim.py edits the DEF of a routed 5_2_route.odb.  Reading that DEF back drops (measured on the ETILE rebuild, 5_2_route.odb with 32,000 instances) the block's
GLOBAL-CONNECT RULES (2 in the original, 0 after read_def): the cells the flow adds afterwards (fill, 6_1_fill: 231,091 instances at 6_final) were then not connected
to VDD/VSS and signoff pg_connectivity failed with 398,182 open std-cell supply terminals (first FILLER_0_2/VDD).  This step builds the trimmed ODB from the
trimmed DEF AND the original ODB: it restores block properties, the global-connect rules and every supply iterm the original had connected, then compares rule
count and supply-connected iterm count of the result with the original and exits 3 when either differs.
  openroad -python seam_trim_odb.py ORIG.odb TRIMMED_DEF_READ.odb OUT.odb [REPORT.json]
(TRIMMED_DEF_READ.odb = the DEF read back with read_lef/read_def/write_db, as before).  Pure helper: check_supply(before, after)."""
import json
import sys


def check_supply(before, after):
    """before/after = {'supply_iterms': n connected supply iterms, 'instances': n}; -> error text or None"""
    if after.get('rules', 0) != before.get('rules', 0):
        return ('GLOBAL-CONNECT RULES LOST by the DEF round trip: %d before, %d after (cells added later stay unconnected to VDD/VSS)'
                % (before.get('rules', 0), after.get('rules', 0)))
    if after['supply_iterms'] != before['supply_iterms']:
        return ('SUPPLY CONNECTIVITY LOST by the DEF round trip: supply-connected iterms %d before, %d after (%d open); instances %d -> %d'
                % (before['supply_iterms'], after['supply_iterms'], before['supply_iterms'] - after['supply_iterms'],
                   before['instances'], after['instances']))
    return None


def census(block):
    n = 0
    for inst in block.getInsts():
        for it in inst.getITerms():
            if it.getSigType() in ('POWER', 'GROUND') and it.getNet() is not None:
                n += 1
    return {'supply_iterms': n, 'instances': len(block.getInsts()), 'rules': len(block.getGlobalConnects())}


def main(argv):
    import odb
    orig, trimmed, out = argv[1:4]
    rep_path = argv[4] if len(argv) > 4 else out + '.supply.json'
    o = odb.dbDatabase.create(); odb.read_db(o, orig); ob = o.getChip().getBlock()
    t = odb.dbDatabase.create(); odb.read_db(t, trimmed); tb = t.getChip().getBlock()
    before, raw = census(ob), census(tb)
    for p in odb.dbProperty.getProperties(ob):          # block properties (grt_use_cugr, limit_sizing_*, bus_msb_first ...)
        n = p.getName()
        for fn in (odb.dbStringProperty, odb.dbDoubleProperty, odb.dbIntProperty, odb.dbBoolProperty):
            q = fn.find(ob, n)
            if q is not None:
                if fn.find(tb, n) is None:
                    fn.create(tb, n, q.getValue())
                break
    rules = 0
    if len(tb.getGlobalConnects()) == 0:
        for g in ob.getGlobalConnects():
            net = tb.findNet(g.getNet().getName())
            if net is not None:
                odb.dbGlobalConnect.create(net, g.getRegion(), g.getInstPattern(), g.getPinPattern()); rules += 1
    fixed = 0
    for inst in ob.getInsts():
        ti = tb.findInst(inst.getName())
        if ti is None:
            continue
        for it in inst.getITerms():
            if it.getSigType() in ('POWER', 'GROUND') and it.getNet() is not None:
                tit = ti.findITerm(it.getMTerm().getName()); tn = tb.findNet(it.getNet().getName())
                if tit is not None and tn is not None and tit.getNet() is None:
                    tit.connect(tn); fixed += 1
    after = census(tb)
    err = check_supply(before, after)
    rep = dict(schema='opentallas.seam_trim_odb.v1', before=before, after_roundtrip=raw, after=after, global_connect_rules_restored=rules,
               supply_iterms_reconnected=fixed, error=err)
    json.dump(rep, open(rep_path, 'w'), indent=1)
    print('SEAM_TRIM_ODB', rep)
    if err:
        print('ERROR', err, file=sys.stderr)
        return 3
    odb.write_db(t, out)
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
