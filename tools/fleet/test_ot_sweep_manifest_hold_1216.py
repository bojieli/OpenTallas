"""DISK-EPYC10 12-16 (COORD): at 12:12:28 UTC the hourly `ot_sweep --apply` on epyc10 deleted /srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4 -- the
kv3_hg_v3 T4 arm kit, whose container had exited minutes earlier -- and the lane lost the post-mortem: the sweep wrote NO delete manifest, so the only
trace was a bare path line in ~/.local/state/ot-sweep/log.jsonl.  Two rules here: every applied delete writes the per-file manifest ot-delete writes,
and the kit of an ot-run unit that died less than OT_SWEEP_DEAD_UNIT_HOLD_S (4 h) ago is refused."""
import gzip, hashlib, json, os, re, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ot_delete_guard as G
import ot_status as ST
import pytest
import ot_sweep as S

BODY = b"STAGE 1 route rc=21\n"
INCIDENT_DIR = "/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3/work/gen/kv3_hg_v3"
INCIDENT_LOG = "/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4/kv3_hg_v3/launch.log"
INCIDENT_UNIT = "oth-ubuntu-3883674-1797397249"


def sweep_root(monkeypatch, tmp_path, entries=("v3T4",)):
    """a scratch claude root with one lane and its entries, every other sweep rule out of the way (as test_ot_sweep.py)"""
    import pre_delete_export as PX
    monkeypatch.setenv("OT_SWEEP_MIN_MB", "0")
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "manifests"))
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", "0")        # off unless the case under test turns it on
    monkeypatch.setattr(G, "RECENT_MIN", 0)
    monkeypatch.setattr(G, "container_mount_text", lambda timeout=8: "")
    monkeypatch.setattr(G, "live_text", lambda *a, **k: "")
    monkeypatch.setattr(PX, "record", lambda p: None)
    root = str(tmp_path / "srv" / "x" / "y" / "claude")
    for e in entries:
        os.makedirs(os.path.join(root, "KV-OVF-hg", e, "kv3_hg_v3", "work"))
        open(os.path.join(root, "KV-OVF-hg", e, "kv3_hg_v3", "launch.log"), "wb").write(BODY)
    return root


def manifests(tmp_path):
    out = []
    for d, _dn, fn in os.walk(tmp_path / "manifests"):
        out += [os.path.join(d, f) for f in sorted(fn) if f.endswith(".jsonl.gz")]
    return sorted(out)


def log_lines(path):
    return [json.loads(x) for x in open(path).read().splitlines() if x]


def status_record(tmp_path, cmd, log="", t_end=None, t_start=None, kind="run", name="otrun-civil-redfish-3883674", age_s=1800.0, state="done"):
    """one ot_status record as ot-run writes it, aged like a unit that ended age_s ago (the record is rewritten at the end, so its mtime is that moment)"""
    d = str(tmp_path / "ot-status")
    os.makedirs(d, exist_ok=True)
    now = time.time()
    rec = {"schema": ST.SCHEMA, "kind": kind, "name": name, "unit": INCIDENT_UNIT, "host": "civil-redfish", "pid": 3883674, "lane": "KV-OVF-hg",
           "cmd": cmd, "log": log, "t_start": now - 7200 if t_start is None else t_start, "state": state, "rc": 21,
           "t_end": now - age_s if t_end is None else t_end}
    if state == "running":
        rec.pop("rc"), rec.pop("t_end")      # ot_status writes state=running at start; a hard-killed client never rewrites it (no rc, no t_end)
    p = os.path.join(d, name + ".json")
    with open(p, "w") as f:
        json.dump(rec, f)
    os.utime(p, (now - age_s, now - age_s))
    return p


# ---------------------------------------------------------------- CHANGE 1: the delete manifest

