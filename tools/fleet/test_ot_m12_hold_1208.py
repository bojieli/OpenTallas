"""OWNER 12-08 admission by routing layer: M9 free; M10+ old tech never; stack13 M10/M11 by exception list or probe mark"""
import os
import pathlib
import subprocess
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_m12_hold as H

BUILD = ["bash", "run_kit.sh", "route"]


def kit(tmp_path, layer, tech="stack13", name="unit_a"):
    k = tmp_path / ("%s_%d" % (tech, layer)) / name
    k.mkdir(parents=True)
    (k / "config.mk").write_text("export MAX_ROUTING_LAYER = M2\noverride export MAX_ROUTING_LAYER = M%d\noverride export TECH_LEF = /work/%s.lef\n" % (layer, tech))
    return str(k)


def allow(tmp_path, monkeypatch, *units):
    f = tmp_path / "exc.tsv"
    # the real file's layout (M11-EXC 12-17): unit is column 0.  This fixture used to put the unit in column 1, which is
    # how exceptions() came to read the LAYER column of the real file and grant no unit.
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n"
                 + "".join("%s\tM11\tx\tKV-AREA\tarm (not counted)\tKV\t-\n" % u for u in units))
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)


def test_m9_free_old_tech_never(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch, "unit_a")
    assert H.refusal(kit(tmp_path, 9, "stack14"), BUILD) == ""
    assert "not stack13" in H.refusal(kit(tmp_path, 10, "stack14"), BUILD)
    assert H.refusal(kit(tmp_path, 12, "stack14"), BUILD, env={"OT_LAYER_PROBE": "1"})


def test_stack13_m11_only_listed_units(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch, "unit_a")
    assert H.refusal(kit(tmp_path, 11), BUILD) == ""
    assert "EXCEPTIONS" in H.refusal(kit(tmp_path, 10, name="unit_b"), BUILD)
    assert "die PG" in H.refusal(kit(tmp_path, 12), BUILD)


def test_marked_probe_records_and_die_pass(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch)
    k = kit(tmp_path, 11)
    assert H.refusal(k, BUILD)
    assert H.refusal(k, ["python3", "signoff.py", "stage1"]) == "" and H.refusal(k, BUILD, die=True) == ""
    open(os.path.join(k, "LAYER_PROBE"), "w").close()
    assert H.refusal(k, BUILD) == ""


def test_die_lane_kits_are_not_block_builds(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch)
    assert H.m12_refusal("/srv/x/claude/DIE-QC/qc3/kit", BUILD) == ""      # the M10+ rules exempt die lanes (LAYER-DEFAULT: the low-stack rule does not, see test_ot_low_stack_hold)
    assert H.die_chain(None, ["bash", "/srv/x/claude/DIE-S81-KV/s81/run_kit.sh"])
    assert not H.die_chain("/srv/x/claude/S81-LEAF-ERR/t5/gen", BUILD)


# PROBE-EITHER 12-15: the marker check ran `ls KIT/LAYER_PROBE KIT/gen/*/LAYER_PROBE >/dev/null 2>&1 && echo '#OT_PROBE'`
# on the host.  `ls` exits non-zero when EITHER argument is missing, and a `gen/*/` glob that matches nothing is handed
# to `ls` as a literal, so only the kit shape carrying the file in BOTH places was ever read as marked: a kit correctly
# marked at its root with no gen/ level under it stayed HELD, and only OT_LAYER_PROBE=1 worked.  The hub-local read had
# the mirror defect -- it looked for the marker beside the FIRST config.mk it found and nowhere else.  Same lesson as
# PATHPICK 2026-10-18 / ROOT-2130 (`ls -d A B` in a $( ) pick): test each candidate on its own.
# Shape -> (markers to drop in, whether a gen/<run>/ level exists at all).
SHAPES = {
    "root marker, no gen level":   ([""], False),
    "root marker, gen level":      ([""], True),
    "one nested marker":           (["gen/r0"], True),
    "several nested markers":      (["gen/r0", "gen/r1"], True),
    "root and nested markers":     (["", "gen/r0"], True),
}


def probe_kit(tmp_path, name, markers, gen, layer=11, tech="stack13"):
    """a stack13 M11 kit of the named shape, with config.mk at its root"""
    k = tmp_path / name
    k.mkdir(parents=True)
    (k / "config.mk").write_text("override export MAX_ROUTING_LAYER = M%d\noverride export TECH_LEF = /w/%s.lef\n" % (layer, tech))
    if gen:
        for sub in ("gen/r0", "gen/r1"):
            (k / sub).mkdir(parents=True)
    for rel in markers:
        (k / rel / H.PROBE_FILE).write_text("")
    return str(k)


