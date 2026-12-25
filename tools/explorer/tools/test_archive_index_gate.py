"""ARCHIVE-INDEX-GATE 12-25: a failed or cut listing never replaces the good one on the hub or at the explorer."""
import json
import os
import shutil
import subprocess
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
ERR = {"schema": "x", "export": [], "closed": [], "agidock_error": "TimeoutExpired: 1800"}


def listing(n=200, rows=200, bodies=100, t=1000.0, blobs=300):
    return {"agidock": [dict(die="d", name="n%d" % i) for i in range(n)], "agidock_index_tsv": "die\telement\n" + "".join("d\tn%d\n" % i for i in range(rows)),
            "agidock_signoffs": {str(i): {} for i in range(bodies)}, "agidock_record_blobs": {str(i): "x" for i in range(blobs)}, "agidock_listed": t}


@pytest.fixture
def box(tmp_path):
    """the real push script beside a stub archive_index.py, with ssh and scp that work on local folders"""
    for f in ("push_archive_index.sh", "archive_index_gate.py"):
        shutil.copy(HERE / f, tmp_path / f)
    (tmp_path / "archive_index.py").write_text("import os,sys\nsys.stdout.write(open(os.environ['STUB_LISTING']).read())\nsys.exit(int(os.environ.get('STUB_RC','0')))\n")
    b = tmp_path / "bin"
    b.mkdir()
    (b / "scp").write_text('#!/bin/bash\nd="${@: -1}"; s="${@: -2:1}"; f="$HOSTS/${d%%:*}/${d#*:}"; mkdir -p "$(dirname "$f")"; cp "$s" "$f"\n'
                           '[ -z "${CUT:-}" ] || truncate -s 10 "$f"\n')
    (b / "ssh").write_text('#!/bin/bash\nh="${@: -2:1}"; c="${@: -1}"; cd "$HOSTS/$h" && bash -c "$(sed "s# /srv/# $HOSTS/$h/srv/#g" <<< "$c")"\n')
    for f in b.iterdir():
        f.chmod(0o755)

    def run(data, **env):
        (tmp_path / "l.json").write_text(data if isinstance(data, str) else json.dumps(data))
        e = dict(os.environ, PATH="%s:%s" % (b, os.environ["PATH"]), HOSTS=str(tmp_path / "hosts"), STUB_LISTING=str(tmp_path / "l.json"),
                 OT_ARCHIVE_INDEX_KEEP=str(tmp_path / "keep"), **env)
        return subprocess.run(["bash", str(tmp_path / "push_archive_index.sh")], env=e, capture_output=True, text=True)

    def there():
        h = tmp_path / "hosts"
        return [json.loads(p.read_text()).get("agidock_listed") if p.exists() else None for p in
                (h / "intel2/.local/state/fleet-viz/agidock_archive_index.json", h / "epyc8/srv/opentallas-scratch2/claude/explorer-fable-1/state/archive_index.json")]
    run.there, run.keep = there, tmp_path / "keep"
    return run


def test_a_whole_listing_reaches_both(box):
    r = box(listing())
    assert r.returncode == 0, r.stderr
    assert box.there() == [1000.0, 1000.0]


@pytest.mark.parametrize("bad", [ERR, dict(listing(t=2000.0), agidock_error="x"), dict(listing(t=2000.0), agidock_index_tsv=None), dict(listing(t=2000.0), agidock=[]),
                                 dict(listing(t=2000.0), agidock_index_tsv="die\telement\n"), listing(rows=195, t=2000.0), listing(n=195, t=2000.0),
                                 listing(bodies=0, t=2000.0), dict(listing(t=2000.0), agidock_record_blobs_error="TimeoutExpired: 600"),
                                 listing(blobs=290, t=2000.0), "", "[]"],
                         ids=["error-only", "error-with-rows", "no-index", "no-entries", "header-only", "rows-shorter", "entries-shorter", "signoffs-lost", "blobs-error", "blobs-shorter", "empty", "no-object"])
def test_a_bad_listing_is_copied_nowhere_and_the_old_stays(box, bad):
    assert box(listing()).returncode == 0
    r = box(bad)
    assert r.returncode == 3 and "REFUSED" in r.stderr
    assert box.there() == [1000.0, 1000.0]
    assert len(list(box.keep.iterdir())) == 1


@pytest.mark.parametrize("bad", [ERR, dict(listing(), agidock_index_tsv=None), dict(listing(), agidock=[]), listing(blobs=0)], ids=["error-only", "no-index", "no-entries", "no-bodies"])
def test_the_first_run_refuses_a_failed_listing_too(box, bad):
    assert box(bad).returncode == 3 and box.there() == [None, None]


def test_a_failed_producer_copies_nothing(box):
    assert box(listing(), STUB_RC="1").returncode == 1 and box.there() == [None, None]


def test_two_percent_less_passes_and_three_stay(box):
    for i in range(5):
        assert box(listing(rows=200 - i, t=1000.0 + i)).returncode == 0
    assert box.there() == [1004.0, 1004.0] and len(list(box.keep.iterdir())) == 3


def test_a_real_clean_up_passes_with_a_reason(box):
    box(listing())
    r = box(listing(rows=50, t=2000.0), OT_ARCHIVE_INDEX_SHORTER_OK="418 folders removed")
    assert r.returncode == 0 and "418 folders removed" in r.stdout and box.there() == [2000.0, 2000.0]


def test_a_failed_listing_is_refused_even_with_the_reason_set(box):
    box(listing())
    assert box(ERR, OT_ARCHIVE_INDEX_SHORTER_OK="x").returncode == 3
    assert box(dict(listing(t=2000.0), agidock_record_blobs_error="x"), OT_ARCHIVE_INDEX_SHORTER_OK="x").returncode == 3
    assert box.there() == [1000.0, 1000.0]


def test_the_newest_kept_listing_is_the_measure(box):
    assert box(listing(rows=100, t=1000.0)).returncode == 0 and box(listing(rows=200, t=2000.0)).returncode == 0
    assert box(listing(rows=150, t=3000.0)).returncode == 3 and box.there() == [2000.0, 2000.0]


def test_a_copy_cut_on_the_way_does_not_replace(box):
    box(listing())
    r = box(listing(t=2000.0), CUT="1")
    assert r.returncode == 1 and box.there() == [1000.0, 1000.0]
