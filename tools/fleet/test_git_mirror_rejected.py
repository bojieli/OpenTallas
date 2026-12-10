"""GIT-MIRROR-1119: a rejected lane-ref update is a warning, any other fetch error still fails the unit."""
import importlib.machinery, importlib.util, pathlib
H = pathlib.Path(__file__).parent
ld = importlib.machinery.SourceFileLoader("gm", str(H / "ot-git-mirror"))
M = importlib.util.module_from_spec(importlib.util.spec_from_loader("gm", ld)); ld.exec_module(M)


def test_rejected_lane_ref_is_not_fatal_but_main_or_other_errors_are():
    ok = "From github.com:bojieli/OpenTallas\n ! [rejected]                claude/x-1117 -> claude/x-1117  (non-fast-forward)\n"
    assert M.only_rejected_updates(ok)
    assert not M.only_rejected_updates(ok + "fatal: unable to access 'x': Could not resolve host\n")
    assert not M.only_rejected_updates(" ! [rejected]                main -> main  (non-fast-forward)\n")
    assert not M.only_rejected_updates("")


def test_mixed_success_and_lane_rejection():
    lines = (
        "From github.com:bojieli/OpenTallas\n"
        "   85952407b00..2bb2b99f7e3  main -> main\n"
        " * [new branch]             claude/new -> claude/new\n"
        " ! [rejected]                claude/x -> claude/x  (non-fast-forward)\n"
    )
    assert M.only_rejected_updates(lines)
    assert not M.only_rejected_updates(lines.replace("(non-fast-forward)", "(would clobber existing tag)"))
    assert not M.only_rejected_updates(lines + "error: fetching ref refs/heads/main failed: incorrect old value provided\n")


def test_sync_retries_main_ref_transaction_once(tmp_path, monkeypatch):
    from types import SimpleNamespace

    conflict = SimpleNamespace(
        returncode=1, stderr="error: fetching ref refs/heads/main failed: incorrect old value provided"
    )
    recovered = SimpleNamespace(
        returncode=1, stderr=" ! [rejected]  claude/x -> claude/x  (non-fast-forward)"
    )
    monkeypatch.setattr(M, "MIRROR", tmp_path)
    results = iter([conflict, recovered])
    monkeypatch.setattr(M, "fetch_origin", lambda: next(results))
    assert M.sync(fetch_only=True) == 0

    results = iter([conflict, conflict])
    assert M.sync(fetch_only=True) == 1