@pytest.mark.parametrize("shape", sorted(SHAPES))
def test_marker_at_either_level_admits_locally(tmp_path, monkeypatch, shape):
    """a kit marked at the root OR under any gen/<run>/ is a measurement run, whatever the other place holds"""
    allow(tmp_path, monkeypatch)
    markers, gen = SHAPES[shape]
    k = probe_kit(tmp_path, shape.replace(" ", "_").replace(",", ""), markers, gen)
    assert H.refusal(k, BUILD, env={}) == "", shape
    assert H.probe_marked(k) is True


def test_unmarked_kit_is_still_held(tmp_path, monkeypatch):
    """the fix must not admit a kit that carries no marker at all -- with or without a gen/ level"""
    allow(tmp_path, monkeypatch)
    for name, gen in (("bare", False), ("with_gen", True)):
        k = probe_kit(tmp_path, name, [], gen)
        why = H.refusal(k, BUILD, env={})
        assert "EXCEPTIONS" in why and "no LAYER_PROBE" in why, name
        assert H.probe_marked(k) is False


def host_ssh(hub_path, host_path):
    """an ssh that runs the real remote command through a real shell, against the host's copy of a kit the hub lacks"""
    def run(argv, capture_output=True, text=True, timeout=None):
        assert argv[0] == "ssh" and argv[-2] == "epyc8"
        return subprocess.run(["sh", "-c", argv[-1].replace(hub_path, host_path)],
                              capture_output=True, text=True)
    return run


@pytest.mark.parametrize("shape", sorted(SHAPES))
def test_marker_at_either_level_admits_on_a_host(tmp_path, monkeypatch, shape):
    """the same, read over ssh: the generated command is run by a real shell, so `ls`'s exit code cannot hide again"""
    allow(tmp_path, monkeypatch)
    markers, gen = SHAPES[shape]
    on_host = probe_kit(tmp_path, "host_" + shape.replace(" ", "_").replace(",", ""), markers, gen)
    hub = str(tmp_path / "absent" / "kit")                       # the hub has no copy: read_config must ask the host
    assert not os.path.exists(hub)
    run = host_ssh(hub, on_host)
    text, marked, where = H.read_config(hub, ["epyc8"], run)
    assert H.top_layer(text) == 11 and (marked, where) == (True, "epyc8"), shape
    assert H.refusal(hub, BUILD, hosts=["epyc8"], run=run, env={}) == "", shape


def test_unmarked_kit_on_a_host_is_still_held(tmp_path, monkeypatch):
    allow(tmp_path, monkeypatch)
    on_host = probe_kit(tmp_path, "host_bare", [], True)
    hub = str(tmp_path / "absent2" / "kit")
    run = host_ssh(hub, on_host)
    assert H.read_config(hub, ["epyc8"], run)[1] is False
    why = H.refusal(hub, BUILD, hosts=["epyc8"], run=run, env={})
    assert "EXCEPTIONS" in why and "no LAYER_PROBE" in why


@pytest.mark.parametrize("last", ["# regenerated by a patch script", "override export TECH_LEF = /w/stack13.lef"])
def test_marker_survives_a_config_without_final_newline(tmp_path, monkeypatch, last):
    """`cat config.mk` and the sentinel share one stream: an unterminated last line must not swallow the mark
    (or, when it is the TECH_LEF line, turn a marked kit into "not stack13")"""
    allow(tmp_path, monkeypatch)
    on_host = tmp_path / "host_nonl"
    on_host.mkdir()
    (on_host / "config.mk").write_text("override export MAX_ROUTING_LAYER = M11\noverride export TECH_LEF = /w/stack13.lef\n"
                                       + last)                     # no trailing newline
    (on_host / H.PROBE_FILE).write_text("")
    hub = str(tmp_path / "absent3" / "kit")
    run = host_ssh(hub, str(on_host))
    assert H.read_config(hub, ["epyc8"], run)[1] is True
    assert H.refusal(hub, BUILD, hosts=["epyc8"], run=run, env={}) == ""


def test_kit_path_glob_characters_are_literal(tmp_path):
    """only gen/*/ is a wildcard: a marked sibling never marks a kit whose name happens to glob-match it"""
    (tmp_path / "unitXa" / "gen" / "r0").mkdir(parents=True)
    (tmp_path / "unitXa" / H.PROBE_FILE).write_text("")
    (tmp_path / "unit[X]a" / "gen" / "r0").mkdir(parents=True)
    assert H.probe_marked(str(tmp_path / "unit[X]a")) is False
    assert H.probe_marked(str(tmp_path / "unitXa")) is True


