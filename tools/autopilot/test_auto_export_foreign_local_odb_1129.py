"""FLEET-OPS-R5 11-29 (COORD, job 38ac7c6f1e1c): the host probe accepts a record written by another host when its final DB is local, inside the record's own
kit, not newer than the record, and (when the record carries a DB sha256) matches it; a record whose DB is not local, is elsewhere, is a symlink, was
rewritten after the record, or does not match the carried sha stays skipped as 'record of host ... (copy)'.  Same rule as the delete guard's sealed return
(ot_delete_guard.own_signed_records): abs path, 6_final.odb, no symlink, local file, inside the tree."""
import hashlib, json, os, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
sys.path.insert(0, str(HERE.parent / 'fleet'))
import auto_export as AE  # noqa: E402

ODB = b'\1' * (2 << 20)


def build(tmp, host='other-host', carried=None, odb_inside=True, odb_present=True, newer=False, symlink=False):
    kit = tmp / 'claude' / 'kw' / 'items' / 'slice_x' / 'attempt_4' / 'gen' / 'slice_x'
    base = (kit if odb_inside else tmp / 'elsewhere') / 'run' / 'base'
    base.mkdir(parents=True)
    so = kit / 'signoff' / 'signoff.json'
    so.parent.mkdir(parents=True)
    odb = base / '6_final.odb'
    if odb_present:
        if symlink:
            real = tmp / 'real.odb'; real.write_bytes(ODB); odb.symlink_to(real)
        else:
            odb.write_bytes(ODB)
    inputs = dict(odb=str(odb), kit=str(kit))
    if carried:
        inputs['odb_sha256'] = carried
    rec = dict(name='x', generated='2026-11-17T00:00:00+00:00', host=host, profile='minimal', verdict='SIGNED', inputs=inputs,
               checks=dict(setup_tt=dict(wns_ps=-1.0), hold_ff=dict(wns_ps=0.0)))
    so.write_text(json.dumps(rec))
    t = 1_700_000_000
    os.utime(so, (t, t))
    if odb_present and not symlink:
        os.utime(odb, (t + 100, t + 100) if newer else (t - 100, t - 100))
    return so, odb


def probe_unit(tmp, so):
    home = tmp / 'home'
    spool = home / AE.SPOOL_REL
    spool.mkdir(parents=True, exist_ok=True)
    (spool / 'a.json').write_text(json.dumps(dict(signoff=str(so))))
    r = subprocess.run([sys.executable, '-I', '-', 'spool', '{}'], input=AE.PROBE, text=True, capture_output=True,
                       env=dict(os.environ, HOME=str(home)), check=True)
    return [json.loads(l) for l in r.stdout.splitlines() if l.startswith('{')][0]


def test_foreign_host_record_with_local_odb_is_accepted(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_EXPORT_KIT_BINDING', '0')      # not about the kit binding files (test_auto_export_kit_binding_1221)
    so, odb = build(tmp_path)
    u = probe_unit(tmp_path, so)
    assert 'err' not in u and u['copy_of'] == 'other-host' and u['odb'] == str(odb.resolve())


def test_carried_sha_matching_is_accepted_and_mismatch_is_skipped(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_EXPORT_KIT_BINDING', '0')      # not about the kit binding files (test_auto_export_kit_binding_1221)
    good = hashlib.sha256(ODB).hexdigest()
    so, _ = build(tmp_path / 'a', carried=good)
    assert 'err' not in probe_unit(tmp_path / 'a', so)
    so, _ = build(tmp_path / 'b', carried='0' * 64)
    assert 'record of host other-host (copy)' in probe_unit(tmp_path / 'b', so)['err']


def test_foreign_record_without_local_valid_odb_is_still_skipped(tmp_path):
    for i, kw in enumerate((dict(odb_present=False), dict(odb_inside=False), dict(newer=True), dict(symlink=True))):
        d = tmp_path / str(i)
        so, _ = build(d, **kw)
        assert 'record of host other-host (copy)' in probe_unit(d, so)['err'], kw


def test_probe_rule_equals_guard_sealed_return_rule(tmp_path, monkeypatch):
    monkeypatch.setenv('OT_EXPORT_KIT_BINDING', '0')      # not about the kit binding files (test_auto_export_kit_binding_1221)
    """same accept/reject on the structural cases the guard decides (own_signed_records, foreign host record)"""
    import ot_delete_guard as g
    for i, kw in enumerate((dict(), dict(odb_present=False), dict(odb_inside=False), dict(symlink=True))):
        d = tmp_path / str(i)
        so, _ = build(d, **kw)
        kit = so.parent.parent
        guard_sees = bool(g.own_signed_records(str(kit), host='this-host'))
        assert guard_sees == ('err' not in probe_unit(d, so)), kw
