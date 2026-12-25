import pya

def tech_layout_options(tech_file):
    tech = pya.Technology()
    tech.load(tech_file)
    return tech.load_layout_options

def read_def(def_file, tech_file):
    ly = pya.Layout()
    ly.read(def_file, tech_layout_options(tech_file))
    return ly

def top_cell(ly, name):
    c = ly.cell(name)
    if c is None:
        tops = list(ly.top_cells())
        if len(tops) != 1:
            raise RuntimeError("cannot find top cell %r (tops: %s)" % (name, [t.name for t in tops]))
        c = tops[0]
    return c

SHORT_GROW_DBU = 1

def short_overlap(par, core, pins):
    """Regions (merged): parent shapes grown by SHORT_GROW_DBU that touch or overlap core metal, minus the core's own pin-purpose landing."""
    return (par.merged().sized(SHORT_GROW_DBU) & core.merged()) - pins.merged().sized(SHORT_GROW_DBU)

PIN_DATATYPE = 251

def pins_to_drawing(ly):
    """BTerm pin shapes are real metal: copy every <layer>/251 shape into <layer>/0 so the DRC deck sees the pin metal (without
    it a parent wire ending inside a core pin looks like a line end 29 nm from the core's via stub: M7.S.2 false errors)"""
    n = 0
    for li in list(ly.layer_indexes()):
        info = ly.get_info(li)
        if info.datatype != PIN_DATATYPE:
            continue
        dst = ly.layer(info.layer, 0)
        for c in ly.each_cell():
            for sh in c.shapes(li).each():
                if sh.is_box() or sh.is_polygon() or sh.is_path():
                    c.shapes(dst).insert(sh)
                    n += 1
    return n
