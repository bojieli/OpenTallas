"""archive_recompress.py: round trip, the switch, planted corruption (must refuse), INDEX sha, change during run, low space, ledger failure."""
import hashlib
import os
import stat
import subprocess
import sys
import time
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import archive_recompress as A  # noqa: E402

pytestmark = pytest.mark.skipif(subprocess.run(["which", "zstd"], capture_output=True).returncode != 0, reason="zstd missing")

BODY = (b"EHTABDAN" + bytes(range(256)) * 400 + b"tail") * 6


def sha(b):
    return hashlib.sha256(b).hexdigest()


def make_root(tmp_path, body=BODY, name="u__ax_%s", index_ok=True):
    root = tmp_path / "opentallas-test"
    d = root / "die" / (name % sha(body)[:10])
    d.mkdir(parents=True)
    f = d / "6_final.odb"
    f.write_bytes(body)
    old = time.time() - 7200 * 3
    os.utime(f, (old, old))
    idx = root / "INDEX.tsv"
    idx.write_text("die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc\n" +
                   ("die\tu\tt\tr\t%s\t\t%d\t%s\t\t\tX\t\n" % (f, len(body), sha(body)) if index_ok else ""))
    lst = tmp_path / "list.txt"
    lst.write_text(str(f) + "\n")
    return root, f, lst


def run(root, lst, *extra, tmp_path=None, apply=True):
    cmd = [sys.executable, str(HERE / "archive_recompress.py"), *(["--apply"] if apply else []), "--root", str(root), "--list", str(lst),
           "--age-min", "60", "--lock", str(root.parent / "lock"), *extra]
    return subprocess.run(cmd, capture_output=True, text=True)


def fake_zstd(tmp_path, post):
    """a zstd wrapper that runs the real one and then damages its output file (post = shell lines using $OUT and $IN)"""
    w = tmp_path / "fakezstd.sh"
    w.write_text('#!/bin/bash\nargs=("$@")\nreal=$(which zstd)\n"$real" "$@"; rc=$?\nOUT=""; IN=""\n'
                 'for ((i=0;i<${#args[@]};i++)); do [ "${args[i]}" = "-o" ] && OUT=${args[i+1]}; IN=${args[i]}; done\n'
                 'if [ -n "$OUT" ] && [ "${args[0]}" != "-dc" ]; then\n' + post + '\nfi\nexit $rc\n')
    w.chmod(0o755)
    return str(w)


def ledger(root):
    p = root / A.LEDGER
    return p.read_text().splitlines() if p.exists() else []


def test_round_trip_keeps_the_original_without_the_switch(tmp_path):
    root, f, lst = make_root(tmp_path)
    r = run(root, lst)
    assert r.returncode == 0, r.stdout + r.stderr
    z = Path(str(f) + ".zst")
    assert f.read_bytes() == BODY and z.exists() and not Path(str(f) + ".zst.partial").exists()
    assert subprocess.run(["zstd", "-dc", "-q", str(z)], capture_output=True).stdout == BODY
    rows = [x.split("\t") for x in ledger(root)]
    assert len(rows) == 1 and rows[0][3] == sha(BODY) and rows[0][6] == sha(BODY) and rows[0][8] == "ZST-WRITTEN"


def test_the_original_is_removed_only_with_the_switch_file(tmp_path):
    root, f, lst = make_root(tmp_path)
    yes = tmp_path / "yes"
    r = run(root, lst, "--delete-original", str(yes))                 # switch file does not exist
    assert f.exists() and Path(str(f) + ".zst").exists()
    yes.write_text("")                                                  # empty is not a yes
    run(root, lst, "--delete-original", str(yes))
    assert f.exists()
    yes.write_text("yes 2026-12-23 owner\n")
    r = run(root, lst, "--delete-original", str(yes))                  # a rerun re-verifies the existing .zst, then removes
    assert r.returncode == 0 and not f.exists()
    assert subprocess.run(["zstd", "-dc", "-q", str(f) + ".zst"], capture_output=True).stdout == BODY
    assert [x.split("\t")[8] for x in ledger(root)][-1] == "ORIGINAL-REMOVED"


