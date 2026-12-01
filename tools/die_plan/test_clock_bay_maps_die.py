import json

import clock_bay_maps_die as M


def test_records_choice_prefers_archived_then_newest():
    cache = {"plans": {"a": {"die": "d", "signed_types": {"t": ["epyc2:/x/signoff.json SIGNED-NO-TAG", "epyc6:/y/s.json",
                                                                 "INDEX-CREDIT epyc2:/z"], "u": ["epyc6:/y/s.json"]}}}}
    r = M.signed_records(cache, "d")
    assert r == {"t": [("epyc2", "/x/signoff.json")], "u": []}
    c = [("h", "r1", "o1", 10, 5.0), ("h", "r2", "o2", 11, 9.0)]
    assert M.choose(c, {10})["odb"] == "o1" and M.choose(c, {10})["archived"]
    assert M.choose(c, set())["odb"] == "o2" and M.choose([], set()) is None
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
