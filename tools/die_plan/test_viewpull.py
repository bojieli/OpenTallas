import viewpull as V


def test_only_counted_rows_with_a_database():
    lines = ["# stamp\n", "die\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256\n",
             "QC\ta\ttype\tyes\tE\tyes\t\tr1\tsha1\n", "QC\tb\ttype\tno\t\tno\t\t\tsha2\n", "QC\tc\ttype\tyes\t\tyes\t\tr3\t\n"]
    assert V.counted(lines) == {("QC", "a"): ("sha1", "r1")}
    assert V.DIE_OF["qwen_compute"] == "QC" and V.DIE_OF["qwen_kvsys"] == "KV"


def test_no_fallback_by_time_in_the_scan():
    assert "getmtime" not in V.REMOTE and "odb_sha256" in V.REMOTE
