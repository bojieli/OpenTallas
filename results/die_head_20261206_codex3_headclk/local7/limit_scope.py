"""Generate the short R/H routing scope and its independent RCX/STA test."""
from pathlib import Path

from_full = Path('cut_full.py').read_text()
start = from_full.index('targets = ')
end = from_full.index('db = odb.dbDatabase.create()', start)
cut = from_full[:start] + """entry_cell = 'b284'
targets = [tap for tap in tree['taps'] if tap['part'] in {'lep0N', 'lep0N_h'}]
assert len(targets) == 220
""" + from_full[end:]
cut = cut.replace("        if cell not in parents:\n            assert cell == 'b0'\n            break",
                  "        if cell == entry_cell:\n            break\n        if cell not in parents:\n            raise ValueError(f'target {tap[\"port\"]} has no path through {entry_cell}')")
cut = cut.replace('names = {root.getNet().getName()}', 'names = set()')
at = '# Restore real lower-layer tracks before clipping tracks to the coordinate window.'
assert cut.count(at) == 1
cut = cut.replace(at, '''# The source stem is part of the local fixture. The 220 target tap shapes are unchanged.
entry = block.findInst(f'ck_{entry_cell}').findITerm('A')
entry_net = entry.getNet()
old_root = block.findBTerm('root')
if old_root is not None:
    odb.dbBTerm.destroy(old_root)
box = entry.getBBox()
center_x = (box.xMin() + box.xMax()) // 2
center_y = (box.yMin() + box.yMax()) // 2
x = 9 + round((center_x + 216 - 9) / 36) * 36
m2 = db.getTech().findLayer('M2')
m3 = db.getTech().findLayer('M3')
root_port = odb.dbBTerm_create(entry_net, 'root')
root_port.setIoType('INPUT')
root_port.setSigType('CLOCK')
root_pin = odb.dbBPin_create(root_port)
root_pin.setPlacementStatus('FIRM')
odb.dbBox_create(root_pin, m3, x - 9, center_y - 63, x + 9, center_y + 63)
for guide in list(entry_net.getGuides()):
    odb.dbGuide.destroy(guide)
rect = odb.Rect(center_x - 540, center_y - 540, x + 540, center_y + 540)
for layer in (m2, m3):
    odb.dbGuide_create(entry_net, layer, layer, rect, False)
''' + at)
cut = cut.replace("'root': 'ck_b0'", "'root': f'ck_{entry_cell}'")
Path('cut_local.py').write_text(cut)

export = Path('export_region.py').read_text()
export = export.replace("{'lep0N', 'lep0N_h', 'lep0N_w'}", "{'lep0N', 'lep0N_h'}")
export = export.replace("core = set()", "entry = 'b284'\ncore = set()\nfull['node_buf']['0'] = entry")
export = export.replace("if cell not in parents:\n            break", "if cell == entry:\n            break")
export = export.replace('if cell in core}', 'if cell in core and cell != entry}')
export = export.replace("!= 311:", "!= 220:").replace("expected 311 regional taps", "expected 220 local taps")
export = export.replace("OpenSTA {corner}, full clock path to the original die root)",
                        "OpenSTA {corner}, local stimulus at ck_b284/A)")
Path('export_local.py').write_text(export)

extract = Path('../out/extract.tcl').read_text()
driver = 'set_driving_cell -lib_cell BUFx24_ASAP7_75t_R -pin Y [get_ports root]'
assert extract.count(driver) == 1
extract = extract.replace(driver, 'set_input_transition $::env(START_SLEW_PS) [get_ports root]')
write_spef = 'write_spef /out/combo_$::env(CORNER).spef\n'
assert extract.count(write_spef) == 1
archive_spef = ('file copy -force /out/combo_$::env(CORNER).spef '
                '/out/combo_$::env(CORNER)-$::env(START_SLEW_PS).spef\n')
Path('extract_local.tcl').write_text(extract.replace(write_spef, write_spef + archive_spef))
