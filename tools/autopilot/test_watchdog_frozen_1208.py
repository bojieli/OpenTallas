"""A frozen job writes no log and burns no CPU: it is paused, not hung (col_h9_r2 arms stopped 12-08 09:13 PST)."""
import os, subprocess, tempfile
import watchdog as wd


def verify_ns():
    src = wd.VERIFY.split('def cg_frozen(cg):')[1].split('def argv(p):')[0]
    ns = {'subprocess': subprocess, 'os': os}
    exec('def cg_frozen(cg):' + src, ns)
    return ns


def test_cg_frozen_reads_cgroup_events():
    ns = verify_ns()
    with tempfile.TemporaryDirectory() as d:
        for text, want in (('populated 1\\nfrozen 1\\n', True), ('populated 1\\nfrozen 0\\n', False)):
            open(os.path.join(d, 'cgroup.events'), 'w').write(text)
            assert ns['cg_frozen'](d) is want
    assert ns['cg_frozen']('/nonexistent') is False
    assert ns['job_frozen']({'unit': None, 'containers': []}) is False


def test_verify_reports_frozen_field():
    r = wd.ssh_py('localhost', wd.VERIFY, {'jobs': [{'log': None, 'unit': None, 'containers': []}], 'cpu_sample_s': 0})[0]
    assert r['frozen'] is False
