import json
from pathlib import Path

import pytest

import extract as E


def test_receiver_is_derived_from_the_link_codec():
    assert E.derive_receiver("v1") == {"OBS1_COMPAT": 1}


def test_legacy_only_receiver_against_v1_link_is_refused():
    with pytest.raises(ValueError, match="C-XDIE-ABI-MISMATCH"):
        E.check_link("v1", {"status_rx_accepts": ["legacy"]})


def test_committed_input_is_consistent():
    d = json.loads((Path(__file__).parent / "sys_c-input.json").read_text())
    link, leaf = d["links"][0], d["types"][0]["leaf_params"][0]
    assert leaf["params"] == E.derive_receiver(link["status_codec"])
    assert int(link["rx_params_bound"]["OBS1_COMPAT"]) == leaf["params"]["OBS1_COMPAT"]
