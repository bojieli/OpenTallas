import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plan_visual_review as PVR  # noqa: E402

PLAN = "a" * 64
SRC = "/srv/opentallas-scratch2/claude/kw45/snap_qwen_compute/qc_77f2"


def spec(arg):
    return {"die": "qwen_compute", "item": "sle_fw_v2__cl69f5e854", "plan": SRC + "/p.json", "src": SRC, "src_manifest_hash": "b" * 64,
            "gen_args": ["--clock-landing", arg, "--gpl-plain"], "gen_env": {}}


def test_postbind_and_rt_paths_do_not_change_the_form():
    a = PVR.request(spec(SRC + "_postbind_1127090641/physical/x/sidecar.json"), plan_sha=PLAN)
    b = PVR.request(spec(SRC + "/physical/x/sidecar.json"), plan_sha=PLAN)
    assert a["form_sha256"] == b["form_sha256"]
    c = PVR.request(spec("/srv/opentallas-scratch2/claude/rt/0123456789ab/tools/x.json"), plan_sha=PLAN)
    d = PVR.request(spec("/srv/opentallas-scratch2/claude/rt/ba9876543210/tools/x.json"), plan_sha=PLAN)
    assert c["form_sha256"] == d["form_sha256"]
    e = PVR.request(spec(SRC + "/physical/x/other.json"), plan_sha=PLAN)
    assert e["form_sha256"] != b["form_sha256"]                      # a different input file still is a different form


def test_legacy_receipt_still_matches_its_exact_spec():
    a = PVR.request(spec(SRC + "_postbind_1127090641/physical/x/sidecar.json"), plan_sha=PLAN)
    assert a["legacy_form_sha256"] != a["form_sha256"]
    line = "\t".join(("t", a["die"], a["item"], a["legacy_form_sha256"], "GOOD", "/img.png", "c" * 64, "R", "ok"))
    assert PVR.verdict(line, a) == "GOOD"
    b = PVR.request(spec(SRC + "/physical/x/sidecar.json"), plan_sha=PLAN)
    assert "legacy_form_sha256" not in b                            # nothing to normalise: one key
    new = "\t".join(("t", b["die"], b["item"], b["form_sha256"], "GOOD", "/img.png", "c" * 64, "R", "ok"))
    assert PVR.verdict(new, a) == "GOOD"                             # a receipt on the stable key carries to the post-bind spelling
    bad = new + "\n" + "\t".join(("t2", b["die"], b["item"], b["form_sha256"], "BAD", "/img.png", "c" * 64, "R", "no"))
    assert PVR.verdict(bad, a) == "BAD"                              # the last receipt still wins
