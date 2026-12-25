import cong_loop as L


def test_result_states(tmp_path):
    assert L.result(str(tmp_path)) == ("pending", None)
    (tmp_path / "arm.log").write_text("ot-run: NOT RUN: x\n")
    assert L.result(str(tmp_path))[0] == "failed"
    (tmp_path / "RESULT.txt").write_text("rc=0\nPHYSLOOP_PROBE first global_route done\n"
                                         "Total    114756149  24415277   21.28%   16 / 18 / 6768\n")
    assert L.result(str(tmp_path)) == ("done", 6768)
    (tmp_path / "RESULT.txt").write_text("rc=2\nPROBE INCOMPLETE\n")
    assert L.result(str(tmp_path)) == ("failed", None)


def test_merge_is_add_only():
    assert L.merge(["a", "b"], ["b", "c"]) == ["a", "b", "c"]
