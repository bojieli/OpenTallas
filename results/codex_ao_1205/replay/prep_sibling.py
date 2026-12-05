from pathlib import Path
import sys
case=Path('siblings')/sys.argv[1]
base=Path('stitch.py').read_text().replace('parent=kit/"slw_su_l0__cl1a1c1f8f"',f'parent=Path({str(case)!r})')
base=base.replace('"stitch",die_spef','parent/"stitch",die_spef').replace('Path("stitch.json")','(parent/"stitch.json")').replace('Path(f"flat_{corner}.tcl")','(parent/f"flat_{corner}.tcl")')
base=base.replace('_{corner}_*.lib.gz ../','_{corner}_nldm_211120.lib.gz ../')
base=base.replace('f\'read_sdc {parent}/constraint.sdc\'','f\'read_sdc {parent}/6_final.sdc\'').replace('lines.append(f\'read_sdc {parent}/core_taps_ff.sdc\' if corner=="FF" else \'set_clock_uncertainty -setup 0 [all_clocks]\')','''if corner=="TT":
  lines.extend([f'read_sdc {parent}/overlay_tt.sdc','set_clock_uncertainty -setup 0 [all_clocks]'])''')
exec(compile(base,'stitch.py','exec'))
