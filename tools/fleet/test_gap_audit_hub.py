"""GAP-AUDIT ledger-path contract (1216).

These are CONTRACT assertions, not a snapshot of one spelling: they import a COPY of each script from a tmp directory (so __file__ is the copy)
and check where the module says its ledgers live, whatever the expression that builds the path.  A copy of the script sitting anywhere (the frozen
~/grt_tooling_run/lanes/GAP-AUDIT copy is the real case) must still read and write the one hub directory.  The hub need not exist: paths only.
"""
import importlib.util
import re
from pathlib import Path

import pytest

FLEET = Path(__file__).resolve().parent
HUB_DEFAULT = Path("/srv/opentallas-scratch2/claude/hub-coord/lanes/GAP-AUDIT")


def _load(name, tmp_path, monkeypatch, env=None):
    # an empty HOME so the ~/coord fallback never contributes: the default must be the absolute hub path on any host
    home = tmp_path / "emptyhome"
    home.mkdir(exist_ok=True)
    monkeypatch.setenv("HOME", str(home))
    copydir = tmp_path / "stray"
    copydir.mkdir(exist_ok=True)
    dst = copydir / (name + ".py")
    dst.write_text((FLEET / (name + ".py")).read_text())
    if env is None:
        monkeypatch.delenv("OT_GAP_AUDIT_DIR", raising=False)
    else:
        monkeypatch.setenv("OT_GAP_AUDIT_DIR", str(env))
    spec = importlib.util.spec_from_file_location("%s_copy_%d" % (name, id(tmp_path)), dst)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert Path(mod.__file__).parent == copydir
    return mod, copydir


def _inside(p, d):
    p, d = Path(p).resolve(), Path(d).resolve()
    return p == d or d in p.parents


@pytest.mark.parametrize("fname", ["owner_override.tsv", "GAP-UNITS.tsv", "BLOCKERS.dry.tsv", "prev_units.tsv", "first_seen.tsv",
                                   "ROUTE-CONTAINERS.txt", "retired_units.tsv", "live_lanes.txt", "class_notes.tsv", "die_rows.tsv"])
def test_audit_paths_are_hub_not_script_dir(tmp_path, monkeypatch, fname):
    mod, copydir = _load("gap_audit", tmp_path, monkeypatch)
    target = mod.HUB / fname
    assert not _inside(target, copydir)
    assert target == HUB_DEFAULT / fname
    assert mod.RAW == HUB_DEFAULT / "raw"
    assert not _inside(mod.RAW, copydir)


def test_audit_env_override_redirects_reads_and_writes(tmp_path, monkeypatch):
    other = tmp_path / "dryrun"
    other.mkdir()
    mod, copydir = _load("gap_audit", tmp_path, monkeypatch, env=other)
    assert mod.HUB == other.resolve()
    assert mod.HUB / "owner_override.tsv" == other.resolve() / "owner_override.tsv"
    assert mod.HUB / "GAP-UNITS.tsv" == other.resolve() / "GAP-UNITS.tsv"
    assert mod.RAW == other.resolve() / "raw"
    assert mod.HUB != HUB_DEFAULT


def test_collect_raw_dir_is_hub_and_env_redirects(tmp_path, monkeypatch):
    mod, copydir = _load("gap_collect", tmp_path, monkeypatch)
    assert mod.HUB == HUB_DEFAULT and not _inside(mod.HUB / "raw", copydir)
    assert mod.HUB / "host_probe.sh" == HUB_DEFAULT / "host_probe.sh"
    assert mod.HUB_ABS == str(HUB_DEFAULT)
    other = tmp_path / "dryrun"
    other.mkdir()
    mod2, _ = _load("gap_collect", tmp_path, monkeypatch, env=other)
    assert mod2.HUB / "raw" == other.resolve() / "raw"


@pytest.mark.parametrize("name", ["gap_audit", "gap_collect"])
def test_no_script_relative_ledger_reference(name):
    src = (FLEET / (name + ".py")).read_text()
    bad = [ln for ln in src.splitlines() if re.search(r"\bHERE\s*(\.parent\s*)?/", ln)]
    assert not bad, "script-relative ledger path reintroduced: %r" % bad
    uses = [ln for ln in src.splitlines() if "__file__" in ln and not ln.startswith("HERE =")]
    assert not uses, uses


@pytest.mark.parametrize("name", ["gap_audit", "gap_collect"])
def test_stale_real_coord_directory_is_never_chosen(tmp_path, monkeypatch, name):
    """The exact regression: ~/coord is a REAL stale directory (other hosts) and the absolute hub path is absent."""
    mod, _ = _load(name, tmp_path, monkeypatch)
    stale = tmp_path / "home2" / "coord" / "lanes" / "GAP-AUDIT"
    stale.mkdir(parents=True)
    (stale / "owner_override.tsv").write_text("stale\n")
    monkeypatch.setenv("HOME", str(tmp_path / "home2"))
    monkeypatch.setattr(mod, "HUB_ABS", str(tmp_path / "no-such-hub"))
    got = mod.hub_dir()
    assert not _inside(got, stale) and got == tmp_path / "no-such-hub"
    assert not got.exists()


@pytest.mark.parametrize("name", ["gap_audit", "gap_collect"])
def test_coord_symlink_into_hub_coord_is_accepted(tmp_path, monkeypatch, name):
    mod, _ = _load(name, tmp_path, monkeypatch)
    real = tmp_path / "srv" / "hub-coord" / "lanes" / "GAP-AUDIT"
    real.mkdir(parents=True)
    home = tmp_path / "home3"
    home.mkdir()
    (home / "coord").symlink_to(tmp_path / "srv" / "hub-coord")
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.setattr(mod, "HUB_ABS", str(tmp_path / "no-such-hub"))
    assert mod.hub_dir() == real.resolve()


@pytest.mark.parametrize("name", ["gap_audit", "gap_collect"])
def test_import_never_raises_without_any_hub(tmp_path, monkeypatch, name):
    mod, _ = _load(name, tmp_path, monkeypatch)  # empty HOME, hub may be absent: import must still succeed
    assert isinstance(mod.HUB, Path)


def test_audit_main_refuses_when_hub_missing(tmp_path, monkeypatch):
    mod, _ = _load("gap_audit", tmp_path, monkeypatch, env=tmp_path / "absent")
    monkeypatch.setattr("sys.argv", ["gap_audit.py", "--dry"])
    with pytest.raises(SystemExit) as e:
        mod.main()
    assert "absent" in str(e.value)