def test_planted_corruption_of_the_compressed_bytes_is_refused(tmp_path):
    root, f, lst = make_root(tmp_path)
    yes = tmp_path / "yes"; yes.write_text("y\n")
    bad = fake_zstd(tmp_path, 'printf "\\x00\\x01" | dd of="$OUT" bs=1 seek=40 conv=notrunc 2>/dev/null')
    r = run(root, lst, "--zstd", bad, "--delete-original", str(yes))
    assert "REFUSED" in r.stdout
    assert f.read_bytes() == BODY and not Path(str(f) + ".zst").exists() and not Path(str(f) + ".zst.partial").exists()
    assert ledger(root) == []


def test_planted_truncation_is_refused(tmp_path):
    root, f, lst = make_root(tmp_path)
    yes = tmp_path / "yes"; yes.write_text("y\n")
    bad = fake_zstd(tmp_path, 'truncate -s -9 "$OUT"')
    r = run(root, lst, "--zstd", bad, "--delete-original", str(yes))
    assert "REFUSED" in r.stdout and f.read_bytes() == BODY and not Path(str(f) + ".zst").exists()


def test_a_corrupt_existing_zst_is_refused_and_the_original_stays(tmp_path):
    root, f, lst = make_root(tmp_path)
    run(root, lst)
    z = Path(str(f) + ".zst")
    b = bytearray(z.read_bytes()); b[len(b) // 2] ^= 0xFF; z.write_bytes(bytes(b))
    yes = tmp_path / "yes"; yes.write_text("y\n")
    r = run(root, lst, "--delete-original", str(yes))
    assert "REFUSED" in r.stdout and f.read_bytes() == BODY


def test_original_not_the_index_file_is_refused_before_compressing(tmp_path):
    root, f, lst = make_root(tmp_path)
    idx = root / "INDEX.tsv"
    idx.write_text(idx.read_text().replace(sha(BODY), "0" * 64))
    r = run(root, lst)
    assert "REFUSED" in r.stdout and "INDEX" in r.stdout and not Path(str(f) + ".zst").exists() and ledger(root) == []


def test_a_6_final_odb_the_index_does_not_name_is_refused(tmp_path):
    root, f, lst = make_root(tmp_path, index_ok=False)
    r = run(root, lst)
    assert "not named by the INDEX" in r.stdout and not Path(str(f) + ".zst").exists()
    r = run(root, lst, "--no-require-index")
    assert Path(str(f) + ".zst").exists()


def test_index_found_by_the_ax_token_when_the_db_path_differs(tmp_path):
    root, f, lst = make_root(tmp_path)
    idx = root / "INDEX.tsv"
    idx.write_text(idx.read_text().replace(str(f), ""))                    # row without a db path (RTX-FULL-AGI-META)
    assert run(root, lst).returncode == 0 and Path(str(f) + ".zst").exists()
    z = Path(str(f) + ".zst"); z.unlink()
    idx.write_text(idx.read_text().replace(sha(BODY), sha(BODY)[:10] + "f" * 54))   # token matches, sha differs: original != INDEX
    assert "REFUSED" in run(root, lst).stdout


def test_original_changed_while_compressing_is_refused(tmp_path):
    root, f, lst = make_root(tmp_path)
    bad = fake_zstd(tmp_path, 'echo more >> "' + str(f) + '"')
    r = run(root, lst, "--zstd", bad)
    assert "changed while" in r.stdout and not Path(str(f) + ".zst").exists() and not Path(str(f) + ".zst.partial").exists()


def test_young_hardlinked_symlinked_and_foreign_files_are_refused(tmp_path):
    root, f, lst = make_root(tmp_path)
    os.utime(f, None)                                                       # just written
    assert ": younger than --age-min" in run(root, lst).stdout
    old = time.time() - 99999; os.utime(f, (old, old))
    os.link(f, str(f) + ".hl")
    assert "hardlinked (st_nlink 2)" in run(root, lst).stdout
    os.unlink(str(f) + ".hl")
    out = tmp_path / "outside.odb"; out.write_bytes(BODY); os.utime(out, (old, old))
    lst.write_text(str(out) + "\n" + str(f) + ".lnk\n" + str(f.parent / "x.gz") + "\n")
    os.symlink(f, str(f) + ".lnk")
    (f.parent / "x.gz").write_bytes(b"x")
    r = run(root, lst)
    assert ": outside --root" in r.stdout and ": symlink" in r.stdout and ": suffix not allowed" in r.stdout
    assert not Path(str(out) + ".zst").exists()


def test_stops_below_the_free_space_floor_and_writes_nothing(tmp_path):
    root, f, lst = make_root(tmp_path)
    r = run(root, lst, "--min-free-gb", "100000000")
    assert r.returncode == 3 and "STOP free space" in r.stdout
    assert not Path(str(f) + ".zst").exists() and ledger(root) == []


def test_a_ledger_that_cannot_be_written_removes_nothing(tmp_path):
    root, f, lst = make_root(tmp_path)
    yes = tmp_path / "yes"; yes.write_text("y\n")
    r = run(root, lst, "--delete-original", str(yes), "--ledger", str(tmp_path / "no" / "such" / "ledger.tsv"))
    assert r.returncode == 4 and f.read_bytes() == BODY


def test_lib_def_spef_suffixes_round_trip(tmp_path):
    root = tmp_path / "opentallas-test"; d = root / "die" / "u"; d.mkdir(parents=True)
    old = time.time() - 99999
    fs = []
    for n in ("a_tt.lib", "6_final.def", "6_final.spef"):
        p = d / n; p.write_bytes(b"x y z\n" * 5000); os.utime(p, (old, old)); fs.append(p)
    lst = tmp_path / "list.txt"; lst.write_text("\n".join(str(p) for p in fs) + "\n")
    yes = tmp_path / "yes"; yes.write_text("y\n")
    r = run(root, lst, "--delete-original", str(yes))
    assert r.returncode == 0 and all(not p.exists() and Path(str(p) + ".zst").exists() for p in fs)
    assert "summary" in r.stdout and "'REMOVED': 3" in r.stdout


def test_a_valid_zst_of_other_content_is_refused_by_the_sha_compare(tmp_path):
    """the compressor output decompresses cleanly but to different bytes: only the sha256 compare can catch it"""
    root, f, lst = make_root(tmp_path)
    other = tmp_path / "other.bin"; other.write_bytes(BODY[:-1] + b"X")
    bad = fake_zstd(tmp_path, 'zstd -q -f -o "$OUT" "' + str(other) + '"')
    r = run(root, lst, "--zstd", bad)
    assert "REFUSED" in r.stdout and "decompresses to" in r.stdout
    assert f.read_bytes() == BODY and not Path(str(f) + ".zst").exists() and not Path(str(f) + ".zst.partial").exists()


def test_dry_run_writes_and_hashes_nothing_and_prints_the_plan(tmp_path):
    root, f, lst = make_root(tmp_path)
    young = root / "die" / "y__ax_0000000000" / "6_final.odb"; young.parent.mkdir(); young.write_bytes(BODY)         # just written
    notindex = root / "die" / "n__ax_1111111111" / "6_final.odb"; notindex.parent.mkdir(); notindex.write_bytes(BODY)
    old = time.time() - 99999; os.utime(notindex, (old, old))
    lst.write_text("%s\n%s\n%s\n" % (f, young, notindex))
    r = subprocess.run([sys.executable, str(HERE / "archive_recompress.py"), "--root", str(root), "--list", str(lst), "--dry-run", "--lock", str(tmp_path / "l.lock")], capture_output=True, text=True)
    out = r.stdout.splitlines()
    rows = [l.split("\t") for l in out if l.startswith(("OK", "REFUSED"))]
    assert r.returncode == 0 and [x[0] for x in rows] == ["OK", "REFUSED", "REFUSED"]
    assert int(rows[0][1]) == len(BODY) and int(rows[0][2]) == int(len(BODY) * 0.86)
    assert "younger" in rows[1][4] and "not named by the INDEX" in rows[2][4]
    assert "dry-run: 1 would be compressed" in out[-1] and "nothing written" in out[-1]
    assert not list(root.rglob("*.zst*")) and not (root / A.LEDGER).exists() and f.read_bytes() == BODY


def test_no_apply_is_a_dry_run_by_default_and_apply_writes(tmp_path):
    root, f, lst = make_root(tmp_path)
    r = run(root, lst, apply=False)                                          # no --apply, no --dry-run: still a dry run
    assert r.returncode == 0 and "nothing written" in r.stdout and not list(root.rglob("*.zst*")) and ledger(root) == []
    r = run(root, lst)
    assert r.returncode == 0 and (f.parent / "6_final.odb.zst").is_file() and f.is_file()
    assert run(root, lst, "--dry-run", apply=False).returncode == 0                      # old flag alone: dry run
    r = subprocess.run([sys.executable, str(HERE / "archive_recompress.py"), "--apply", "--dry-run", "--root", str(root), "--list", str(lst),
                        "--lock", str(tmp_path / "l2.lock")], capture_output=True, text=True)
    assert r.returncode == 2


def test_root_must_be_an_opentallas_folder_in_both_modes(tmp_path):
    root, f, lst = make_root(tmp_path)
    other = tmp_path / "somebody-else"; root.rename(other)
    lst.write_text(str(other / "die" / f.parent.name / "6_final.odb") + "\n")
    for apply in (True, False):
        r = run(other, lst, apply=apply)
        assert r.returncode == 2 and "opentallas-*" in r.stderr
    assert not list(other.rglob("*.zst*"))
    link = tmp_path / "opentallas-link"; link.symlink_to(other)             # the name is judged after resolving links
    assert run(link, lst).returncode == 2


def test_a_path_with_a_partial_component_is_refused(tmp_path):
    root, f, lst = make_root(tmp_path)
    part = root / "die" / "u.partial"; part.mkdir()
    g = part / "6_final.def"; g.write_bytes(b"x y\n" * 4000); old = time.time() - 99999; os.utime(g, (old, old))
    h = root / "die" / "R12x_1.json.partial.def"; h.write_bytes(b"x y\n" * 4000); os.utime(h, (old, old))
    lst.write_text("%s\n%s\n" % (g, h))
    for apply in (True, False):
        r = run(root, lst, apply=apply)
        assert r.stdout.count(".partial component") == 2 and "OK\t" not in r.stdout
    assert not Path(str(g) + ".zst").exists() and not Path(str(h) + ".zst").exists() and g.read_bytes().startswith(b"x y")


def test_free_space_reserve_is_one_times_the_file_size(tmp_path, monkeypatch, capsys):
    root, f, lst = make_root(tmp_path)
    size = len(BODY)
    argv = ["--apply", "--root", str(root), "--list", str(lst), "--age-min", "60", "--lock", str(tmp_path / "lk"), "--min-free-gb", "0"]
    monkeypatch.setattr(A, "free_bytes", lambda r: size - 1)
    assert A.main(argv) == 0
    assert "SKIP-NOSPACE" in capsys.readouterr().out and not Path(str(f) + ".zst").exists()
    monkeypatch.setattr(A, "free_bytes", lambda r: size)
    assert A.main(argv) == 0 and Path(str(f) + ".zst").exists()


def test_the_switch_file_is_read_before_every_single_removal(tmp_path):
    root = tmp_path / "opentallas-test"; d = root / "die"; d.mkdir(parents=True)
    old = time.time() - 99999
    fs = []
    for n in ("a.def", "b.def", "c.def"):
        p = d / n; p.write_bytes((n.encode() + b" x y z\n") * 5000); os.utime(p, (old, old)); fs.append(p)
    lst = tmp_path / "list.txt"; lst.write_text("\n".join(str(p) for p in fs) + "\n")
    yes = tmp_path / "yes"; yes.write_text("yes\n")
    pull = fake_zstd(tmp_path, '[[ "$OUT" == *b.def.zst.partial ]] && rm -f "' + str(yes) + '"')       # the owner withdraws the yes while b.def is compressed
    r = run(root, lst, "--zstd", pull, "--delete-original", str(yes))
    assert r.returncode == 0, r.stdout
    assert not fs[0].exists() and fs[1].exists() and fs[2].exists()          # a.def removed; b.def and c.def kept (their .zst written)
    assert all(Path(str(p) + ".zst").exists() for p in fs)
