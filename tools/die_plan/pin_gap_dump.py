"""pin_gap_dump.py: dump every block pin (BTerm) box of a routed database for pin_gap_scan.py.

Run (orfs image):  ODB=<in.odb> OUT=<pins.tsv> openroad -python -no_init -exit pin_gap_dump.py     (the database is only read)

Output: line 1 "#DBU<TAB>dbu_per_um", then one row per pin box:
    layer<TAB>BTERM_name<TAB>x0<TAB>y0<TAB>x1<TAB>y1<TAB>sigtype<TAB>NETname
Column 2 is the BTerm name, which stays the port name; the flow renames nets, so the net goes to column 8 (pin_gap_scan.py
skips same-net pairs by column 8 and never uses a net name to hide a pair of different nets).
"""
import os


def dump_rows(blk):
    """[(layer, bterm name, x0, y0, x1, y1, sigtype, net name)] of every BPin box of the block"""
    rows = []
    for bt in blk.getBTerms():
        net = bt.getNet()
        nn = net.getName() if net else bt.getName()
        for bp in bt.getBPins():
            for b in bp.getBoxes():
                rows.append((b.getTechLayer().getName(), bt.getName(), b.xMin(), b.yMin(), b.xMax(), b.yMax(), str(bt.getSigType()), nn))
    return rows


def write_dump(path, dbu, rows):
    with open(path, "w") as f:
        f.write("#DBU\t%d\n" % dbu)
        for r in rows:
            f.write("%s\t%s\t%d\t%d\t%d\t%d\t%s\t%s\n" % r)


def main():
    import odb
    db = odb.dbDatabase.create()
    odb.read_db(db, os.environ["ODB"])
    blk = db.getChip().getBlock()
    write_dump(os.environ["OUT"], blk.getDbUnitsPerMicron(), dump_rows(blk))
    print("PINDUMP ok")


if __name__ == "__main__":
    main()
