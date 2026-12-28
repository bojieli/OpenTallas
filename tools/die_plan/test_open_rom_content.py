"""OPEN-ROM 12-27: a kit that reads a ROM filled with a trial programme is marked DO_NOT_COUNT; the repo's QC release
as-built names only paths that exist."""
import json
import re
from pathlib import Path

import bind as BD

ROOT = Path(__file__).resolve().parents[2]
PR = ROOT / "physical/die_plan/qwen_compute/plan_of_record/glue_rom_image"
ASBUILT = ROOT / "physical/die_plan/qwen_compute/bind/asbuilt_pad_s5_die3.json"


def test_a_source_beside_the_marker_marks_the_kit_and_keeps_an_older_mark(tmp_path):
    (tmp_path / "a").mkdir()
    (tmp_path / "a" / BD.OPEN_CONTENT_MARKER).write_text("trial content, DO NOT SIGN")
    man = dict(do_not_count=dict(flag="X", findings=["old"]))
    assert BD.add_open_content_mark(man, [tmp_path / "a" / "s.sv", tmp_path / "a" / "t.sv", tmp_path / "u.sv"])
    assert man["do_not_count"]["flag"] == "X" and man["do_not_count"]["findings"][0] == "old"
    assert len(man["do_not_count"]["findings"]) == 2 and "trial content" in man["do_not_count"]["findings"][1]
    clean = {}
    assert not BD.add_open_content_mark(clean, [tmp_path / "u.sv"]) and clean == {}


def test_kit_rtl_calls_the_mark_on_its_sources_before_writing_the_manifest():
    src = Path(BD.__file__).read_text()
    body = src[src.index("def cmd_kit_rtl("):]
    call = body.index("\n    for _oc in add_open_content_mark(man, files):")
    assert call < body.index('(kd / "kit_rtl.json").write_text(')


def test_the_qc_face_rom_is_marked_open_while_its_content_is_a_trial_programme():
    assert (PR / BD.OPEN_CONTENT_MARKER).is_file()
    assert BD.open_content_findings([PR / "qfd_sysface_cseq_single.sv"])
    viamap = re.search(r'parameter IMAGE_VIAMAP = "([^"]+)"', (PR / "qfd_sysface_cseq_single.sv").read_text())[1]
    assert (ROOT / viamap).is_file()


def test_every_path_the_qc_release_asbuilt_names_exists():
    a = json.loads(ASBUILT.read_text())

    def paths(v):
        if isinstance(v, dict):
            v = list(v.values())
        if isinstance(v, list):
            for x in v:
                yield from paths(x)
        elif isinstance(v, str) and "/" in v and " " not in v and v.endswith((".json", ".sv", ".v", ".svh", ".gz", ".py")):
            yield v
    named = [p for k, v in a.items() if k != "base" and k != "note" and not k.endswith("_note") for p in paths(v)]
    assert len(named) > 30 and not [p for p in named if not (ROOT / p).is_file()]
