#!/usr/bin/env python3
"""Read-only TT setup replay of a kit's furthest-stage DB: the 300 worst violating endpoints.

Usage: path_census_s81_sta.py rows.json outdir   (one OpenSTA run per DB in the flow image; kit mounted read-only).
Pre-CTS (place) DBs: data input ports are cut (false path): their virtual / forwarded launch latency is paired
with an ideal, not yet built capture clock, so those slacks are not real."""
import glob, json, os, subprocess, sys, tempfile

IMG = os.environ.get('OT_IMG', 'openroad/orfs:asap7lock')
DB = {'place': ('3_place.odb', '3_place.sdc'), 'cts': ('4_cts.odb', '4_cts.sdc'), 'signoff': ('6_final.odb', '6_final.sdc')}
TCL = r'''
foreach l $::env(OTLIBS) { read_liberty $l }
read_db /work/%(rel)s/%(db)s
read_sdc /work/%(rel)s/%(sdc)s
source /OpenROAD-flow-scripts/flow/platforms/asap7/setRC.tcl
estimate_parasitics -placement
puts OTRAW
report_worst_slack -max
%(cut)s
puts OTCUT
report_worst_slack -max
report_tns -max
set ends [find_timing_paths -path_delay max -endpoint_path_count 1 -group_path_count 100000 -slack_max -42]
puts "OTENDS [llength $ends]"
puts OTPATHS
report_checks -path_delay max -group_path_count 150 -endpoint_path_count 1 -slack_max -42 -sort_by_slack -fields {fanout capacitance slew input_pins net} -digits 2
puts OTDONE
exit
'''
CUT = 'set_false_path -from [all_inputs -no_clocks]'


def main():
    rows, outdir = json.load(open(sys.argv[1])), sys.argv[2]
    os.makedirs(outdir, exist_ok=True)
    jobs = int(os.environ.get('OT_JOBS', '1'))
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(jobs) as ex:
        list(ex.map(lambda r: one(r, outdir), rows))


def one(r, outdir):
    kd, st = r['kit_dir'], r['blocker_stage']
    db, sdc = DB[st]
    d = r['facts'].get('db_dir')
    out = os.path.join(outdir, r['type'] + '.log')
    if not d or not os.path.exists(os.path.join(d, db)):
        print(r['type'], 'NODB', flush=True)
        return
    rel = os.path.relpath(d, kd)
    if not os.path.exists(os.path.join(d, sdc)):
        sdc = sorted(p for p in os.listdir(d) if p.endswith('.sdc'))[-1]
    cut = CUT if st == 'place' else ''
    with tempfile.TemporaryDirectory(dir=os.getcwd()) as w:
        os.chmod(w, 0o755)
        open(w + '/q.tcl', 'w').write(TCL % dict(rel=rel, db=db, sdc=sdc, cut=cut))
        sh = ('source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; cd /OpenROAD-flow-scripts/flow; '
              'export OTLIBS="$(make --no-print-directory DESIGN_CONFIG=/work/config.mk WORK_HOME=/tmp/w print-TC_LIB_FILES 2>/dev/null | sed -n "s/^TC_LIB_FILES: *//p")"; '
              'sta_bin=openroad; $sta_bin -no_splash -exit /q/q.tcl')
        with open(out, 'w') as f:
            c = subprocess.run(['sudo', 'docker', 'run', '--rm', '--network=none', '--cpus=2', '--memory=32g',
                                '-v', kd + ':/work:ro', '-v', w + ':/q:ro', IMG, 'bash', '-lc', sh], stdout=f, stderr=subprocess.STDOUT)
    t = open(out).read()
    print(r['type'], c.returncode, 'OTDONE' in t, t[t.find('OTRAW'):t.find('OTPATHS')].replace('\n', ' ')[:200], flush=True)


if __name__ == '__main__':
    main()
