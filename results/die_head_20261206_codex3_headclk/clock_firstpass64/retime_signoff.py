"""Run kit sign-off and retain the measured R origin-reset path in each corner."""
from functools import wraps
import json
import math
import os
from pathlib import Path
import socket
import subprocess
import sys

RESET_PATH = r"""
set codex3_reset_launch [get_cells -quiet {u_rrl_125/q$_DFF_P_}]
set codex3_reset_capture [get_pins -quiet {u_cland_origin_rst/q$_DFF_P_/D}]
puts "CODEX3_RESET_PINS [llength $codex3_reset_launch] [llength $codex3_reset_capture]"
if {[llength $codex3_reset_launch] == 1 && [llength $codex3_reset_capture] == 1} {
  puts "CODEX3_RESET_PATH_BEGIN"
  report_checks -from $codex3_reset_launch -to $codex3_reset_capture \
    -path_delay @DELAY@ -format full_clock_expanded -digits 4
  puts "CODEX3_RESET_PATH_END"
}
"""
STD = 'so_timing STD\n'


def add_reset_path(session):
    @wraps(session)
    def wrapped(corner, *args, **kwargs):
        text = session(corner, *args, **kwargs)
        if text.count(STD) != 1:
            raise ValueError('Expected a single standard STA timing anchor')
        delay = {'tt': 'max', 'ff': 'min'}[corner]
        return text.replace(STD, STD + RESET_PATH.replace('@DELAY@', delay), 1)

    return wrapped


def post_timing(part, out):
    record = Path(out) / 'signoff.json'
    report = json.loads(record.read_text())
    tt, ff = (report['corners'][corner] for corner in ('tt', 'ff'))
    if any(not c.get('done') or c.get('rc') != 0 or c.get('parasitics') != 'spef'
           for c in (tt, ff)):
        return
    setup = report['checks']['setup_tt'].get('wns_ps')
    if setup is None or not math.isfinite(setup):
        return

    ff_census = ff.get('std_min_start', {})
    core_n = ff_census.get('core_n')
    core_wns = ff_census.get('core_wns')
    if (ff_census.get('err') != 0 or ff_census.get('trunc') != 0
            or not isinstance(core_n, (int, float)) or not math.isfinite(core_n)
            or not isinstance(core_wns, (int, float)) or not math.isfinite(core_wns)):
        hold = 'internal FF hold census unavailable'
    elif core_n == 0 and core_wns == 0:
        hold = 'internal FF hold >= 0 ps (zero violating endpoints)'
    else:
        hold = f'internal FF hold {core_wns:+.2f} ps ({int(core_n)} violating endpoints)'
    slew = os.environ.get('CODEX3_LOCAL_SLEW_PS')
    basis = (f'site-checked local clock RCX at {slew} ps entry slew (ck_b284 scope)'
             if slew else 'site-checked full-root scoped die-clock RCX')
    markers = os.environ['CODEX3_LOCAL_DRT_MARKERS']
    basis += f', clock DRT iteration zero, {markers} native final clock DRC violations'
    shorts = os.environ['CODEX3_LOCAL_CLOCK_SHORTS']
    basis += f', {shorts} all-layer clock shorts; first-pass characterization'
    classification = 'EXTRACTED'
    ck_errors = {name: corner.get('ck_errors') for name, corner in [('TT', tt), ('FF', ff)]}
    unknown = [f'{name} {value}' for name, value in ck_errors.items() if value != 0]
    if unknown:
        classification += f' diagnostic (incomplete register clock census {", ".join(unknown)})'
    text = (f'{part} {classification} TT setup {setup:+.2f} ps, {hold}. '
            f'Partition detailed-route SPEF and {basis}. '
            f'| {socket.gethostname().split(".")[0]}:{record}')
    append = """cd ~/coord/lanes/posts && IFS= read -r entry &&
printf '%s | CODEX3-HEADCLK | %s\n' "$(TZ=America/Los_Angeles date '+%F %R %Z')" "$entry" >> MILESTONES.md"""
    subprocess.run(['ssh', '-o', 'ConnectTimeout=90', 'intel2', append],
                   input=text + '\n', text=True, check=True, timeout=100)


def main():
    part, kit, out = sys.argv[1:]
    sys.path.insert(0, kit)
    import signoff

    if part == 'lep0N':
        signoff.session_tcl = add_reset_path(signoff.session_tcl)
    docker = Path(__file__).resolve().with_name('docker_user.sh')
    result = signoff.main([
        'run', '--run-dir', str(Path(kit) / 'run'), '--kit', kit,
        '--corners', 'tt,ff', '--out', out, '--docker', str(docker),
    ])
    try:
        post_timing(part, out)
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        print(f'Could not update the timing milestone: {error}', file=sys.stderr)
    return result


if __name__ == '__main__':
    raise SystemExit(main())
