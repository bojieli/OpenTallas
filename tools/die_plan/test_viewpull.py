import viewpull as V


def test_only_counted_rows_with_a_database():
    lines = ["# stamp\n", "die\tunit\tkind\tstage1\tbasis\tsigned\toutline\trecord\todb_sha256\n",
             "QC\ta\ttype\tyes\tE\tyes\t\tr1\tsha1\n", "QC\tb\ttype\tno\t\tno\t\t\tsha2\n", "QC\tc\ttype\tyes\t\tyes\t\tr3\t\n"]
    assert V.counted(lines) == {("QC", "a"): ("sha1", "r1")}
    assert V.DIE_OF["qwen_compute"] == "QC" and V.DIE_OF["qwen_kvsys"] == "KV"


def test_no_fallback_by_time_in_the_scan():
    assert "getmtime" not in V.REMOTE and "odb_sha256" in V.REMOTE


def test_archive_prefers_the_exact_counted_record(tmp_path):
    import json
    import subprocess
    import sys

    odb_sha, counted, other = "a" * 64, "b" * 64, "c" * 64
    module = "tile"
    wrong = tmp_path / "qwen_compute" / "tile__ax_aaaaaaaaaa"
    cross_die = tmp_path / "Qwen_ROM" / "tile_canonical"
    for record in (wrong, cross_die):
        (record / "display").mkdir(parents=True)
        (record / "display" / "tile.lef").write_text("MACRO tile\n SIZE 12 BY 24 ;\nEND tile\n")
    (wrong / "MANIFEST.json").write_text(json.dumps({"record": other, "odb_sha256": odb_sha}))
    idx = tmp_path / "INDEX.tsv"
    header = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\n"
    request = json.dumps({"qwen_compute": {module: [module, 12, 24, odb_sha, counted]}})

    def remote_pick():
        output = subprocess.run(
            [sys.executable, "-I", "-c", V.REMOTE, str(tmp_path)],
            input=request, text=True, capture_output=True, check=True,
        )
        return json.loads(output.stdout)["qwen_compute/tile"][0]

    idx.write_text(header + f"qwen_compute\ttile\tt\t{other}\t{wrong}/6_final.odb\t\t0\t{odb_sha}\n")
    assert remote_pick() == ""
    with idx.open("a") as f:
        f.write(f"Qwen_ROM\ttile\tt\t{counted}\t\t/home/ubuntu/signed-export-1114/Qwen_ROM/tile_canonical/6_final.odb\t0\t{odb_sha}\n")
    assert remote_pick() == "Qwen_ROM/tile_canonical"