def test_manifest_is_written_for_a_swept_entry(monkeypatch, tmp_path):
    root = sweep_root(monkeypatch, tmp_path)
    logf = str(tmp_path / "sweep.jsonl")
    S.main(["--roots", root, "--log", logf, "--apply"])
    kit = os.path.join(root, "KV-OVF-hg", "v3T4")
    assert not os.path.exists(kit)
    mf = manifests(tmp_path)
    assert len(mf) == 1 and "-ot-sweep-" in os.path.basename(mf[0])
    lines = [json.loads(x) for x in gzip.open(mf[0], "rt").read().splitlines()]
    assert lines[0]["tool"] == "ot-sweep" and lines[0]["tree"] == kit and lines[0]["schema"]
    body = {x["p"]: x for x in lines[1:-1] if "p" in x}
    assert body["kv3_hg_v3/launch.log"]["size"] == len(BODY)
    assert body["kv3_hg_v3/launch.log"]["sha256"] == hashlib.sha256(BODY).hexdigest()
    assert lines[-1]["end"] is True and lines[-1]["files"] == 1 and lines[-1]["hashed"] == 1
    # the path line of the sweep's own log names the manifest: the 12-16 post-mortem had only {"t":..., "path":...}
    deleted = [x for x in log_lines(logf) if x.get("path") == kit]
    assert len(deleted) == 1 and deleted[0]["manifest"] == mf[0]


def test_manifest_failure_does_not_stop_the_delete(monkeypatch, tmp_path, capsys):
    root = sweep_root(monkeypatch, tmp_path)
    logf = str(tmp_path / "sweep.jsonl")

    def boom(tree, tool, **kw):
        raise RuntimeError("manifest dir is read-only")
    monkeypatch.setattr(S.MF, "write", boom)
    S.main(["--roots", root, "--log", logf, "--apply"])
    kit = os.path.join(root, "KV-OVF-hg", "v3T4")
    assert not os.path.exists(kit)                       # a record, never a stop (same contract as ot-delete)
    assert "manifest not written" in capsys.readouterr().err
    deleted = [x for x in log_lines(logf) if x.get("path") == kit]
    assert len(deleted) == 1 and deleted[0]["manifest"] is None


def test_dry_run_writes_no_manifest(monkeypatch, tmp_path):
    root = sweep_root(monkeypatch, tmp_path)
    logf = str(tmp_path / "sweep.jsonl")
    S.main(["--roots", root, "--log", logf])
    assert os.path.isdir(os.path.join(root, "KV-OVF-hg", "v3T4"))
    assert manifests(tmp_path) == []
    assert [x for x in log_lines(logf) if x.get("dry")]


# ---------------------------------------------------------------- CHANGE 2: the dead-unit hold

def test_incident_record_holds_the_kit_and_nothing_else(monkeypatch, tmp_path):
    """the real 12-16 record: unit oth-ubuntu-3883674-1797397249 ended at 1797421396, the sweep deleted the kit 29 min later at 1797423148"""
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    status_record(tmp_path, "--mem 110 --threads 16 --priority die --hosts epyc10 --dir %s -- env OT_STAGE=1 bash run.sh" % INCIDENT_DIR,
                  log=INCIDENT_LOG, age_s=1797423148 - 1797421396)
    units = S.dead_units()
    assert G.canon(INCIDENT_DIR) in [p for p, _u, _e in units] and G.canon(INCIDENT_LOG) in [p for p, _u, _e in units]
    why = S.dead_unit_refusal("/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4", units)
    assert why and "dead ot-run unit kit" in why and INCIDENT_UNIT in why
    # narrow: a sibling entry, another lane and a lane dir named by nothing are untouched
    assert S.dead_unit_refusal("/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T5", units) is None
    assert S.dead_unit_refusal("/srv/opentallas-scratch3/claude/OTHER-LANE/v3T4", units) is None


def test_a_record_naming_only_the_lane_dir_holds_no_entry(monkeypatch, tmp_path):
    """DISK-RECLAIM-R2 12-15: MERGED-DRC passes `--dir <lane dir>` on every job; that must not hold every entry of the lane for hours"""
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    status_record(tmp_path, "--mem 24 --dir /srv/opentallas-scratch2/claude/MERGED-DRC -- bash drc.sh")
    units = S.dead_units()
    assert units and S.dead_unit_refusal("/srv/opentallas-scratch2/claude/MERGED-DRC/out", units) is None
    assert S.dead_unit_refusal("/srv/opentallas-scratch2/claude/MERGED-DRC", units)      # the lane dir itself still counts (rmdir path)


