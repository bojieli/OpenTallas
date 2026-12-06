"""Run kit sign-off and retain the measured R origin-reset path in each corner."""
from functools import wraps
from pathlib import Path
import sys

RESET_PATH = r"""
set codex3_reset_launch [get_pins -quiet {u_rrl_125/q$_DFF_P_/QN}]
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


def main():
    part, kit, out = sys.argv[1:]
    sys.path.insert(0, kit)
    import signoff

    if part == 'lep0N':
        signoff.session_tcl = add_reset_path(signoff.session_tcl)
    docker = Path(__file__).resolve().with_name('docker_user.sh')
    return signoff.main([
        'run', '--run-dir', str(Path(kit) / 'run'), '--kit', kit,
        '--corners', 'TT,FF', '--out', out, '--docker', str(docker),
    ])


if __name__ == '__main__':
    raise SystemExit(main())
