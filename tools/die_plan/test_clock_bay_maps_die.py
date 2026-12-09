import json

import clock_bay_maps_die as M


def test_the_counted_database_is_chosen_never_the_newer_one():
    cache = {"plans": {"a": {"die": "d", "signed_types": {"t": ["epyc2:/x/signoff.json SIGNED-NO-TAG", "epyc6:/y/s.json",
                                                                 "INDEX-CREDIT epyc2:/z"], "u": ["epyc6:/y/s.json"]}}}}
    r = M.signed_records(cache, "d")
    assert r == {"t": [("epyc2", "/x/signoff.json")], "u": []}
    # two records: the OLDER one is counted, a newer uncounted one exists
    c = [("h", "old", "o1", 10, "A" * 64, "r" * 64), ("h", "new", "o2", 11, "B" * 64, "s" * 64)]
    got = M.choose(c, {11}, ("A" * 64, "r" * 64))
    assert got["odb"] == "o1" and got["odb_sha256_counted"] == "A" * 64
    assert M.choose(c, {10, 11}, ("C" * 64, "t" * 64)) is None and M.choose([], set(), ("A" * 64, "r" * 64)) is None
    idx = {"agidock_index_tsv": "die\telement\tsize\nd\tt\t10\ne\tt\t11\n"}
    assert M.archived_sizes(idx, "d") == {"t": {10}}


def test_manifest_keeps_only_maps_that_match_their_status(tmp_path):
    sel = dict(die="d", plan="p", plan_sha256="s", types=3, jobs=[dict(type=t, host="h") for t in "abc"], missing={}, not_signed={})
    import hashlib
    (tmp_path / "a.json.gz").write_bytes(b"x")
    (tmp_path / "a.status.json").write_text(json.dumps(dict(verdict="OK", map_sha256=hashlib.sha256(b"x").hexdigest())))
    (tmp_path / "b.status.json").write_text(json.dumps(dict(verdict="FAIL", why="w")))
    assert M.manifest(tmp_path, sel, {"h": 0}) == 1
    m = json.loads((tmp_path / "MANIFEST.json").read_text())
    assert list(m["maps"]) == ["a"] and sorted(m["failed"]) == ["b", "c"]


def test_pull_copies_maps_and_status_files(tmp_path):
    import subprocess
    work, out = tmp_path / "w", tmp_path / "out"
    (work / "maps").mkdir(parents=True)
    out.mkdir()
    for f in ("a.json.gz", "a.status.json", "a.log"):
        (work / "maps" / f).write_text(f)
    local = lambda host, cmd, binary: subprocess.run(["bash", "-c", cmd], capture_output=True, check=True).stdout
    M.pull("h", work, out, local)
    assert sorted(p.name for p in out.iterdir()) == ["a.json.gz", "a.status.json"]
