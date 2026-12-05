#!/usr/bin/env python3
"""REDESIGN-DSDV row (LAUNCH TREE ONLY): ot_s81dv_xfin DLQ / EOQ / RSTQ and the lepw_mu_C representative seats.
  rows_s81_dsdv_xfin_reg.py IN_PLAN OUT_PLAN REPORT [MAPPED_NETLIST]   (cwd = launch tree)
RTL: writes the repo ot_s81dv_norm.sv (parameters default off in source) with the three defines prepended; the tree file
must be the exact pre-change source.  The new source sits beside this script as ot_s81dv_norm.sv.
Plan (dsdv_slice_lepw_mu_C__t1): u_stream1 ROM seated beside u_ctl (was 0.65 mm above it, ROM -> r1_w
one cycle); the per-core delivery copy flops seated above their finish core's input pins."""
import hashlib, json, os, re, sys
REL = 'rtl/dsrom_sys/s81_dv/ot_s81dv_norm.sv'
BASE = '0494f446bc097bc7e24d01a89c8df59790b493dac5ddfdbe378a93dc23d3b719'
HEAD = '`define OT_S81DV_DLQ\n`define OT_S81DV_EOQ\n`define OT_S81DV_RSTQ\n'
TYPE = 'dsdv_slice_lepw_mu_C__t1'
ROMS = {'u_xg.u_s.u_stream1': ([380.16, 1062.732], [432.0, 449.292])}   # free of taps / stations / relays
NF_COPY = 'u_xf_src_d66f413fa3df64afbfb9_q'          # g_dlv_n d_r: copy of the delivery word for u_f
sha = lambda b: hashlib.sha256(b).hexdigest()


def finish_copy(netlist):
    # The generated source hash changes with the binding. Read the consumer's
    # mapped data bus so that control and reset copies cannot match the region.
    with open(netlist) as f:
        text = f.read()
    cores = re.findall(r'^\s*ot_s81dv_norm_finish\s+\\\S+\s*\(([^;]*)\);', text, re.M)
    if len(cores) != 1:
        raise ValueError(f"expected one mapped norm finish core, found {len(cores)}")
    port = re.search(r'\.f_d\s*\(\s*\{([^{}]*)\}\s*\)', cores[0])
    if port is None:
        raise ValueError("norm finish f_d bus is absent")
    bits = [re.fullmatch(r'\\(\S*?(u_xf_src_[0-9a-f]{20}_q))\[(\d+)\]', word.strip())
            for word in port[1].split(",")]
    if (len(bits) != 480 or not all(bits) or len({b[1] for b in bits}) != 1
            or [int(b[3]) for b in bits] != list(reversed(range(480)))):
        raise ValueError("expected f_d[479:0] to use one mapped copy in bit order")
    return bits[0][2]


def seat(plan, nf_copy=NF_COPY):
    t = plan['partition_types'][TYPE]
    done = []
    for c in t['contents']:
        for k, (old, new) in ROMS.items():
            if c.get('inst', '').endswith(k):
                if [round(v, 3) for v in c['origin_um']] != old:
                    sys.exit('row: %s is at %s, expected %s' % (k, c['origin_um'], old))
                c['origin_um'] = list(new)
                done.append(k)
    if len(done) != len(ROMS):
        sys.exit('row: ROMs found %s' % done)
    regs = []
    for h in t['hard_cores']:
        inst = h['inst']
        if not inst.startswith('u_c.u_xf.'):
            continue
        x, y = h['origin_um']
        w, ht = h['outline_um']
        if inst.endswith('u_f'):
            regs.append(('dlv_nf', nf_copy, x + 85, y + ht + 22))
        else:
            k = int(inst.split('g_cp[')[1].split(']')[0])
            regs.append(('dlv_cp%d' % k, 'u_xf_driver_g_cp_%d_g_dlv_e_d_r_q' % k, x + 80, y + ht + 22))
    if len(regs) != 5:
        sys.exit('row: finish cores found %d' % len(regs))
    t.setdefault('place_regions', []).extend(
        dict(name=n, inst_re=r, centre_um=[round(cx, 3), round(cy, 3)], util=0.4,
             note='REDESIGN-DSDV: delivery copy flops above the finish core input pins') for n, r, cx, cy in regs)
    return done, [r[0] for r in regs]


def main():
    plan_in, plan_out, report = sys.argv[1:4]
    here = os.path.dirname(os.path.abspath(__file__))
    old = open(REL, 'rb').read()
    new = HEAD.encode() + open(os.path.join(here, 'ot_s81dv_norm.sv'), 'rb').read()
    if sha(old) not in (BASE, sha(new)):
        sys.exit('row: %s is not the pinned base (%s)' % (REL, sha(old)[:12]))
    plan = json.load(open(plan_in))
    nf_copy = finish_copy(sys.argv[4]) if len(sys.argv) == 5 else NF_COPY
    moved, regions = seat(plan, nf_copy)
    with open(plan_out, 'w') as f:
        json.dump(plan, f, indent=1)
        f.write('\n')
    if os.path.islink(REL) or os.path.exists(REL):
        os.chmod(os.path.dirname(REL), 0o755)
        os.unlink(REL)                     # break any hardlink / symlink into the sealed source
    open(REL, 'wb').write(new)
    json.dump(dict(row='REDESIGN-DSDV-XFINREG', file=REL, sha_before=sha(old)[:12], sha_after=sha(new)[:12],
                   roms_moved=moved, place_regions=regions, norm_finish_copy=nf_copy), open(report, 'w'))
    print('row REDESIGN-DSDV-XFINREG', sha(new)[:12], moved, regions)


if __name__ == "__main__":
    main()
