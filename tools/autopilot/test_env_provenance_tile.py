import hashlib
import json

import env_provenance as EP


def _case(tmp_path):
    env = {"OT_A": "1", "OT_B": "2", "OT_SIGNED_VIEW_SHA": "/x"}
    ref = tmp_path / "wave.json"
    ref.write_text(json.dumps({"source": "wave", "env": env, "gen_args": ["--hold-ff-margin", "0", "--clock-landing", "f"]}))
    rec = {"source": "tile-spec", "die": "s81", "item": "tile", "wave_env": env, "env": {"OT_A": "1", "OT_B": "2"},
           "wave_gen_args": ["--hold-ff-margin", "0", "--clock-landing", "f"], "gen_args": ["--hold-ff-margin", "0"],
           "gen_args_why": "no landing ring in the tile",
           "reference": {"file": str(ref), "sha256": hashlib.sha256(ref.read_bytes()).hexdigest()}}
    return rec


def test_tile_spec_passes_on_the_reference_env(tmp_path):
    assert EP.judge(_case(tmp_path), "")[0]


def test_tile_spec_must_fail(tmp_path):
    base = _case(tmp_path)
    for change in (dict(env={"OT_A": "9", "OT_B": "2"}),                   # one env key changed
                   dict(env={"OT_A": "1"}),                                # one env key dropped
                   dict(reference=dict(base["reference"], sha256="0" * 64)),
                   dict(wave_env={"OT_A": "9"}, env={"OT_A": "9"}),        # hand-written "wave" env
                   dict(gen_args_why="")):
        assert not EP.judge(dict(base, **change), "")[0], change


def test_hand_built_without_record_still_refused():
    assert not EP.judge(None, "", kit_path="/srv/x/gen/kit")[0]
