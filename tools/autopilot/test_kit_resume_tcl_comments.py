import unittest
import kit_resume as KR

class TclCommentDependencies(unittest.TestCase):
    def test_actual_hc_comment_chain_does_not_promote_place_hook(self):
        texts = {
            "face_keep.tcl": "# reset_taps.tcl could not re-point FIRM flops\nset keep 1\n",
            "reset_taps.tcl": "# landing_placement.tcl calls rt_repoint_only\nproc rt_repoint_only {} {}\n",
            "face_flops.tcl": "source /work/reset_taps.tcl\nuplevel #0 {source /work/landing_placement.tcl}\n",
            "landing_placement.tcl": "if {[info exists ::env(OT_CLAND_STRIP_ROWS)]} {puts yes}\n",
            "rtl/top.sv": "module top; endmodule\n", "unknown.tcl": "puts unknown\n"}
        config = {"PRE_SYNTH_TCL": "/work/face_keep.tcl", "PRE_GLOBAL_PLACE_TCL": "/work/face_flops.tcl",
                  "VERILOG_FILES": "/work/rtl/top.sv", "OT_CLAND_STRIP_ROWS": "3"}
        stages = KR.classify(texts, list(texts), config)
        self.assertEqual(stages["landing_placement.tcl"], "place")
        self.assertEqual(stages["reset_taps.tcl"], "place")
        self.assertEqual(KR.config_var_stages(config, texts, stages)["OT_CLAND_STRIP_ROWS"], "place")
        self.assertEqual(stages["rtl/top.sv"], "synth")
        self.assertEqual(stages["unknown.tcl"], "synth")
        texts["face_keep.tcl"] += "source /work/reset_taps.tcl\n"
        stages = KR.classify(texts, list(texts), config)
        self.assertEqual(stages["reset_taps.tcl"], "synth")
        # Real executable dependency is still early, even across the same files.
        texts["reset_taps.tcl"] += "source /work/landing_placement.tcl\n"
        stages = KR.classify(texts, list(texts), config)
        self.assertEqual(stages["landing_placement.tcl"], "synth")

if __name__ == "__main__": unittest.main()

def test_authored_ft_sites_follow_exact_executable_consumer():
    table = "ft_polarity_local_sites.tsv"
    hook = "ft_polarity_local.tcl"
    texts = {"face_flops.tcl": f"source /work/{hook}\n",
             hook: "set sites [fpl_load_exact_sites $::env(OT_FT_POLARITY_LOCAL_SITES)]\n",
             table: "444\t553.014\t745.47\n",
             "type_overlay.json": '{"changed":{"ft_polarity_sites":[444]}}'}
    config = {"PRE_GLOBAL_PLACE_TCL": "/work/face_flops.tcl",
              "OT_FT_POLARITY_LOCAL_SITES": f"/work/{table}"}
    stages = KR.classify(texts, texts, config)
    assert stages[table] == "place"
    assert stages["type_overlay.json"] == KR.GATE

    earlier = {**config, "PRE_SYNTH_TCL": f"/work/{hook}"}
    assert KR.classify(texts, texts, earlier)[table] == "synth"
    without_consumer = {**texts, hook: "# set ignored $::env(OT_FT_POLARITY_LOCAL_SITES)\n"}
    assert KR.classify(without_consumer, texts, config)[table] == "synth"
    arbitrary_path = {**config, "OT_FT_POLARITY_LOCAL_SITES": "/work/other.tsv"}
    assert KR.classify(texts, [*texts, "other.tsv"], arbitrary_path)["other.tsv"] == "synth"

    saved = {"files": {table: {"stage": "synth", "sha256": "old"}}}
    new = {"files": {table: {"stage": "place", "sha256": "new"}}}
    assert not KR.saved_stage_semantics_usable(new, saved)


def test_dependency_classifier_prefers_exact_name_and_rejects_dotted_prefix():
    texts = {
        "grt_pre.tcl": "source /work/paired.tcl ; set member pkg.internal.tcl",
        "paired.tcl": "",
        "paired.py": "",
        "internal.tcl": "",
    }
    result = KR.classify(texts, texts, {})
    assert result["paired.tcl"] == "grt"
    assert result["paired.py"] == "synth"
    assert result["internal.tcl"] == "synth"


def test_pdn_hooks_are_read_at_floorplan_not_synth():
    """KV-PC-STUCK 12-15 (kv3_pc_v1__cl23f6a148): a die_bays.tcl fix voided the CTS checkpoint because POST_PDN_TCL was unlisted"""
    texts = {"post_pdn_bays_chain.tcl": "source /work/die_bays.tcl\n", "die_bays.tcl": "puts bays\n", "rtl/top.sv": "module top; endmodule\n"}
    config = {"POST_PDN_TCL": "/work/post_pdn_bays_chain.tcl", "VERILOG_FILES": "/work/rtl/top.sv"}
    stages = KR.classify(texts, list(texts), config)
    assert stages["post_pdn_bays_chain.tcl"] == "floorplan" and stages["die_bays.tcl"] == "floorplan"
    assert stages["rtl/top.sv"] == "synth"
