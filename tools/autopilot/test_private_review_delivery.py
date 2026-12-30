"""A controller / route host that cannot reach the review hub (epyc14) reads the copy the reviewer side delivered; nothing else passes."""
import json
import subprocess

import auto_visual_review as AVR
import private_place_review as PPV
import signoff_chain as SC

ID = "a" * 64


def make():
    q = dict(schema=PPV.REQUEST_SCHEMA, die="s81_head", item="x", attempt="spec", kit="epyc14:/k/x", stage_fingerprint="b" * 64,
             odb_sha256="c" * 64, odb="run/3_place.odb", request_id=ID, review_hub="intel2", request_dir="/r", controller="exact-sole")
    r = dict({k: q[k] for k in PPV.IDENTITY}, schema=PPV.REVIEW_SCHEMA, verdict="GOOD", reviewer="viewed", image_sha256={"a.png": "d" * 64})
    return q, r


def doc(q, r, at):
    return dict(schema=PPV.DELIVERY_SCHEMA, request_id=ID, hub="intel2", delivered_at=at, review_sha256=PPV.review_sha(r), review=r, request=q)


def put(path, d):
    (path / PPV.DELIVERED).write_text(json.dumps(d))


def test_delivered_copy_counts_only_when_hub_unreachable(tmp_path, monkeypatch):
    q, r = make()
    put(tmp_path, doc(q, r, PPV.time.time()))
    monkeypatch.setattr(PPV, "central", lambda *a, **k: {})
    monkeypatch.setattr(PPV, "hub_unreachable", lambda hub: False)
    assert PPV.verdict(tmp_path, q) == ""                  # the hub answers "no review": that stands
    monkeypatch.setattr(PPV, "hub_unreachable", lambda hub: True)
    assert PPV.verdict(tmp_path, q) == "GOOD"


def test_altered_stale_or_foreign_copy_is_refused(tmp_path, monkeypatch):
    q, r = make()
    monkeypatch.setattr(PPV, "central", lambda *a, **k: {})
    monkeypatch.setattr(PPV, "hub_unreachable", lambda hub: True)
    now = PPV.time.time()
    bad = dict(doc(q, r, now), review=dict(r, verdict="BAD"))                 # sha no longer matches
    other = dict(doc(q, r, now), request_id="e" * 64)
    old = doc(q, r, now - PPV.DELIVERY_TTL_S - 1)
    wrong_db = doc(q, dict(r, odb_sha256="f" * 64), now)
    for d in (bad, other, old, wrong_db):
        put(tmp_path, d)
        assert PPV.verdict(tmp_path, q) == "", d
        assert d is wrong_db or SC.delivered_review(tmp_path, "intel2", ID) is None


def test_route_gate_uses_the_copy_only_on_ssh_255(tmp_path, monkeypatch):
    q, r = make()
    put(tmp_path, doc(q, r, PPV.time.time()))
    checkpoint = dict(odb=q["odb"], odb_sha256=q["odb_sha256"], review_hub="intel2", request_id=ID)

    def fail(code):
        def run(*a, **k):
            raise subprocess.CalledProcessError(code, "ssh")
        return run

    monkeypatch.setattr(SC.subprocess, "run", fail(255))
    assert SC.current_review_allows(checkpoint, tmp_path)
    assert not SC.current_review_allows(dict(checkpoint, odb_sha256="f" * 64), tmp_path)
    monkeypatch.setattr(SC.subprocess, "run", fail(1))     # hub reached, no review file there
    assert not SC.current_review_allows(checkpoint, tmp_path)


def test_pass_delivers_before_resume_and_resumes_a_parked_controller_again(tmp_path):
    q, r = make()
    d = tmp_path / "autopilot" / "private_visual_requests" / ID
    d.mkdir(parents=True)
    (tmp_path / "lanes").mkdir()
    q.update(spec_path="/r/spec.json", spec_sha256="s", ready_at=1000.0)
    (d / "visual_request.json").write_text(json.dumps(q))
    (d / "visual_review.json").write_text(json.dumps(r))
    (d / "resume-scheduled.json").write_text("{}")         # resumed before the delivery existed
    log, got = [], []

    def deliver(alias, hub, path, payload):
        log.append("deliver " + alias)
        got.append((path, payload))
        return "DELIVERED"

    def go(now):
        return AVR.private_review_pass({}, {}, coord=tmp_path, now=now, commit=False, deliver_fn=deliver, alias_fn=lambda n: "epyc14",
                                       resume_fn=lambda q_, a: log.append("resume") or "QUEUED u")

    assert go(2000.0)["RESUMED"] == 1
    assert log == ["deliver epyc14", "deliver epyc14", "resume"]
    assert [p for p, _ in got] == ["/r/" + PPV.DELIVERED, "/k/x/" + PPV.DELIVERED]
    assert PPV.delivered(_write(tmp_path, got[0][1]), q, now=2000.0) == r
    del log[:]
    assert go(2100.0)["RESUMED"] == 0 and log == []        # fresh: nothing to do
    assert go(2000.0 + AVR.DELIVERY_REFRESH_S + 1)["RESUMED"] == 0 and log == ["deliver epyc14"] * 2


def _write(path, d):
    put(path, d)
    return path / PPV.DELIVERED


def test_deliver_script_writes_only_for_an_unreachable_hub(tmp_path, monkeypatch):
    fake = tmp_path / "bin"
    fake.mkdir()
    ssh = fake / "ssh"
    monkeypatch.setenv("PATH", str(fake) + ":/usr/bin:/bin")
    target = tmp_path / "copy.json"
    ssh.write_text("#!/bin/sh\nexit 0\n")
    ssh.chmod(0o755)
    assert AVR.deliver_copy(None, "intel2", str(target), {"a": 1}) == "REACHABLE" and not target.exists()
    ssh.write_text("#!/bin/sh\nexit 255\n")
    assert AVR.deliver_copy(None, "intel2", str(target), {"a": 1}) == "DELIVERED" and json.loads(target.read_text()) == {"a": 1}


def test_the_delivered_copy_is_not_a_kit_input():
    import kit_resume
    assert PPV.DELIVERED in kit_resume.SKIP_TOP        # else a delivery would make the reviewed placement look stale
