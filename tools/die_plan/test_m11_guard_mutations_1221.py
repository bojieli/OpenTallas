"""MUTATION-CHECK-1221 (COORD): guards of the M11-exception path that stayed green when removed.  Every test names the condition it holds and fails
when that condition is dropped from the source (the mutation is in the PR text).  #431 legacy_m12_arm first clause, #427 relay_final / counted_args."""
import pytest

from test_m11_exception import env, X, refused  # noqa: F401  (env: fixture of the pair)
from test_m11_exception_provisional import prov  # noqa: F401
from test_m11_legacy_m12 import PIN, pair, preview  # noqa: F401


@pytest.fixture
def base(pair, capsys):
    """(exceptions path, rows, the exact dry row, its kit): legacy_m12_arm on them is the positive case"""
    f = preview(pair, capsys)
    row = f.read_text().removeprefix("DRY-RUN ").rstrip("\n").split("\t")
    rows = X._rows_of(X._read(pair[2]))
    return str(pair[2]), rows, row, X.HOLD.parse_bind(row[2])["kit"]


def legacy(base, row=None, pin=PIN):
    path, rows, good, _ = base
    return X.legacy_m12_arm(path, rows, list(good if row is None else row), pin, True, None)


def test_first_clause_positive(base):
    assert legacy(base)[0] == base[2][0]


def _with(base, **cols):
    row = list(base[2])
    for k, v in cols.items():
        row[int(k[1:])] = v
    return row


def _kit(base, kit):
    row = list(base[2])
    row[2] = row[2].replace(base[3], kit)
    return row


@pytest.mark.parametrize("name", ["pin_not_64_hex", "layer_not_M11", "not_provisional_text", "die_empty", "die_dash", "db_given", "unit_not_arm",
                                  "arm_equals_type_masked_by_tokens", "tokens_not_arm_type", "kit_not_normalised"])
def test_each_clause_of_the_first_legacy_validation_refuses(base, name):
    pin, row, kit = PIN, None, base[3]
    arm, typ = X.Path(kit).parent.parent.name, X.Path(kit).name
    if name == "pin_not_64_hex":
        pin = PIN[:12]
    elif name == "layer_not_M11":
        row = _with(base, c1="M12")
    elif name == "not_provisional_text":
        row = _with(base, c4="arm (not counted)")
    elif name == "die_empty":
        row = _with(base, c5="")
    elif name == "die_dash":
        row = _with(base, c5="-")
    elif name == "db_given":
        row = _with(base, c6="a" * 12)
    elif name == "unit_not_arm":
        row = _with(base, c0="otherarm")
    elif name == "arm_equals_type_masked_by_tokens":
        same = kit.replace("/%s/gen/%s" % (arm, typ), "/%s/gen/%s" % (typ, typ))
        row = _kit(base, same)
        row[0] = typ
    elif name == "tokens_not_arm_type":
        row = _kit(base, kit.replace("/%s/gen/" % arm, "/run/gen/"))
        row[0] = "run"
    elif name == "kit_not_normalised":
        row = _kit(base, kit + "/")                    # same tokens, same arm and type: only normpath(kit) != kit tells
    with pytest.raises(X.Refused) as e:
        legacy(base, row, pin)
    assert e.value.code == "LEGACY" and "need a full OLD-STACK SHA256" in str(e.value)


# ---- #427 relay_final: the first line, each condition on its own (the relay test never relays to the source host, to no host, or for another unit)
class FakeFs:
    def __init__(self, host):
        self.host = host
        self.asked = []

    def sha256(self, path):
        self.asked.append(path)
        return None                  # the first digest check then refuses with the "identical" message: the host / unit line was passed

    def read(self, path):
        raise AssertionError("not reached")


KIT = "/r/arm/gen/unit_a"


@pytest.mark.parametrize("name,src,dst,unit", [
    ("relay_to_the_same_host", "epyc14", "epyc14", "unit_a"),
    ("relay_to_no_host", "epyc14", "", "unit_a"),
    ("unit_is_not_the_kit_name", "epyc14", "dest", "other_unit"),
])
def test_relay_needs_another_host_and_the_exact_unit(monkeypatch, name, src, dst, unit):
    monkeypatch.setattr(X, "placed_db", lambda kit: "/r/arm/gen/unit_a/run/6_final.odb")
    s, d = FakeFs(src), FakeFs(dst)
    with pytest.raises(X.Refused) as e:
        X.relay_final(s, d, FakeFs("hub"), KIT, "/log", "/mp", unit, "S81")
    assert e.value.code == "RELAY" and "need a different destination host and the exact kit unit" in str(e.value)
    assert s.asked == [] and d.asked == []          # nothing was hashed on either side before the refusal (the source is hashed first: this is the check that tells)


def test_relay_first_line_passes_a_different_host_and_the_exact_unit(monkeypatch):
    monkeypatch.setattr(X, "placed_db", lambda kit: "/r/arm/gen/unit_a/run/6_final.odb")
    with pytest.raises(X.Refused) as e:
        X.relay_final(FakeFs("epyc14"), FakeFs("dest"), FakeFs("hub"), KIT, "/log", "/mp", "unit_a", "S81")
    assert "source and destination need identical" in str(e.value)
