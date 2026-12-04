#!/usr/bin/env python3
"""REDESIGN-DSDV row: ot_s81dv_xfin registered delivery (DLQ) and engine-result faces (EOQ) in the LAUNCH TREE only.
  rows_s81_dsdv_xfin_reg.py IN_PLAN OUT_PLAN REPORT   (cwd = launch tree; plan copied byte for byte)
Writes the repo file (same module text, both parameters default-off in source) with the two defines prepended.  The tree
file must be the exact pre-change source; the new source sits beside this script as ot_s81dv_norm.sv."""
import hashlib, json, os, shutil, sys
REL = 'rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv'
BASE = '0494f446bc097bc7e24d01a89c8df59790b493dac5ddfdbe378a93dc23d3b719'
HEAD = '`define OT_S81DV_DLQ\n`define OT_S81DV_EOQ\n'
sha = lambda b: hashlib.sha256(b).hexdigest()
plan_in, plan_out, report = sys.argv[1:4]
old = open(REL, 'rb').read()
new = HEAD.encode() + open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'ot_s81dv_norm.sv'), 'rb').read()
if sha(old) not in (BASE, sha(new)):
    sys.exit('rows_s81_dsdv_xfin_reg: %s is not the pinned base (%s)' % (REL, sha(old)[:12]))
shutil.copyfile(plan_in, plan_out)
if os.path.islink(REL) or os.path.exists(REL):
    os.chmod(os.path.dirname(REL), 0o755)
    os.unlink(REL)                     # break any hardlink / symlink into the sealed source
open(REL, 'wb').write(new)
json.dump(dict(row='REDESIGN-DSDV-XFINREG', file=REL, sha_before=sha(old)[:12], sha_after=sha(new)[:12]), open(report, 'w'))
print('row REDESIGN-DSDV-XFINREG', sha(new)[:12])
