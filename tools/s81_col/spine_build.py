#!/usr/bin/env python3
"""spine_build.py: one driver from a column spine KIND to a launchable private route kit (TILES2-SPINE 12-06).

  spine_build.py plan   KIND [--member M]       print the member, bound-netlist source, template and the four commands
  spine_build.py run    KIND --root R [...]     execute them in order: cut+proof (mkkind.py), kit (spine_tile_kit.py), gen.py phys, chain script
  spine_build.py chain  KIND --root R           print the ot-run line only

KIND is a spine_kinds.json kind (ot_s81_spine_h10r2 / h10r2l1..l3 / h10r1 / h9r2 / h9r1 / h9r0a / h9r0b1 / h9r0b2 / h9r0c).  Layout under --root:
  kinds/<member>/<member>_bound.sv   as-built region bound netlist (--bound FILE copies one in)
  kinds/<member>/work                mkkind output (cut RTL, spine_rtl/, proof/cut-equivalence.json)
  kit                                spine_tile_kit.py output;  kit/gen = gen.py phys output (the route kit)
The chain script (chain_spine.sh GEN MODULE) runs the route stage and the stage-1 export in ONE job, because run dirs are deleted soon after a
job ends (OWNER 12-06 rule 6): export (ODB, LEF, libs, signoff.json) must happen inside the job.  Resume never restarts: a kit with results
is launched through run_kit.sh, which resumes."""
import argparse, json, os, re, shlex, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..'))
KINDS_JSON = os.path.join(REPO, 'physical/die_plan/s81/diecomp/spine_kinds.json')
OUTLINE = (864.0, 518.4)          # template outline of every spine kit so far
EDGE_Y, EDGE_PITCH = 216.0, 72.0  # forwarded-clock taps sit on one row, centred, 72 um apart (L1b/L2: 432; L3: 360/432/504)
# floorplan template kind per spine kind (spine_tile_kit.py --tmpl-kind): h10r2 forms reuse the COL-SPINE2 h10r2 kit, everything else the h9r2 kit
TMPL = {'ot_s81_spine_h10r2': 'ot_s81_spine_h9r2', 'ot_s81_spine_h10r2l1': 'ot_s81_spine_h10r2', 'ot_s81_spine_h10r2l2': 'ot_s81_spine_h10r2',
        'ot_s81_spine_h10r2l3': 'ot_s81_spine_h10r2'}
DEFAULT_TMPL = 'ot_s81_spine_h9r2'
# mkkind.py knows the cluster layout by its own kind name; landing spines (l1..l3) are cut with the h10r2 layout
MKKIND_KIND = {'ot_s81_spine_h10r2l1': 'ot_s81_spine_h10r2', 'ot_s81_spine_h10r2l2': 'ot_s81_spine_h10r2', 'ot_s81_spine_h10r2l3': 'ot_s81_spine_h10r2'}
MEM = 32; THREADS = 16


def load_kinds(path=None):
    return {e['kind']: e for e in json.load(open(path or KINDS_JSON))}


def resolve_kind(kinds, name):
    """accept ot_s81_spine_h10r2l2, spine_h10r2l2 or h10r2l2"""
    for cand in (name, 'ot_s81_' + name, 'ot_s81_spine_' + name):
        if cand in kinds: return cand
    raise SystemExit('unknown spine kind %r; have %s' % (name, ', '.join(sorted(kinds))))


def representative(entry, member=None):
    if member:
        if member not in entry['members']: raise SystemExit('%s is not a member of %s' % (member, entry['kind']))
        return member
    return entry['members'][0]


def edge_taps(clocks, outline=OUTLINE):
    """forwarded-clock ports -> [(name, x, y)] centred on the outline width"""
    n = len(clocks)
    return [(c, outline[0] / 2 + EDGE_PITCH * (i - (n - 1) / 2), EDGE_Y) for i, c in enumerate(sorted(clocks))]


def forwarded_clocks(bound_sv_text):
    """fclk_in_* nets the landing monitors forward into the spine (they become scalar edge clock ports)"""
    return sorted(set(re.findall(r'\b(?:input\s+wire\s+)?i_?(fclk_in_\w+?)\b(?=\s*[,;=)\[])', bound_sv_text)))


def paths(root, kind, member):
    kd = os.path.join(root, 'kinds')
    return dict(kinds=kd, member_dir=os.path.join(kd, member), work=os.path.join(kd, member, 'work'), kit=os.path.join(root, 'kit'),
                gen=os.path.join(root, 'kit', 'gen'), module=kind + '__t1')


