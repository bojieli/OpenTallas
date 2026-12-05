from pathlib import Path
import sys,json
sys.path.insert(0,str(Path("work/tools/die_plan").resolve()))
import die_sta as d
kit=Path("kit")
parent=kit/"slw_su_l0__cl1a1c1f8f"
kids=sorted(kit.glob("qfd_*"))
top=d.read_verilog(parent/"6_final.v")[parent.name]
instances={i:kit/m for m,i,_ in top.insts if kit/m in kids}
assert len(instances)==4,instances
seams,inner,outer,stats=d.write_stitch(top,{k.name:d.port_dirs(k/"6_final.v") for k in kids},{i:str(k/"6_final.spef") for i,k in instances.items()},"stitch",die_spef=parent/"6_final.spef")
Path("stitch.json").write_text(json.dumps(stats,indent=2))
assert not stats["skipped_multi_top"] and stats["merged_die_nets"]>=4*760
for corner,delay in [("FF","min"),("TT","max")]:
 lines=[f'foreach f [glob pdk/asap7sc7p5t_{{AO,OA,SIMPLE}}_{{RVT,LVT,SLVT}}_{corner}_*.lib.gz ../CODEX-AF/norm_nomcap/*_{corner}_*.lib.gz] {{ read_liberty $f }}',f'read_liberty ../CODEX-AF/n3libs/ot_sram_1r1w2c_128x64_m1_{corner.lower()}.lib']
 lines.extend(f'read_verilog {{{p}/6_final.v}}' for p in [parent,*kids])
 lines.append(f'link_design {parent.name}')
 lines.extend(f'read_spef -path {{{inst}}} {{{sp}}}' for inst,sp in inner.items())
 lines.extend([f'read_spef {{{outer}}}',f'read_spef {{{seams}}}',f'read_sdc {parent}/constraint.sdc'])
 lines.append(f'read_sdc {parent}/core_taps_ff.sdc' if corner=="FF" else 'set_clock_uncertainty -setup 0 [all_clocks]')
 lines.extend(['set_propagated_clock [all_clocks]',f'set delay {delay}',Path("measure.tcl").read_text()])
 Path(f"flat_{corner}.tcl").write_text("\n".join(lines)+"\n")
