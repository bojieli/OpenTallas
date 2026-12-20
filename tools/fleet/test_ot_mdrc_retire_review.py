"""#15 review findings, pinned: odb-sha cache key, symlinked job dirs, the sha format check, the ot-delete SKIP handling, and the
decided-verdict-only release (UNVERIFIABLE / ERROR keep their scratch)."""
import hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import merged_drc_recorded as R
import ot_mdrc_retire as M
from test_ot_mdrc_retire import mk_out_drc_job, mk_rec_job, mk_recorded, mk_exported, FAKE_DELETE, FAKE_SKIP

BIG = 1 << 20          # odb_file() ignores anything under 1 MiB


def _odb(d, content, name="6_final.odb"):
    p = os.path.join(d, name)
    with open(p, "wb") as f:
        f.write(content)
    return p


def test_cache_key_changes_with_mtime_so_a_rewritten_odb_is_rehashed(tmp_path):
    a, b = b"A" * BIG, b"B" * BIG                       # same size
    d = tmp_path / "rec" / "j"
    d.mkdir(parents=True)
    p = _odb(str(d), a)
    os.utime(p, ns=(1_000_000_000, 1_000_000_000))
    cache = {}
    assert M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)[0] == "delete-candidate"
    _odb(str(d), b)                                     # rewritten in place, same path, same size ...
    os.utime(p, ns=(2_000_000_000, 2_000_000_000))      # ... new mtime
    assert M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)[0] == "keep"        # the OLD hash is not served
    assert M.classify_rec(str(d), {hashlib.sha256(b).hexdigest()}, cache)[0] == "delete-candidate"


def test_cache_key_changes_with_size(tmp_path):
    a, b = b"A" * BIG, b"A" * (BIG + 1)
    d = tmp_path / "rec" / "j"
    d.mkdir(parents=True)
    p = _odb(str(d), a)
    os.utime(p, ns=(1_000_000_000, 1_000_000_000))
    cache = {}
    M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)
    _odb(str(d), b)
    os.utime(p, ns=(1_000_000_000, 1_000_000_000))      # same mtime_ns, different size
    assert M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)[0] == "keep"
    assert M.classify_rec(str(d), {hashlib.sha256(b).hexdigest()}, cache)[0] == "delete-candidate"


def test_cache_key_changes_with_inode_so_a_renamed_in_replacement_is_rehashed(tmp_path):
    """same path, same size, same mtime_ns, different file (replaced by rename): only the inode tells them apart."""
    a, b = b"A" * BIG, b"B" * BIG
    d = tmp_path / "rec" / "j"
    d.mkdir(parents=True)
    p = _odb(str(d), a)
    os.utime(p, ns=(1_000_000_000, 1_000_000_000))
    cache = {}
    M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)
    tmp = _odb(str(d), b, name="new.tmp")
    os.utime(tmp, ns=(1_000_000_000, 1_000_000_000))
    os.replace(tmp, p)
    assert M.classify_rec(str(d), {hashlib.sha256(a).hexdigest()}, cache)[0] == "keep"
    assert M.classify_rec(str(d), {hashlib.sha256(b).hexdigest()}, cache)[0] == "delete-candidate"


def test_cache_key_is_per_path(tmp_path):
    a = b"A" * BIG
    d1, d2 = tmp_path / "rec" / "j1", tmp_path / "rec" / "j2"
    for d in (d1, d2):
        d.mkdir(parents=True)
        os.utime(_odb(str(d), a), ns=(1_000_000_000, 1_000_000_000))
    cache = {}
    M.classify_rec(str(d1), {hashlib.sha256(a).hexdigest()}, cache)
    M.classify_rec(str(d2), {hashlib.sha256(a).hexdigest()}, cache)
    assert len(cache) == 2                              # two paths, two entries, even with identical size/mtime/content


def test_symlinked_job_dirs_are_never_candidates(tmp_path):
    lane = tmp_path / "MERGED-DRC"
    real = mk_out_drc_job(str(tmp_path / "elsewhere"), "j", odb_sha="a" * 64)
    (lane / "out" / "drc").mkdir(parents=True)
    (lane / "rec").mkdir(parents=True)
    os.symlink(real, lane / "out" / "drc" / "linked")
    rdir, _ = mk_rec_job(str(tmp_path / "elsewhere"), "r")
    os.symlink(rdir, lane / "rec" / "linked")
    mk_out_drc_job(str(lane), "plain", odb_sha="b" * 64)        # control: a real dir is a candidate
    assert [os.path.basename(x) for x in M.out_drc_candidates(str(lane))] == ["plain"]
    assert M.rec_candidates(str(lane)) == []


def test_a_symlinked_recorded_job_dir_survives_an_apply_pass(tmp_path):
    lane = tmp_path / "MERGED-DRC"
    real = mk_out_drc_job(str(tmp_path / "elsewhere"), "j", odb_sha="a" * 64)
    (lane / "out" / "drc").mkdir(parents=True)
    os.symlink(real, lane / "out" / "drc" / "linked")
    fake = tmp_path / "fake-delete.py"
    fake.write_text("import sys, shutil, os\nif '--dry' in sys.argv: sys.exit(0)\nshutil.rmtree(os.path.realpath(sys.argv[-1]))\n")
    rec, exp = str(tmp_path / "rec.txt"), str(tmp_path / "exp.txt")
    mk_recorded(rec, ["a" * 64])
    mk_exported(exp, [])
    M.main(["--lane-root", str(lane), "--ot-delete", str(fake), "--merged-drc-recorded", rec, "--exported", exp, "--apply"])
    assert os.path.isdir(real)                          # the fake would follow the link: only the candidate filter protects it