def test_window_and_env_override(monkeypatch, tmp_path):
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    status_record(tmp_path, "--dir %s" % INCIDENT_DIR, age_s=1800)
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    assert S.dead_units()                                        # 30 min dead, inside the 4 h window
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", "600")
    assert S.dead_units() == []                                  # a shorter window releases it
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", "0")
    assert S.dead_units() == []                                  # 0 = off
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    assert len(S.dead_units()) == 1
    status_record(tmp_path, "--dir %s/old" % INCIDENT_DIR, name="otrun-civil-redfish-9", age_s=5 * 3600)
    assert len(S.dead_units()) == 1                               # died 5 h ago: swept as before, no hold
    status_record(tmp_path, "--dir %s/push" % INCIDENT_DIR, name="otpush-civil-redfish-8", kind="push", age_s=60)
    assert len(S.dead_units()) == 1                               # a git push record is not a unit kit


def test_sweep_holds_a_dead_units_kit_and_sweeps_the_rest(monkeypatch, tmp_path, capsys):
    """end to end on the sweep: the status records name paths under the tmp root, so G.SRV is pointed at it for this case"""
    root = sweep_root(monkeypatch, tmp_path, entries=("v3T4", "v3T5"))
    monkeypatch.setattr(G, "SRV", re.compile(re.escape(root) + r"/[A-Za-z0-9._+/@=-]+"))
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    held = os.path.join(root, "KV-OVF-hg", "v3T4")
    status_record(tmp_path, "--mem 110 --dir %s/kv3_hg_v3/work -- bash run.sh" % held, log=held + "/kv3_hg_v3/launch.log", age_s=1800)
    S.main(["--roots", root, "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert os.path.isdir(held)                                   # dead 30 min: its logs are still readable
    assert not os.path.exists(os.path.join(root, "KV-OVF-hg", "v3T5"))
    assert s["refused_why"]["dead ot-run unit"] == 1 and s["deleted"] == 1
    assert len(manifests(tmp_path)) == 1 and "v3T5" in manifests(tmp_path)[0]      # only the swept entry gets a manifest


def test_sweep_sweeps_the_kit_once_the_hold_expires(monkeypatch, tmp_path):
    root = sweep_root(monkeypatch, tmp_path)
    monkeypatch.setattr(G, "SRV", re.compile(re.escape(root) + r"/[A-Za-z0-9._+/@=-]+"))
    monkeypatch.setenv("OT_SWEEP_DEAD_UNIT_HOLD_S", str(4 * 3600))
    kit = os.path.join(root, "KV-OVF-hg", "v3T4")
    status_record(tmp_path, "--mem 110 --dir %s/kv3_hg_v3/work -- bash run.sh" % kit, age_s=5 * 3600)
    S.main(["--roots", root, "--apply"])
    assert not os.path.exists(kit)


# ---------------------------------------------------------------- #82 review: the shipped default, the state dimension, N > 1

def _prod_hold(monkeypatch):
    """production configuration: conftest forces OT_SWEEP_DEAD_UNIT_HOLD_S=0 for the whole session, which made the shipped default unreachable"""
    monkeypatch.delenv("OT_SWEEP_DEAD_UNIT_HOLD_S", raising=False)


def test_the_shipped_hold_is_4h_and_applies_with_the_env_unset(monkeypatch, tmp_path):
    _prod_hold(monkeypatch)
    assert S.DEAD_UNIT_HOLD_S == 4 * 3600
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    status_record(tmp_path, "--dir %s" % INCIDENT_DIR, age_s=1797423148 - 1797421396)          # the 12-16 incident's own gap: 29.2 min
    assert len(S.dead_units()) == 1
    status_record(tmp_path, "--dir %s/gone" % INCIDENT_DIR, name="otrun-civil-redfish-77", age_s=4 * 3600 + 60)
    assert len(S.dead_units()) == 1                                                            # 4 h 1 min dead: released by the shipped default


def test_the_incident_replay_end_to_end_with_the_env_unset(monkeypatch, tmp_path, capsys):
    root = sweep_root(monkeypatch, tmp_path)
    _prod_hold(monkeypatch)                                                                     # after sweep_root, which sets it to 0
    monkeypatch.setattr(G, "SRV", re.compile(re.escape(root) + r"/[A-Za-z0-9._+/@=-]+"))
    kit = os.path.join(root, "KV-OVF-hg", "v3T4")
    status_record(tmp_path, "--mem 110 --dir %s/kv3_hg_v3/work -- bash run.sh" % kit, log=kit + "/kv3_hg_v3/launch.log", age_s=1752)
    S.main(["--roots", root, "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert os.path.isdir(kit) and s["refused_why"] == {"dead ot-run unit": 1}


def test_a_hard_killed_unit_whose_record_still_says_running_is_held(monkeypatch, tmp_path):
    """ot_status writes state=running at start and rewrites it only on a clean finish: a killed / OOMed client (the incident's class) leaves it
    running for ever, so dead_units() must not filter on state."""
    _prod_hold(monkeypatch)
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    status_record(tmp_path, "--dir %s" % INCIDENT_DIR, state="running", age_s=600, t_start=time.time() - 3600)
    units = S.dead_units()
    assert [p for p, _u, _e in units] == [G.canon(INCIDENT_DIR)]
    assert S.dead_unit_refusal("/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4", units)


def test_every_dead_unit_path_is_held_not_just_the_first(monkeypatch, tmp_path):
    _prod_hold(monkeypatch)
    monkeypatch.setenv("OT_STATUS_DIR", str(tmp_path / "ot-status"))
    a, b = "/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T4", "/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T9"
    status_record(tmp_path, "--dir %s/work" % a, name="otrun-civil-redfish-1", age_s=100)
    status_record(tmp_path, "--dir %s/work" % b, name="otrun-civil-redfish-2", age_s=200)
    units = S.dead_units()
    assert len(units) == 2
    assert S.dead_unit_refusal(a, units) and S.dead_unit_refusal(b, units)                      # the SECOND one too (and in either order)
    assert S.dead_unit_refusal(b, list(reversed(units))) and S.dead_unit_refusal(a, list(reversed(units)))
    assert S.dead_unit_refusal("/srv/opentallas-scratch3/claude/KV-OVF-hg/v3T7", units) is None


def test_two_dead_units_both_survive_a_sweep_pass(monkeypatch, tmp_path, capsys):
    root = sweep_root(monkeypatch, tmp_path, entries=("v3T4", "v3T5", "v3T6"))
    _prod_hold(monkeypatch)
    monkeypatch.setattr(G, "SRV", re.compile(re.escape(root) + r"/[A-Za-z0-9._+/@=-]+"))
    for i, e in enumerate(("v3T4", "v3T5")):
        status_record(tmp_path, "--dir %s/KV-OVF-hg/%s/kv3_hg_v3/work" % (root, e), name="otrun-civil-redfish-%d" % i, age_s=900)
    S.main(["--roots", root, "--apply"])
    s = json.loads(capsys.readouterr().out.strip().splitlines()[-1])
    assert os.path.isdir(os.path.join(root, "KV-OVF-hg", "v3T4")) and os.path.isdir(os.path.join(root, "KV-OVF-hg", "v3T5"))
    assert not os.path.exists(os.path.join(root, "KV-OVF-hg", "v3T6"))
    assert s["refused_why"]["dead ot-run unit"] == 2 and s["deleted"] == 1


def test_every_applied_delete_of_a_pass_gets_its_own_manifest(monkeypatch, tmp_path):
    """N > 1: the claim is 'a manifest per applied delete', not 'the first one of the pass'"""
    root = sweep_root(monkeypatch, tmp_path, entries=("v3T1", "v3T2", "v3T3"))
    logf = str(tmp_path / "sweep.jsonl")
    S.main(["--roots", root, "--log", logf, "--apply"])
    deleted = [x for x in log_lines(logf) if "path" in x and not x.get("dry")]
    assert len(deleted) == 3
    mf = manifests(tmp_path)
    assert len(mf) == len(deleted) == 3
    assert sorted(x["manifest"] for x in deleted) == mf                                         # each log line names a distinct, existing manifest


# OWNER RULE 6 (COORD 12-18): the sweep's lane marker / lane post / marker-below / dead-unit holds are opt-in now (see ot_sweep.py); these tests exercise them as such.
@pytest.fixture(autouse=True)
def _rule6_opt_in(monkeypatch):
    monkeypatch.setattr(S, "LANE_MARKER", True)
    monkeypatch.setattr(S, "LANE_POST", True)
    monkeypatch.setattr(S, "MARKER_BELOW", True)
    monkeypatch.setattr(S, "DEAD_UNIT_HOLD_S", 4 * 3600)