def commands(kind, member, root, tmpl_kit, clocks=(), mkkind=None, tile_kit=None):
    p = paths(root, kind, member)
    mk = mkkind or os.path.join(HERE, 'mkkind.py'); tk = tile_kit or os.path.join(HERE, 'spine_tile_kit.py')
    cut = [sys.executable, '-B', mk, MKKIND_KIND.get(kind, kind), p['kinds'], member]
    kit = [sys.executable, '-B', tk, '--work', p['work'], '--tmpl', tmpl_kit, '--kind', kind, '--tmpl-kind', TMPL.get(kind, DEFAULT_TMPL), '--out', p['kit']]
    for nm, x, y in edge_taps(clocks): kit += ['--edge-clock', '%s=%g,%g' % (nm, x, y)]
    # genenv.sh (copied from the template by spine_tile_kit) is sourced in the same shell; the posthook then writes the tile-spec provenance
    gen_py = ['python3', '-B', 'tools/die_plan/gen.py', 'phys', p['kit'] + '/mini_spine.json', '--types', p['module'], '--out', p['gen'],
              '--rtl-root', '$OT_GEN_WT', '--kit-rtl', '%s=%s/rtlkit/files.f' % (p['module'], p['kit']), '--hold-ff-margin', '0', '--max-wire-um', '100', '--trial']
    post = 'OT_SPINE_KIT=%s OT_SPINE_KIND=%s OT_SPINE_MEMBER=%s python3 -B %s' % (shlex.quote(p['kit']), kind, member, shlex.quote(os.path.join(HERE, 'spine_posthook.py')))
    gen = ['bash', '-c', 'set -e; cd "$OT_GEN_WT"; . %s/genenv.sh; %s; %s' % (shlex.quote(p['kit']), ' '.join(gen_py), post)]
    return dict(cut=cut, kit=kit, gen=gen)


def launch_line(root, kind, tiles2='/srv/opentallas-scratch2/claude/TILES2'):
    """unpinned: any host holding the gen dir qualifies (replicate the kit first); the chain exports inside the job"""
    g = os.path.join(root, 'kit', 'gen')
    return 'ot-run --mem %d --threads %d --dir %s -- bash %s/chain_spine.sh %s %s__t1' % (MEM, THREADS, g, tiles2, g, kind)


MACRO_PREFIX = ('dsfd_node_', 'ot_s81_sstn_', 'dsfd_cfifo_', 'dsfd_rstg', 'ot_rom_', 'ot_v41_')   # hard cores / ROM macros come from LEF views, not RTL
_KW = set('module input output wire reg assign always if else begin end for generate endgenerate genvar parameter localparam function endfunction case endcase integer initial'.split())


def instantiated(text):
    return set(re.findall(r'^\s*(\w+)\s+(?:#\s*\(.*?\)\s*)?\w+\s*\(', text, re.M | re.S)) - _KW


def defined(text):
    return set(re.findall(r'^\s*module\s+(\w+)', text, re.M))


def rtl_closure(rtlkit, rtl_root, extra_roots=()):
    """modules the kit RTL instantiates but nothing in rtlkit defines (the clock-landing monitors of landing spines, a FIFO, ...): find each
    `module NAME` under rtl_root, copy that file into rtlkit, repeat until closed.  -> [files copied].  Hard-core/ROM masters are skipped."""
    import shutil
    copied = []
    while True:
        txt = ''.join(open(os.path.join(rtlkit, f), errors='replace').read() for f in sorted(os.listdir(rtlkit)) if f.endswith(('.sv', '.v')))
        missing = sorted(m for m in instantiated(txt) - defined(txt) if not m.startswith(MACRO_PREFIX) and '_ASAP7_75t_' not in m)   # library cells: liberty
        new = []
        for m in missing:
            hit = subprocess.run(['grep', '-rlE', '^\\s*module\\s+%s\\b' % m, rtl_root, *[r for r in extra_roots if os.path.isdir(r)], '--include=*.sv', '--include=*.v'], capture_output=True, text=True).stdout.split()
            # several files may define the name (collected slice sources carry private copies with other parameters: ot_s81_land without
            # GSLOT, h9r0 12-06): the file named after the module wins, then the shortest path
            hit = [f for f in hit if not os.path.basename(f).startswith('tb_')]   # a testbench's private model is never the definition
            hit.sort(key=lambda f: (os.path.splitext(os.path.basename(f))[0] != m, len(f), f))
            if hit and os.path.basename(hit[0]) not in os.listdir(rtlkit): new.append(hit[0])
        if not new: return copied
        for f in sorted(set(new)):
            shutil.copy(f, rtlkit); copied.append(os.path.basename(f))
        fl = os.path.join(rtlkit, 'files.f'); have = open(fl).read().split()
        with open(fl, 'a') as o:
            for f in sorted(set(new)):
                q = os.path.abspath(os.path.join(rtlkit, os.path.basename(f)))
                if q not in have: o.write(q + '\n')


