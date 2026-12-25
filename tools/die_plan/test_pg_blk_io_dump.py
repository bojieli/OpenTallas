import os
import re
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pg_blk_io_summary as S

HERE = os.path.dirname(os.path.abspath(__file__))

FIX = "\n".join([
    "MACRO\tcount\t2",
    "PGPIN\tmacro_pg_pin_boxes\t10",
    "PGPIN_MACRO\tm0\tboxes\t6\tuntouched\t1",
    "PGPIN\tmacro_pg_boxes_total\t10\tuntouched_total\t1",
    "PGPIN\tmacro_pg_iterms_without_net\t0",
    "PG_WIRE\tPOWER,VDD,M5,STRIPE\tcount\t12\ttotal_len_um\t5.0\twidth_um_min\t0.1\tmax\t0.1",
    "PG_VIA\tPOWER,VDD,M5-M6\tcount\t30",
    "BLOCKAGE\tplacement_blockages\t4\trouting_obstructions\t9",
    "BLOCKAGE_TYPE\tplacement,soft=0\tcount\t4",
    "BLOCKAGE_TYPE\trouting,M8\tcount\t5",
    "BLOCKAGE_TYPE\trouting,M9\tcount\t4",
    "BLOCKAGE_OVER_SUMMARY\trouting,M8,block_level\t3",
    "BLOCKAGE_OVER_SUMMARY\tplacement,soft=0,instance_owned\t1",
    "IO_EDGE_DIST\tTOP,M7,le0.5um\t7",
    "IO_EDGE_DIST\tTOP,M7,le5um\t2",
    "IO_EDGE_DIST\tLEFT,M7,gt5um\t3",
    "IO\tbpins\t12\tboxes\t12",
    "IO\tbterms\t12\twithout_bpin\t0\tunplaced_bpins\t0\tnot_at_edge\t5\toff_track\t0\taxis_mismatch\t0\tlayer_without_trackgrid\t0",
    "IO\toverlapping_pin_boxes_of_different_terms\t0",
    "CONN\tVDD\tstripes\t10\tcomponents\t2\tmain_size\t8\tmain_has_cell_via_down\t1\tfloating_components\t1\tfloating_stripes\t2",
    "RAIL\tVDD\tm2_segments\t100\twithout_m23_via\t3",
    "PGCONN\tmacro_pg_boxes_total\t10\tconnected_to_main_or_lower_mesh\t9\tnot_connected\t1",
    "PGPIN_MTERM\tmterms\t4\tnone_connected\t0\tsome_boxes_unconnected\t1",
    "FLOAT_STRIPE\tVDD\tlayer\tM6\tbox_um\t1\t2\t3\t4\tcomp_size\t2\toverlaps_macro_pin_boxes\t0",
    "OBS_SIZE\tM8,0.288x0.200,block\t174300",
    "BAY\tbays\t2\tmacros_within_halo_of_a_bay\t1\thalo_um\t4.0",
]) + "\n"


class T(unittest.TestCase):
    def test_parse(self):
        s = S.parse(FIX)
        self.assertEqual(s["macros"], 2)
        self.assertEqual(s["macro_pg_untouched"], 1)
        self.assertEqual(s["placement_blockages"], 4)
        self.assertEqual(s["obstruction_by_layer"]["M8"], 5)
        self.assertEqual(s["overlap_macro"]["routing,M8,block_level"], 3)
        self.assertEqual(s["placement_overlap_macro"], 1)
        self.assertEqual(s["io"]["bterms"], 12)
        self.assertEqual(s["io"]["not_at_edge"], 5)
        self.assertEqual(s["io_far_from_edge_gt0p5um"], 5)
        self.assertEqual(s["io_far_from_edge_gt5um"], 3)
        self.assertEqual(s["bays"]["macros_within_halo_of_a_bay"], 1)
        self.assertEqual(s["pg_wire"]["POWER,VDD,M5,STRIPE"], 12)
        self.assertEqual(s["conn"]["VDD.floating_components"], 1)
        self.assertEqual(s["conn"]["VDD.rail_without_m23_via"], 3)
        self.assertEqual(s["macro_pg_not_connected"], 1)
        self.assertEqual(s["macro_pg_mterms_none_connected"], 0)
        self.assertEqual(s["macro_pg_mterms_partly_connected"], 1)
        self.assertEqual(s["floating_stripes_listed"], 1)
        self.assertEqual(s["floating_stripes_over_macro_pin"], 0)
        self.assertEqual(s["obs_size_top"]["M8,0.288x0.200,block"], 174300)

    def test_flat_two_files(self):
        a = S.flat(S.parse(FIX))
        self.assertIn("overlap_macro.routing,M8,block_level", a)
        self.assertEqual(a["io.bterms"], 12)

    def test_tcl_is_read_only(self):
        src = open(os.path.join(HERE, "pg_blk_io_dump.tcl")).read()
        code = "\n".join(l for l in src.splitlines() if not l.lstrip().startswith("#"))
        for bad in (r"write_db", r"write_def", r"write_verilog", r"\bdestroy\b", r"\bdelete_", r"::create\b",
                    r"\bcreate\b", r"\bsetSigType\b", r"\bsetPlacementStatus\b", r"\bsetLocation\b"):
            self.assertIsNone(re.search(bad, code), bad)
        self.assertIn("read_db", code)

    def test_tcl_sections_match_parser(self):
        src = open(os.path.join(HERE, "pg_blk_io_dump.tcl")).read()
        for tag in ("PGPIN", "PG_WIRE", "PG_VIA", "BLOCKAGE_TYPE", "BLOCKAGE_OVER_SUMMARY", "IO_EDGE_DIST", "BAY", "CONN", "RAIL", "PGCONN", "OBS_SIZE", "PGPIN_MTERM", "FLOAT_STRIPE"):
            self.assertIn("out " + tag + " ", src)
        for key in ("macro_pg_boxes_total", "untouched_total", "macro_pg_iterms_without_net", "bterms",
                    "overlapping_pin_boxes_of_different_terms", "macros_within_halo_of_a_bay"):
            self.assertIn(key, src)

    def test_run_script_mounts_one_dir_and_no_network(self):
        r = open(os.path.join(HERE, "pgdump_run.sh")).read()
        self.assertIn("--network none", r)
        self.assertNotIn("-v $W:/w:rw", r)


if __name__ == "__main__":
    unittest.main()
