"""KV-PV-STRAP 12-16: a kit whose views are a symlink farm (land_slots.json, face_guard.json, display/plan_pins.json are links into a shared dir).
The drain hashes every listed file through its links; the record streams must ship the link TARGETS (tar -h), else the store holds dangling
links and the export fails 'sha mismatch on AGIdock'.  A link loop still fails loudly (never a silent partial unit)."""
import hashlib, json, os, stat, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'die_plan'))
import auto_export as AE  # noqa: E402


def fake(tmp, name):
    """a stand-in for `ssh host CMD` / the AGIdock ssh: runs the last argument with bash, locally"""
    p = tmp / name
    p.write_text('#!/bin/bash\neval "${@: -1}"\n')
    p.chmod(p.stat().st_mode | stat.S_IEXEC)
    return [str(p)]


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def farm(tmp):
    shared = tmp / 'shared_views'
    shared.mkdir()
    for f, body in (('land_slots.json', '{"slots": [1, 2, 3]}'), ('face_guard.json', '{"faces": "ok"}'), ('plan_pins.json', '{"pins": 42}')):
        (shared / f).write_text(body)
    kit = tmp / 'kit'
    sod = kit / 'stage1_bf_1'
    sod.mkdir(parents=True)
    (sod / 'signoff.json').write_text(json.dumps(dict(profile='stage1', tier='ROUTED')))
    for f in ('land_slots.json', 'face_guard.json'):
        os.symlink(shared / f, kit / f)
    view = kit / 'view'
    view.mkdir()
    os.symlink(shared / 'plan_pins.json', view / 'plan_pins.json')
    return kit, sod, view


def unit(kit, sod, view):
    files = [(str(sod), 'signoff.json'), (str(kit), 'land_slots.json'), (str(kit), 'face_guard.json')]
    disp = [(str(view), 'plan_pins.json')]
    return dict(die='kv', element='e', unit='e__ax_0', record='r' * 64, host='h', signoff=str(sod / 'signoff.json'), odb_sha='d' * 64, odb_size=1,
                files=files, shas={f: sha(os.path.join(d, f)) for d, f in files}, display=disp,
                display_shas={f: sha(os.path.join(d, f)) for d, f in disp})


def test_agi_meta_stream_ships_link_targets(tmp_path, monkeypatch):
    kit, sod, view = farm(tmp_path)
    agi = tmp_path / 'agi'
    agi.mkdir()
    monkeypatch.setattr(AE, 'SSH', fake(tmp_path, 'fake_ssh'))
    monkeypatch.setattr(AE, 'AGI', fake(tmp_path, 'fake_agi'))
    monkeypatch.setattr(AE, 'AGI_ROOT', str(agi))
    assert AE.export_agi_meta(unit(kit, sod, view)) is None
    out = agi / 'kv' / 'e__ax_0'
    for f in ('land_slots.json', 'face_guard.json', 'display/plan_pins.json'):
        assert not (out / f).is_symlink() and (out / f).is_file(), f
    assert json.loads((out / 'display' / 'plan_pins.json').read_text()) == {'pins': 42}


def test_a_link_loop_fails_the_stream_loudly(tmp_path, monkeypatch):
    kit, sod, view = farm(tmp_path)
    os.symlink(kit / 'loop_b.json', kit / 'loop_a.json')
    os.symlink(kit / 'loop_a.json', kit / 'loop_b.json')
    u = unit(kit, sod, view)
    u['files'].append((str(kit), 'loop_a.json'))
    u['shas']['loop_a.json'] = 'e' * 64
    agi = tmp_path / 'agi'
    agi.mkdir()
    monkeypatch.setattr(AE, 'SSH', fake(tmp_path, 'fake_ssh'))
    monkeypatch.setattr(AE, 'AGI', fake(tmp_path, 'fake_agi'))
    monkeypatch.setattr(AE, 'AGI_ROOT', str(agi))
    err = AE.export_agi_meta(u)
    assert err and err.startswith('stream failed')
    assert not (agi / 'kv' / 'e__ax_0').exists()             # never renamed into place


def test_every_record_stream_dereferences():
    src = Path(AE.__file__).read_text()
    assert src.count('host_tar(d, fs)') >= 4
    assert "tar cf -" not in src
    assert AE.host_tar('/a b', ['x.json']) == "nice -n 10 tar chf - -C '/a b' x.json"


def test_probe_lists_only_file_link_targets(tmp_path):
    """the selection that bounds tar -h: a linked directory and a link loop in a view dir are never listed (os.path.isfile through the link)"""
    kit, sod, view = farm(tmp_path)
    big = tmp_path / 'big_dir'
    (big / 'deep').mkdir(parents=True)
    (big / 'deep' / 'x.png').write_bytes(b'p')
    os.symlink(big, view / 'linked_dir')
    os.symlink(view / 'l2.png', view / 'l1.png')
    os.symlink(view / 'l1.png', view / 'l2.png')
    base = kit / 'run' / 'results' / 'asap7' / 'dp_x' / 'base'
    base.mkdir(parents=True)
    odb = base / '6_final.odb'
    odb.write_bytes(b'o' * (2 << 20))
    db = sha(odb)
    rec = dict(profile='stage1', tier='ROUTED', verdict='NOT SIGNED', name='dp_x', inputs=dict(kit=str(kit), odb=str(odb), odb_sha256=db),
               checks=dict(drc=dict(count=0, source='5_2_route.json'), short_scan=dict(verdict='PASS', shorts=0, odb_sha256=db),
                           pg_connectivity=dict(verdict='PASS')))
    (sod / 'signoff.json').write_text(json.dumps(rec))
    e = dict(os.environ, HOME=str(tmp_path / 'home'))
    r = subprocess.run([sys.executable, '-I', '-', 'stage1', json.dumps(dict(paths=[str(kit)]))], input=AE.PROBE, text=True,
                       capture_output=True, env=e, check=True)
    u, = [json.loads(x) for x in r.stdout.splitlines() if x.startswith('{')]
    assert 'err' not in u, u
    listed = [f for _d, f in u['files']] + [f for _d, f in u['display']]
    assert 'land_slots.json' in listed and 'face_guard.json' in listed
    assert not [f for f in listed if 'linked_dir' in f or 'l1.png' in f or 'l2.png' in f], listed
