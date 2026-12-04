import hashlib
import json

import env_provenance as EP

ENV = {"OT_A": "1", "OT_B": "2", "OT_PGCAP": "1", "OT_SIGNED_VIEW_SHA": "/x"}
ARGS = ["--a", "1", "--b", "0"]
CFG = "export OT_A = 1\nexport OT_PGCAP = 1\nexport OT_T = 450\n"
TILE_CFG = "export OT_A = 1\nexport OT_PGCAP = 1\nexport OT_T = 530\n"


def _ref(tmp_path, sub="x/kit-wave/s81/e/items/i/gen/i", **over):
    d = tmp_path / sub
    d.mkdir(parents=True, exist_ok=True)
    w = dict(schema=EP.SCHEMA, source="wave", die="s81", env=ENV, gen_args=ARGS, kit=str(d), config_ot=EP.config_ot(CFG))
    w.update(over)
    f = d / EP.RECORD
    f.write_text(json.dumps(w))
    return {"file": str(f), "sha256": hashlib.sha256(f.read_bytes()).hexdigest()}


def _case(tmp_path):
    env = {k: v for k, v in ENV.items() if k != "OT_SIGNED_VIEW_SHA"}
    return {"source": "tile-spec", "die": "s81", "item": "tile", "wave_env": ENV, "env": env, "wave_gen_args": ARGS,
            "gen_args": ["--a", "1"], "gen_args_why": "no landing ring in the tile", "config_diff": {"OT_T": "tile insertion"},
            "reference": _ref(tmp_path)}


def test_tile_spec_passes_on_a_real_wave_reference(tmp_path):
    ok, lines = EP.judge(_case(tmp_path), TILE_CFG)
    assert ok, lines


def _fails(rec, cfg=TILE_CFG):
    assert not EP.judge(rec, cfg)[0], rec


def test_env_changed_or_dropped(tmp_path):
    base = _case(tmp_path)
    _fails(dict(base, env=dict(base["env"], OT_A="9")))
    _fails(dict(base, env={"OT_A": "1"}))


def test_record_cannot_declare_its_own_plan_derived(tmp_path):
    base = _case(tmp_path)
    _fails(dict(base, env={"OT_A": "1"}, plan_derived=["OT_B", "OT_PGCAP"]))


def test_reference_must_be_a_wave_kit_record(tmp_path):
    base = _case(tmp_path)
    _fails(dict(base, reference=_ref(tmp_path, "loose/dir")))                       # not under kit-wave
    _fails(dict(base, reference=_ref(tmp_path, kit="/elsewhere/kit-wave/k")))       # copied record
    _fails(dict(base, reference=_ref(tmp_path, source="private-spec")))
    _fails(dict(base, reference=_ref(tmp_path, schema="x")))
    _fails(dict(base, reference=_ref(tmp_path, die="qc")))
    _fails(dict(base, die=None, reference=_ref(tmp_path, die=None)))
    _fails(dict(base, reference={"file": str(tmp_path / "missing"), "sha256": "0"}))
    good = _ref(tmp_path)
    _fails(dict(base, reference=dict(good, sha256="0" * 64)))
    _fails(dict(base, reference=good, wave_env={"OT_A": "9"}, env={"OT_A": "9"}))


def test_gen_args(tmp_path):
    base = _case(tmp_path)
    _fails(dict(base, gen_args=["--a", "0", "--b", "1"], gen_args_why=""))
    _fails(dict(base, gen_args=ARGS + ["--a"], gen_args_why=""))
    _fails(dict(base, wave_gen_args=["--a"]))


def test_config_mk_is_tied_to_the_reference(tmp_path):
    base = _case(tmp_path)
    _fails(dict(base, config_diff={}))
    _fails(base, TILE_CFG.replace("OT_PGCAP = 1", "OT_PGCAP = 0"))
    _fails(base, "export OT_A = 1\nexport OT_T = 530\n")                           # a wave export dropped
    _fails(base, None)
    _fails(dict(base, config_ot=EP.config_ot(TILE_CFG)), TILE_CFG + "export OT_T = 600\n")   # edited after the record


def test_hand_built_without_record_still_refused():
    assert not EP.judge(None, "", kit_path="/srv/x/gen/kit")[0]