def test_hold_says_where_the_marker_was_looked_for(tmp_path, monkeypatch):
    """a correctly-marked kit that is held must be visible as a contradiction, not a mystery"""
    allow(tmp_path, monkeypatch)
    k = probe_kit(tmp_path, "loud", [], True)
    why = H.refusal(k, BUILD, env={})
    assert os.path.join(k, H.PROBE_FILE) in why and os.path.join(k, "gen/*", H.PROBE_FILE) in why
    assert "checked local" in why and "OT_LAYER_PROBE=unset" in why
    # M12/M13 is refused for its own reason, and says the same so the lane knows a marker would have lifted it
    why12 = H.refusal(probe_kit(tmp_path, "loud12", [], True, layer=12), BUILD, env={})
    assert "die PG" in why12 and "no LAYER_PROBE" in why12
    # the mark itself is never inferred from a config.mk that merely quotes the sentinel
    assert H.probe_in("#OT_PROBE\n") and not H.probe_in("# see #OT_PROBE in ot_m12_hold.py\n")


# ---- OWNER 12-21: an arm row of basis OWNER-M11-UNROUTED is bound to its kit and 48 h like a provisional one
def with_placement(kitdir, body=b"place_macro u0 1 2 R0\n"):
    """a fixed macro placement file in the kit (the sha a bound row names) -> its sha256"""
    import hashlib
    (pathlib.Path(kitdir) / "macro_place.tcl").write_bytes(body)
    with open(pathlib.Path(kitdir) / "config.mk", "a") as fh:
        fh.write("export MACRO_PLACEMENT_TCL = /work/macro_place.tcl\n")
    return hashlib.sha256(body).hexdigest()


def unrouted_row(unit, kitdir, expires, basis="basis=OWNER-M11-UNROUTED", sha=None):
    reason = "%s ref=OWNER 12-21 (x); coord-ref C [bind kit=%s sha=%s expires=%s]" % (basis, kitdir, sha or "a" * 64, expires)
    return "%s\tM11\t%s\tTF\tarm (not counted; %s)\tKV\t-\n" % (unit, reason, basis)


def test_an_unrouted_arm_row_grants_its_bound_kit_only_and_only_until_it_expires(tmp_path, monkeypatch):
    import time
    k = kit(tmp_path, 11, name="unit_u")
    other = kit(tmp_path / "elsewhere", 11, name="unit_u")
    sha = with_placement(k)
    with_placement(other)                                                              # the same placement: only the bound kit dir differs
    f = tmp_path / "exc.tsv"
    now = time.time()
    exp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now + 47 * 3600))
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + unrouted_row("unit_u", k, exp, sha=sha))
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    assert H.refusal(k, BUILD, env={}) == ""                                          # the bound kit starts
    assert H.refusal(other, BUILD, env={}).startswith("HELD")                         # the same unit name on another kit does not
    rows = H.exception_rows(str(f), now)
    assert [r["unit"] for r in rows] == ["unit_u"] and rows[0]["provisional"] is True and rows[0]["counted"].startswith("arm")
    assert H.exception_rows(str(f), now + 49 * 3600) == []                            # expired: nothing


def test_an_unrouted_arm_row_without_a_bind_or_with_a_far_expiry_grants_nothing(tmp_path, monkeypatch):
    import time
    k = kit(tmp_path, 11, name="unit_u")
    f = tmp_path / "exc.tsv"
    far = "2099-01-01T00:00:00Z"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n" + unrouted_row("unit_u", k, far)
                 + "unit_v\tM11\tbasis=OWNER-M11-UNROUTED ref=OWNER 12-21 no bind\tTF\tarm (not counted; basis=OWNER-M11-UNROUTED)\tKV\t-\n")
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    assert H.exception_rows(str(f), time.time()) == []


def test_the_held_text_names_the_kits_own_sha_even_without_a_row_1223(tmp_path, monkeypatch):
    k = kit(tmp_path, 11, name="unit_n")
    sha = with_placement(k)
    f = tmp_path / "exc.tsv"
    f.write_text("# unit\tlayer\treason\towner\tcounted\tdie\tdb_sha12\n")
    monkeypatch.setattr(H, "EXCEPTIONS", str(f))
    monkeypatch.delenv("OT_LAYER_PROBE", raising=False)
    why = H.refusal(k, BUILD, env={})
    assert why.startswith("HELD") and sha in why, why
    k2 = kit(tmp_path / "x", 11, name="unit_m")                                         # no placement file: says so
    assert "unreadable" in H.refusal(k2, BUILD, env={})