def test_record_odb_sha_accepts_only_64_lowercase_hex(tmp_path):
    for i, bad in enumerate(("z" * 64, "A" * 64, "a" * 63, "a" * 65, "a" * 64 + "\n", "")):
        d = mk_out_drc_job(str(tmp_path / ("bad%d" % i)), "j", odb_sha=bad)
        assert M.record_odb_sha(d) is None, repr(bad)
        # and the classifier keeps even when the very same malformed string sits in the recorded list
        assert M.classify_out_drc(d, {bad})[0] == "keep", repr(bad)
    ok = mk_out_drc_job(str(tmp_path / "ok"), "j", odb_sha="a" * 64)
    assert M.record_odb_sha(ok) == "a" * 64


def _script(tmp_path, name, body):
    p = tmp_path / name
    p.write_text(body)
    return str(p)


def test_ot_delete_reports_a_skip_even_when_the_exit_code_is_0(tmp_path):
    """real ot-delete exits 0 on SKIP (stdout 'SKIP <path>: reason'); a SKIPped delete must not be counted as done."""
    skip = _script(tmp_path, "skip.py", FAKE_SKIP)
    assert M.ot_delete(skip, str(tmp_path), dry=False) is False
    assert M.ot_delete(skip, str(tmp_path), dry=True) is False
    ok = _script(tmp_path, "ok.py", "import sys\n")
    assert M.ot_delete(ok, str(tmp_path), dry=False) is True
    bad = _script(tmp_path, "bad.py", "import sys\nsys.exit(3)\n")
    assert M.ot_delete(bad, str(tmp_path), dry=False) is False


def test_a_skipped_real_delete_is_not_counted_as_deleted(tmp_path):
    lane = tmp_path / "MERGED-DRC"
    d = mk_out_drc_job(str(lane), "j", odb_sha="a" * 64)
    fake = _script(tmp_path, "skipreal.py", "import sys\nif '--dry' in sys.argv: sys.exit(0)\nprint('SKIP ' + sys.argv[-1] + ': x')\n")
    rec, exp, log = str(tmp_path / "rec.txt"), str(tmp_path / "exp.txt"), str(tmp_path / "log")
    mk_recorded(rec, ["a" * 64])
    mk_exported(exp, [])
    M.main(["--lane-root", str(lane), "--ot-delete", fake, "--merged-drc-recorded", rec, "--exported", exp, "--log", log, "--apply"])
    summ = json.loads(open(log).read().strip().splitlines()[-1])
    assert summ["deleted"] == 0 and summ["gb"] == 0
    assert os.path.isdir(d)


def test_the_dry_precheck_runs_before_the_real_delete(tmp_path):
    """a candidate whose --dry pre-check SKIPs is never handed to the real delete."""
    lane = tmp_path / "MERGED-DRC"
    d = mk_out_drc_job(str(lane), "j", odb_sha="a" * 64)
    fake = _script(tmp_path, "dryskip.py", "import sys, shutil\nif '--dry' in sys.argv:\n    print('SKIP ' + sys.argv[-1] + ': x')\n"
                   "else:\n    shutil.rmtree(sys.argv[-1])\n")
    rec, exp = str(tmp_path / "rec.txt"), str(tmp_path / "exp.txt")
    mk_recorded(rec, ["a" * 64])
    mk_exported(exp, [])
    M.main(["--lane-root", str(lane), "--ot-delete", fake, "--merged-drc-recorded", rec, "--exported", exp, "--apply"])
    assert os.path.isdir(d)


ROW = "{sha}\t{g}\tepyc8:/x/signoff\tqwen_compute\tcoll_core\t{v}\twhy\t2026-12-16\n"


def test_end_to_end_unverifiable_and_error_scratch_is_kept_but_pass_and_fail_are_released(tmp_path):
    """tsv -> merged_drc_recorded.build -> ot_mdrc_retire --apply: the verdict decides, not mere presence in the ledger."""
    lane = tmp_path / "MERGED-DRC"
    shas = {"PASS": "1" * 64, "FAIL": "2" * 64, "UNVERIFIABLE": "3" * 64, "ERROR": "4" * 64}
    dirs = {v: mk_out_drc_job(str(lane), v.lower(), odb_sha=s) for v, s in shas.items()}
    tsv, rec = str(tmp_path / "MERGED-DRC.tsv"), str(tmp_path / "recorded.txt")
    open(tsv, "w").writelines(ROW.format(sha=s, g="f" * 64, v=v) for v, s in shas.items())
    R.build(tsv, rec)
    fake = _script(tmp_path, "del.py", FAKE_DELETE)
    exp = str(tmp_path / "exp.txt")
    mk_exported(exp, [])
    M.main(["--lane-root", str(lane), "--ot-delete", fake, "--merged-drc-recorded", rec, "--exported", exp, "--apply"])
    assert not os.path.exists(dirs["PASS"]) and not os.path.exists(dirs["FAIL"])
    assert os.path.isdir(dirs["UNVERIFIABLE"]) and os.path.isdir(dirs["ERROR"])