def cut_clocks(work):
    """forwarded input clocks of the cut spine = every bus_map net named i_fclk_in_*.  The cut's bus map is authoritative (the region netlist names
    them differently); one left inside a data bus gets no clock and global routing stops at OT_VCLK_MEASURED_HOLD (h9r2 12-06, SPINE-H10 L1)."""
    try: d = json.load(open(os.path.join(work, 'spine_rtl', 'bus_map.json')))
    except (OSError, ValueError): return []
    return sorted({n[0][2:] for e in d.values() for n in e.get('nets', []) if n[0].startswith('i_fclk_in_')})


def proof_ok(work):
    f = os.path.join(work, 'proof', 'cut-equivalence.json')
    try: d = json.load(open(f))
    except (OSError, ValueError): return False
    # check_cut_equivalence.py writes this file only on equality; require the terminal bits to agree and the mutation to have been rejected
    return bool(d.get('cells')) and d.get('terminal_bits') == d.get('recomposed_terminal_bits') and bool(d.get('rejected_mutation'))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    ap.add_argument('verb', choices=('plan', 'run', 'chain', 'fix'))
    ap.add_argument('kind')
    ap.add_argument('--member'); ap.add_argument('--root', default='.'); ap.add_argument('--bound'); ap.add_argument('--tmpl-kit')
    ap.add_argument('--kinds-json'); ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args(argv)
    kinds = load_kinds(a.kinds_json); kind = resolve_kind(kinds, a.kind)
    member = representative(kinds[kind], a.member); root = os.path.abspath(a.root)
    p = paths(root, kind, member)
    if a.verb == 'chain':
        print(launch_line(root, kind)); return 0
    bound = os.path.join(p['member_dir'], member + '_bound.sv')
    clocks = forwarded_clocks(open(bound, errors='replace').read()) if os.path.exists(bound) else []
    cmds = commands(kind, member, root, a.tmpl_kit or os.path.join(root, 'tmpl'), clocks)
    if a.verb == 'plan' or a.dry_run:
        print('kind %s members %d representative %s template %s' % (kind, kinds[kind]['n'], member, TMPL.get(kind, DEFAULT_TMPL)))
        print('bound netlist %s (%s)' % (bound, 'present' if os.path.exists(bound) else 'MISSING: pass --bound or place it there'))
        print('forwarded clocks %s' % (clocks or 'none'))
        for k, c in cmds.items(): print(k + ':', ' '.join(shlex.quote(x) for x in c))
        print('launch:', launch_line(root, kind)); return 0
    if a.bound:
        os.makedirs(p['member_dir'], exist_ok=True)
        import shutil; shutil.copy(a.bound, bound)
        clocks = forwarded_clocks(open(bound, errors='replace').read()); cmds = commands(kind, member, root, a.tmpl_kit or os.path.join(root, 'tmpl'), clocks)
    if not os.path.exists(bound): raise SystemExit('no bound netlist at %s' % bound)
    # resume, never restart: a proven cut and a generated kit are reused (delete work/ or kit/mini_spine.json to redo a stage)
    if proof_ok(p['work']): print('RESUME cut+proof reused', p['work'])
    else:
        if subprocess.call(cmds['cut']): raise SystemExit('cut/proof failed')
        if not proof_ok(p['work']): raise SystemExit('recompose proof is not rc 0: %s/proof/cut-equivalence.json' % p['work'])
    clocks = cut_clocks(p['work']); print('forwarded clocks of the cut', clocks or 'none')
    cmds = commands(kind, member, root, a.tmpl_kit or os.path.join(root, 'tmpl'), clocks)
    if os.path.exists(os.path.join(p['kit'], 'mini_spine.json')): print('RESUME kit reused', p['kit'])
    elif subprocess.call(cmds['kit']): raise SystemExit('spine_tile_kit failed')
    added = rtl_closure(os.path.join(p['kit'], 'rtlkit'), os.path.join(os.environ.get('OT_GEN_WT', REPO), 'rtl'), [os.path.join(p['work'], 'kitrtl')])
    print('RTL closure added', added or 'nothing')
    if subprocess.call(cmds['gen'], env=dict(os.environ, OT_GEN_WT=os.environ.get('OT_GEN_WT', REPO))): raise SystemExit('gen.py phys failed')
    print('KIT READY', p['gen']); print(launch_line(root, kind)); return 0


if __name__ == '__main__':
    sys.exit(main())
