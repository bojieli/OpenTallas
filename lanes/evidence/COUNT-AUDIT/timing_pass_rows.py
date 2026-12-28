#!/usr/bin/env python3
# COUNT 27 Dec: writes lanes/TIMING-PASS.tsv (unsigned blocks verified timing-pass). usage: tp.py  (hub)
import csv,os,time
csv.field_size_limit(10**8)
L=os.path.expanduser('~/coord/lanes/')
T={(t['die'],t['unit']):t for t in csv.DictReader([x for x in open(L+'STAGE1-TALLY.tsv') if x[0]!='#'],delimiter='\t')}
why={'cbn_q01__clab6e67f2':'record reason only merged_gds_drc NOT RUN; census TT -10.83, internal hold 0',
 'cbn_q11__cl5cc92dfe':'record reason only merged_gds_drc NOT RUN; census TT -32.97, internal hold 0',
 'cbn_q11__cl49ae4555':'record reason only merged_gds_drc NOT RUN; timing_passes true on record 22a6e088994a',
 'cbf_q00__cl870de686':'hold row is for merged_gds_drc NOT RUN only; census TT 20.73, internal hold 0',
 'cbn_q00__cl622f65d2':'record SIGNED; excluded only because M1/V1 not judged'}
why['qfd_qc_su_lane_w_l4']='REBUILT database e16861e91f62 (not the counted one named in col 3, which has the logic fault): record 7cc807eb8e51 epyc14 QC-REBUILD-B/lwr31/g18_l4, TT 39.49, internal FF 0, port hold -26.91 to parent, router DRC 0 (route_bind on the M1 25/V1 27 twin, same DEF); antenna, full merged DRC, io_hold_parent not run; view not exported'
why['qfd_tile_nk_a0c']='exclusion is M1/V1 markers in the child cores only (names no database); record SIGNED, internal FF core_n 0'
with open(L+'TIMING-PASS.tsv','w') as f:
    f.write('# %s COUNT. die\tunit\tdb_sha12\tevidence\n'%time.strftime('%Y-%m-%d %H:%M'))
    for u,w in why.items(): f.write('QC\t%s\t%s\t%s%s\n'%(u,T[('QC',u)]['odb_sha256'][:12],w,'\te16861e91f62' if u=='qfd_qc_su_lane_w_l4' else ''))
