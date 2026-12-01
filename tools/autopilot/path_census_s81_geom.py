#!/usr/bin/env python3
"""Instance/port locations of the pins on the collected worst paths (read-only odb query).

Usage: path_census_s81_geom.py collected_rows.json out.json   (runs one `openroad` per DB in the flow image;
the kit dir is mounted read-only, nothing is written into it)."""
import json, os, subprocess, sys, tempfile

DB = {'place': '3_place.odb', 'cts': '4_cts.odb', 'signoff': '6_final.odb'}
IMG = os.environ.get('OT_IMG', 'openroad/orfs:asap7lock')
TCL = r'''
read_db /db/%s
set blk [ord::get_db_block]
set u [expr {double([$blk getDbUnitsPerMicron])}]
set die [$blk getDieArea]
puts "OTDIE [expr {[$die dx]/$u}] [expr {[$die dy]/$u}]"
set f [open /w/names r]
foreach n [split [read $f] "\n"] {
  if {$n eq ""} continue
  set esc [string map {"[" "\\[" "]" "\\]"} $n]
  set k [string last / $n]
  set i NULL
  foreach cand [list $n $esc] {
    set i [$blk findInst $cand]
    if {$i ne "NULL"} break
  }
  if {$i eq "NULL"} {
    set t [$blk findBTerm $n]
    if {$t eq "NULL"} { set t [$blk findBTerm $esc] }
    if {$t ne "NULL"} { set b [$t getBBox]; puts "OTLOC [expr {([$b xMin]+[$b xMax])/2/$u}] [expr {([$b yMin]+[$b yMax])/2/$u}] port $n" }
    continue
  }
  set b [$i getBBox]
  puts "OTLOC [expr {([$b xMin]+[$b xMax])/2/$u}] [expr {([$b yMin]+[$b yMax])/2/$u}] [[$i getMaster] getName] $n"
}
exit
'''


def inst_of(pin):
    # report pins are inst/pin; hierarchical instance names keep their own '/'
    return pin.rsplit('/', 1)[0] if '/' in pin else pin


def main():
    rows = json.load(open(sys.argv[1]))
    out = {}
    for r in rows:
        db = DB.get(r['blocker_stage'])
        d = r['facts'].get('db_dir')
        if not d or not os.path.exists(os.path.join(d, db)):
            continue
        names = []
        for p in r.get('paths', []):
            if p['slack'] >= -42:
                continue
            for a in p['arcs'] + p['req']:
                if 'pin' in a:
                    names += [a['pin'], inst_of(a['pin'])]
        with tempfile.TemporaryDirectory(dir=os.getcwd()) as w:
            os.chmod(w, 0o755)
            open(w + '/names', 'w').write('\n'.join(dict.fromkeys(names)) + '\n')
            open(w + '/q.tcl', 'w').write(TCL % db)
            c = subprocess.run(['sudo', 'docker', 'run', '--rm', '--network=none', '--cpus=2', '--memory=24g',
                                '-v', d + ':/db:ro', '-v', w + ':/w:ro', IMG, 'bash', '-lc',
                                'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; openroad -no_splash -exit /w/q.tcl'],
                               capture_output=True, text=True)
        loc, die = {}, None
        for line in c.stdout.splitlines():
            if line.startswith('OTLOC '):
                _, x, y, m, n = line.split(' ', 4)
                loc[n] = (float(x), float(y), m)
            elif line.startswith('OTDIE '):
                die = [float(v) for v in line.split()[1:]]
        out[r['type']] = {'db': db, 'die': die, 'loc': loc, 'rc': c.returncode, 'err': c.stderr[-400:] if c.returncode else ''}
        json.dump(out, open(sys.argv[2], 'w'))
        print(r['type'], c.returncode, len(loc), flush=True)


if __name__ == '__main__':
    main()
