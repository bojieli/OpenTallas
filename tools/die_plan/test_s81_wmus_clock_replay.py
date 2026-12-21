from hashlib import sha256

import pytest

import s81_wmus_clock_replay as replay


def sha(data):
    return sha256(data).hexdigest()


def test_route_geometry_matches_four_measured_bodies():
    expected = {
        "clk_c0": "864735f7281273c6d15efed1f7936eb367cfbe7587889a70dc74142f1aa1255a",
        "clk_c3": "734cbfb07ff7b3ee19d367a93213d4731267f6251dfc2977e8d18b7968efe870",
        "clk_c6": "a18e6a392bed358bd24de9c6ee529b1b467512eaa22d70ecada4ab4b5ccfd0f2",
        "clk_c9": "b491fa9dcb370bd61179302cc7719b8101bdb7eb75936329639c7bbeb0090845",
    }
    assert {name: sha(replay.route(name)) for name in replay.CLOCKS} == expected


@pytest.fixture
def sample(tmp_path, monkeypatch):
    odb = tmp_path / "source.odb"
    control = tmp_path / "source.def"
    views = tmp_path / "views"
    views.mkdir()
    out = tmp_path / "candidate.def"
    odb.write_bytes(b"fake database")
    monkeypatch.setattr(replay, "DONOR", replay.digest(odb))
    f = views / "one.lef"
    f.write_bytes(b"test")
    monkeypatch.setattr(replay, "VIEWS", {f.name: replay.digest(f)})
    old = b"      + ROUTED M6 ( 0 0 )\n      NEW M7 ( 0 0 ) ;\n"
    headers = []
    for i, k in enumerate(replay.CLOCKS):
        headers.append(f"    - {k} ( PIN {k} ) ( u_bound.u_u_ln{i} ck[0] ) + USE CLOCK\n".encode())
        monkeypatch.setitem(replay.CLOCKS, k, (replay.CLOCKS[k][0], sha(old)))
    suffix = b"    - other ( PIN a ) ( u b ) ;\nEND NETS\n"
    source = b"".join(line + old for line in headers) + suffix
    result = b"".join(line + replay.route(k) for line, k in zip(headers, replay.CLOCKS)) + suffix
    control.write_bytes(source)
    monkeypatch.setattr(replay, "CONTROL", sha(source))
    monkeypatch.setattr(replay, "UNCHANGED", sha(b"".join(headers) + suffix))
    monkeypatch.setattr(replay, "CANDIDATE", sha(result))
    return (odb, control, views, out), result


def test_only_wires_changed_and_source_retained(sample):
    args, expected = sample
    original = args[1].read_bytes()
    replay.replay(*args)
    assert args[-1].read_bytes() == expected
    assert args[1].read_bytes() == original
    with pytest.raises(FileExistsError):
        replay.replay(*args)
    assert args[-1].read_bytes() == expected


@pytest.mark.parametrize("before,after", [
    (b"M6", b"M5"),
    (b"clk_c3", b"clk_c6"),
    (b"clk_c0", b"clk_c8"),
    (b"ck[0]", b"ck[1]"),
    (b"u_bound", b"u_BAD"),
    (b"other", b"alter"),
])
def test_rejects_route_or_endpoint_drift(sample, before, after):
    args, _ = sample
    args[1].write_bytes(args[1].read_bytes().replace(before, after))
    with pytest.raises(ValueError):
        replay.replay(*args)
    assert not args[-1].exists()


@pytest.mark.parametrize("bad", ["database", "missing", "extra", "stale", "candidate"])
def test_no_publish_on_mismatch(sample, monkeypatch, bad):
    args, _ = sample
    odb, _, views, out = args
    if bad == "database":
        odb.write_bytes(b"edited")
    elif bad == "extra":
        (views / "bad.lef").write_bytes(b"extra")
    elif bad == "missing":
        (views / "one.lef").unlink()
    elif bad == "stale":
        (views / "one.lef").write_bytes(b"old")
    else:
        monkeypatch.setattr(replay, "CANDIDATE", "0" * 64)
    with pytest.raises(ValueError):
        replay.replay(*args)
    assert not out.exists()
