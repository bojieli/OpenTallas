"""COORD 12-23: the 14:05 count refresh ran `git archive origin/main` out of file slots (hub /tmp inodes) and the scan went on with an incomplete
plan tree.  Now every way the unpack can fail ends the scan with COUNT REFRESH ABORTED, never a count on a broken tree."""
import pathlib, subprocess, sys, json
import pytest
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import release_tree_plan as R


def _repo(tmp_path):
    r = tmp_path / 'repo'; r.mkdir()
    g = lambda *a: subprocess.run(['git', '-C', str(r)] + list(a), check=True, capture_output=True)
    g('init', '-q', '-b', 'main'); g('config', 'user.email', 'a@b'); g('config', 'user.name', 'n')
    (r / 'tools').mkdir(); (r / 'tools/x.py').write_text('x=1\n')
    g('add', '-A'); g('commit', '-q', '-m', 'm'); g('update-ref', 'refs/remotes/origin/main', 'HEAD')
    return r


def test_good_unpack_passes(tmp_path):
    d = tmp_path / 'd'; d.mkdir()
    R.extract_origin_main(_repo(tmp_path), ['tools'], d)
    assert (d / 'tools/x.py').read_text() == 'x=1\n'


def test_missing_path_aborts(tmp_path, monkeypatch):
    """git and tar both report success but a requested path is not in the tree (a silently short unpack)"""
    d = tmp_path / 'd'; d.mkdir()
    class P:
        returncode = 0
        stdout = open('/dev/null', 'rb'); stderr = open('/dev/null', 'rb')
        def wait(self, t=None): return 0
    monkeypatch.setattr(R.subprocess, 'Popen', lambda *a, **k: P())
    monkeypatch.setattr(R.subprocess, 'run', lambda *a, **k: subprocess.CompletedProcess(a, 0, b'', b''))
    with pytest.raises(R.CountRefreshAborted, match='COUNT REFRESH ABORTED.*lacks tools'):
        R.extract_origin_main(tmp_path, ['tools'], d)


def test_git_error_aborts(tmp_path):
    d = tmp_path / 'd'; d.mkdir()
    with pytest.raises(R.CountRefreshAborted, match='COUNT REFRESH ABORTED.*pathspec'):
        R.extract_origin_main(_repo(tmp_path), ['tools', 'physical/die_plan/nope'], d)


def test_git_cannot_start_aborts(tmp_path, monkeypatch):
    d = tmp_path / 'd'; d.mkdir()
    repo = _repo(tmp_path)
    def boom(*a, **k): raise OSError(24, 'Too many open files')
    monkeypatch.setattr(R.subprocess, 'Popen', boom)
    with pytest.raises(R.CountRefreshAborted, match='Too many open files'):
        R.extract_origin_main(repo, ['tools'], d)


def test_tar_failure_aborts(tmp_path):
    with pytest.raises(R.CountRefreshAborted, match='COUNT REFRESH ABORTED'):
        R.extract_origin_main(_repo(tmp_path), ['tools'], tmp_path / 'no_such_dir')


def test_refresh_does_not_swallow_the_abort(tmp_path, monkeypatch):
    monkeypatch.setattr(R.tempfile, 'tempdir', str(tmp_path))
    monkeypatch.setattr(R, 'plan_archive_paths', lambda: ['tools'])
    monkeypatch.setattr(R, 'sh', lambda *a, **k: subprocess.CompletedProcess(a, 0, 'abc\n', ''))
    monkeypatch.setattr(R, 'REPO', tmp_path / 'not_a_repo')
    (tmp_path / 'coord' / 'lanes').mkdir(parents=True)          # require_lanes() needs a coordination checkout; there is none off the hub
    monkeypatch.setattr(R, 'COORD_DIR', tmp_path / 'coord')
    with pytest.raises(R.CountRefreshAborted):
        R.refresh()
    assert not list(tmp_path.glob(R.TMP_PREFIX + '*'))     # scratch removed on the way out


def test_load_keeps_old_cache_and_reports_abort(tmp_path, monkeypatch):
    cache = tmp_path / 'c.json'; cache.write_text(json.dumps({'generated': 1}))
    monkeypatch.setattr(R, 'CACHE', cache)
    monkeypatch.setattr(R, 'refresh', lambda *a, **k: (_ for _ in ()).throw(R.CountRefreshAborted(R.ABORT_TAG + ': x')))
    old, err = R.load(force=True)
    assert err.startswith(R.ABORT_TAG) and json.loads(cache.read_text()) == {'generated': 1}


def test_cli_exits_3_with_the_message(capsys):
    with pytest.raises(SystemExit) as e:
        R.exit_on_abort(R.ABORT_TAG + ': boom')
    assert e.value.code == 3 and 'COUNT REFRESH ABORTED: boom' in capsys.readouterr().err
    R.exit_on_abort('plan X: some other warning'); R.exit_on_abort(None)     # ordinary warnings still continue


def test_main_calls_the_abort_exit():
    src = pathlib.Path(R.__file__).read_text()
    assert src.index('    exit_on_abort(err)\n') < src.index("if err: print('WARN', err")


# ---- follow-up (PR-REVIEW-4 on #985): each failure signal alone must abort ----
class _Fake:
    def __init__(self, rc=0, err=b''):
        self.returncode = rc; self.stdout = open('/dev/null', 'rb'); self.stderr = __import__('io').BytesIO(err)
    def wait(self, t=None): return self.returncode


def _unpack_with(monkeypatch, tmp_path, git_rc=0, git_err=b'', tar_rc=0, tar_err=b''):
    d = tmp_path / 'd'; (d / 'tools').mkdir(parents=True)               # the path exists, so only the signal under test can abort
    monkeypatch.setattr(R.subprocess, 'Popen', lambda *a, **k: _Fake(git_rc, git_err))
    monkeypatch.setattr(R.subprocess, 'run', lambda *a, **k: subprocess.CompletedProcess(a, tar_rc, b'', tar_err))
    R.extract_origin_main(tmp_path, ['tools'], d)


def test_a_clean_fake_unpack_passes(tmp_path, monkeypatch):
    _unpack_with(monkeypatch, tmp_path)


@pytest.mark.parametrize('kw', [dict(git_rc=128), dict(tar_rc=2), dict(tar_err=b'tar: Cannot open: Too many open files\n')])
def test_each_signal_alone_aborts(tmp_path, monkeypatch, kw):
    with pytest.raises(R.CountRefreshAborted):
        _unpack_with(monkeypatch, tmp_path, **kw)


def test_a_tar_timeout_aborts(tmp_path, monkeypatch):
    def slow(*a, **k): raise subprocess.TimeoutExpired('tar', 600)
    (tmp_path / 'd').mkdir()
    monkeypatch.setattr(R.subprocess, 'Popen', lambda *a, **k: _Fake())
    monkeypatch.setattr(R.subprocess, 'run', slow)
    with pytest.raises(R.CountRefreshAborted, match='COUNT REFRESH ABORTED'):
        R.extract_origin_main(tmp_path, ['tools'], tmp_path / 'd')
