"""#130: a SIGSTOPped lane SCRIPT (comm bash/python3/sleep, not openroad/yosys/klayout) in a job cgroup is a pause."""
import os, signal, subprocess, tempfile, time, types
import watchdog as wd


def _ns():
    src = wd.VERIFY.split('def cg_frozen(cg):')[1].split('def argv(p):')[0]
    ns = {'subprocess': subprocess, 'os': os}
    exec('def cg_frozen(cg):' + src, ns)
    return ns


def _job_frozen_over(procs_text):
    """job_frozen on a fake cgroup tree: the unit's ControlGroup is /j under a temp root; pids are REAL processes."""
    ns = _ns()
    ns['subprocess'] = types.SimpleNamespace(run=lambda *a, **k: types.SimpleNamespace(stdout='/j\n'))
    with tempfile.TemporaryDirectory() as root:
        os.makedirs(root + '/j')
        open(root + '/j/cgroup.procs', 'w').write(procs_text)
        return ns['job_frozen']({'unit': 'u', 'containers': []}, root=root)


def _state(pid):
    return open('/proc/%d/stat' % pid).read().rsplit(')', 1)[1].split()[0]


def _wait(pid, want_stopped):
    for _ in range(500):
        if (_state(pid) == 'T') == want_stopped:
            return
        time.sleep(0.01)
    raise AssertionError('state never settled')


def test_stopped_lane_script_in_job_cgroup_is_a_pause():
    p = subprocess.Popen(['sleep', '60'])
    try:
        os.kill(p.pid, signal.SIGSTOP)
        _wait(p.pid, True)
        assert open('/proc/%d/stat' % p.pid).read().split('(', 1)[1].startswith('sleep')   # not one of the 3 tools
        assert _job_frozen_over('%d\n' % p.pid) is True
        os.kill(p.pid, signal.SIGCONT)
        _wait(p.pid, False)
        assert _job_frozen_over('%d\n' % p.pid) is False       # running: not a pause
    finally:
        p.kill()
        p.wait()


def test_empty_cgroup_is_not_a_pause():
    assert _job_frozen_over('') is False
