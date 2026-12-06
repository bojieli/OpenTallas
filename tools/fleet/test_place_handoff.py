import os
import shutil
import sys

import pytest

import place_handoff as handoff


def test_approved_place_capsule_recovers_exact_attempt(tmp_path, monkeypatch):
    monkeypatch.setenv("OT_STORE", str(tmp_path / "store"))
    monkeypatch.setattr(handoff.shutil, "disk_usage", lambda _: shutil._ntuple_diskusage(100 << 30, 0, 100 << 30))
    work = tmp_path / "item" / "attempt_2"
    kit = work / "gen" / "type"
    odb = kit / "run" / "results" / "asap7" / "type" / "base" / "3_place.odb"
    odb.parent.mkdir(parents=True)
    odb.write_bytes(b"exact post-place checkpoint")
    mtime_ns = 1_790_000_001_000_000_012
    os.utime(odb, ns=(mtime_ns, mtime_ns))
    runner = work / "gen" / "run_kit.sh"
    runner.write_text("#!/bin/bash\nexit 0\n")
    runner.chmod(0o755)
    donor = tmp_path / "pinned-plan.json"
    donor.write_text("{}")
    (work / "source_plan.json").symlink_to(donor)

    receipt = handoff.publish(work, kit, odb)
    assert receipt["odb_sha256"] == handoff.store.sha_file(odb)
    shutil.rmtree(work.parent)
    assert handoff.restore(receipt) == "restored"
    assert odb.read_bytes() == b"exact post-place checkpoint"
    assert odb.stat().st_mtime_ns == mtime_ns
    assert runner.stat().st_mode & 0o100
    assert (work / "source_plan.json").readlink() == donor

    route_argv = [sys.executable, "-c", "from pathlib import Path; import sys; assert Path(sys.argv[1]).is_file()", str(odb)]
    assert handoff.run_route("localhost", receipt, route_argv) == 0
    odb.write_bytes(b"other placement")
    with pytest.raises(ValueError, match="existing placement differs"):
        handoff.restore(receipt)
    assert odb.read_bytes() == b"other placement"
