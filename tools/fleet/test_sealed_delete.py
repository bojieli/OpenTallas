"""SEALED-DELETE 12-22: ot-delete --sealed-receipt R [--execute] TREE.  Every refusal has a test that goes red when its check is removed (see MUTANTS in the PR)."""
import hashlib, importlib.machinery, importlib.util, json, os, subprocess, tarfile, time
from pathlib import Path

import pytest

import ot_delete_guard as G
import sealed_delete as S

P = str(Path(__file__).with_name("ot-delete"))
_l = importlib.machinery.SourceFileLoader("ot_delete_sealed", P)
D = importlib.util.module_from_spec(importlib.util.spec_from_loader("ot_delete_sealed", _l))
_l.exec_module(D)

OLD = time.time() - 5 * 86400


class Guard:
    """the guard contract sealed_delete uses; flags switch each refusal on"""
    def __init__(self, **kw):
        self.kw, self.sealed_ok_seen = kw, []

    def refuse(self, t, protected=None, sealed_ok=False):
        self.sealed_ok_seen.append(sealed_ok)
        return self.kw.get("refuse")

    def live_usage_refusal(self, t, *, fresh=False):
        return self.kw.get("live_now")

    def keep_refusal(self, t):
        return self.kw.get("keep")

    def lease_refusal(self, t):
        return self.kw.get("lease")


def age(root):
    for dp, dns, fns in os.walk(root):
        for n in dns + fns:
            p = os.path.join(dp, n)
            os.utime(p, (OLD, OLD), follow_symlinks=False)
    os.utime(root, (OLD, OLD))


def reage(tree):
    age(tree)


def mk(tmp_path, monkeypatch):
    """lane/area/tree (sealed, with a parent tree beside it holding the identical files) + an archive of the unique files on 'archhost'"""
    monkeypatch.setenv("OT_SEALED_DELETE_DIR", str(tmp_path / "records"))
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(tmp_path / "mf"))
    base = Path(os.path.realpath(tmp_path)) / "srv" / "claude" / "lane" / "area"
    tree, parent = base / "var" / "tree", base / "ref" / "tree"
    for t in (tree, parent):
        (t / "physical" / "a").mkdir(parents=True)
    for rel, txt in (("physical/a/same.txt", "shared bytes"), ("physical/a/same2.txt", "more shared")):
        (tree / rel).write_text(txt); (parent / rel).write_text(txt)
    (tree / ".fork.json").write_text('{"sealed": 1}')
    (tree / "physical/a/own1.txt").write_text("only in the fork 1")
    (tree / "physical/a/own2.bin").write_bytes(os.urandom(5000))
    (tree / "link").symlink_to("physical/a/own1.txt")
    age(tree); age(parent)
    uniq = [".fork.json", "physical/a/own1.txt", "physical/a/own2.bin", "link"]
    arch = tmp_path / "arch" / "tree_unique.tar"
    arch.parent.mkdir()
    with tarfile.open(arch, "w") as tf:
        for r in uniq:
            tf.add(tree / r, arcname=r)
    rc = S.build_receipt(str(tree), dict(host="archhost", path=str(arch), sha256=S.sha_file(str(arch)), bytes=arch.stat().st_size),
                         [str(parent)], [], str(tmp_path / "receipt.json"))
    return tree, parent, arch, tmp_path / "receipt.json"


def runner(host, argv):
    r = subprocess.run(argv, capture_output=True, text=True)
    return r.returncode, r.stdout


def go(tree, receipt, execute=False, g=None, **kw):
    out = []
    rc = S.sealed_delete(str(tree), str(receipt), execute, g or Guard(), runner=runner, out=out.append, rmtree=kw.pop("rmtree", None), **kw)
    return rc, "\n".join(out)


def refused(tree, receipt, why, **kw):
    rc, out = go(tree, receipt, **kw)
    assert rc == 1 and "sealed delete refused" in out and why in out, out
    assert tree.exists()


def test_receipt_builder_splits_unique_from_parent_identical(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc = json.loads(rcp.read_text())
    uniq = dict(l.split("\t")[::-1] for l in (tmp_path / "receipt.json.unique.tsv").read_text().split("\n") if l)
    assert set(uniq) == {".fork.json", "physical/a/own1.txt", "physical/a/own2.bin", "link"} and rc["schema"] == S.SCHEMA


def test_dry_run_is_the_default_and_writes_a_record(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc, out = go(tree, rcp)
    assert rc == 0 and "VERIFIED" in out and "WOULD-DELETE" in out and "DELETED" not in out and (tree / "physical").exists()
    rec = json.loads(next((tmp_path / "records").glob("*dry-*.json")).read_text())
    assert rec["dry_run"] is True and rec["receipt_sha256"] == S.sha_file(str(rcp)) and rec["files"] == 6


def test_execute_deletes_only_the_tree_and_records_first(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    g = Guard()
    rc, out = go(tree, rcp, execute=True, g=g)
    assert rc == 0 and "DELETED" in out and not tree.exists()
    assert (parent / "physical/a/same.txt").read_text() == "shared bytes" and arch.exists()
    assert any(tmp_path.joinpath("records").glob("*delete-*.json")) and any((tmp_path / "mf").rglob("*.jsonl.gz"))
    assert g.sealed_ok_seen and all(g.sealed_ok_seen)                      # the guard was asked with the sealed marker allowed, nothing else relaxed


def test_cli_flags_dry_by_default_and_execute(tmp_path, monkeypatch, capsys):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    fake = tmp_path / "fakessh"; fake.write_text('#!/bin/sh\nshift\nexec sh -c "$1"\n'); fake.chmod(0o755)     # "ssh HOST CMD": runs CMD here
    monkeypatch.setenv("OT_SEALED_SSH", str(fake))
    monkeypatch.setenv("OT_MARKER_RELEASE_LOG", str(tmp_path / "rel.jsonl"))
    monkeypatch.setenv("OT_MARKER_REFUSAL_LOG", str(tmp_path / "ref.jsonl"))
    assert D.main(["--sealed-receipt=" + str(rcp), "--execute", str(tree)], guard=Guard()) == 1 and tree.exists()      # KEEP-MARKERS 12-25: its .fork.json needs a release
    assert "keep marker" in capsys.readouterr().out
    rel = ["--release", str(tree), "LANE-X", "bytes archived, receipt attached"]
    assert D.main(["--sealed-receipt", str(rcp)] + rel + [str(tree)], guard=Guard()) == 0 and tree.exists()
    assert D.main(["--sealed-receipt=" + str(rcp), "--execute"] + rel + [str(tree)], guard=Guard()) == 0 and not tree.exists()
    assert D.main(["--execute", str(tree)], guard=Guard()) == 2             # --execute alone is not an ordinary delete
    assert D.main(["--sealed-receipt", str(rcp), "a", "b"], guard=Guard()) == 2


def test_refuse_receipt_for_another_tree(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    refused(parent, rcp, "receipt is for")


def test_refuse_archive_on_this_host(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc = json.loads(rcp.read_text()); rc["archive"]["host"] = S.me(); rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "on THIS host")


def test_refuse_archive_sha_mismatch(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc = json.loads(rcp.read_text()); rc["archive"]["sha256"] = "0" * 64; rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "sha256")


def test_refuse_archive_size_or_missing(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc = json.loads(rcp.read_text()); rc["archive"]["bytes"] += 1; rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "missing or")
    arch.unlink()
    refused(tree, rcp, "missing or")


def test_refuse_archive_lacking_a_unique_member(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    with tarfile.open(arch, "w") as tf:
        tf.add(tree / ".fork.json", arcname=".fork.json")               # the other unique files are not in it
    rc = json.loads(rcp.read_text()); rc["archive"].update(sha256=S.sha_file(str(arch)), bytes=arch.stat().st_size); rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "not a member of any archive")


def test_refuse_file_added_after_the_receipt(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (tree / "late.txt").write_text("new"); reage(tree)
    refused(tree, rcp, "changed since the receipt")


def test_refuse_file_modified_after_the_receipt(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (tree / "physical/a/own1.txt").write_text("only in the fork 9"); reage(tree)
    refused(tree, rcp, "changed since the receipt")


def test_refuse_parent_identical_file_whose_parent_changed(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (parent / "physical/a/same.txt").write_text("different")
    refused(tree, rcp, "not in the receipt and not identical")


def test_refuse_parent_tree_gone(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    subprocess.run(["rm", "-rf", str(parent)])
    refused(tree, rcp, "does not exist")


def test_store_object_counts_as_a_parent(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    sha = S.sha_file(str(tree / "physical/a/same2.txt"))
    obj = tmp_path / "store" / "objects" / sha[:2] / sha
    obj.parent.mkdir(parents=True); obj.write_text("more shared")
    rc = json.loads(rcp.read_text()); rc["references"] = [{"tree": str(parent)}, {"store": str(tmp_path / "store")}]
    (parent / "physical/a/same.txt").write_text("changed")
    rc["_dummy"] = 1; rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "same.txt")                                          # same2.txt is covered by the store, same.txt by nothing now


def test_refuse_young_tree(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    os.utime(tree / "physical/a/own2.bin", None)
    refused(tree, rcp, "written 0 h ago", min_age_s=48 * 3600)
    rc, out = go(tree, rcp, min_age_s=0)
    assert rc == 0


def test_young_default_is_48_hours():
    assert S.MIN_AGE_S == 48 * 3600


@pytest.mark.parametrize("flag,why", [("refuse", "a running process"), ("keep", ".keep file"), ("lease", "leased by")])
def test_guard_refusals_stay(tmp_path, monkeypatch, flag, why):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    refused(tree, rcp, why, g=Guard(**{flag: why}))


def test_refuse_process_that_starts_after_verification(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc, out = go(tree, rcp, execute=True, g=Guard(live_now="a running process uses it"))
    assert rc == 1 and "a running process uses it" in out and tree.exists()


def test_refuse_kit_file_naming_the_tree(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    kit = tree.parent.parent.parent
    (kit / "config.mk").write_text(f"BASE={tree}\n")
    refused(tree, rcp, "names the tree")


def test_refuse_symlinked_tree_and_noncanonical(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    ln = tree.parent / "lnk"; ln.symlink_to(tree)
    rc, out = go(ln, rcp)
    assert rc == 1 and "not a real directory" in out


def test_refuse_fifo_in_tree(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    os.mkfifo(tree / "pipe")
    refused(tree, rcp, "fifo")


def test_symlink_pointing_outside_is_never_followed(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    outside = tmp_path / "outside"; outside.mkdir(); (outside / "keep.txt").write_text("keep")
    (tree / "evil").symlink_to(outside); reage(tree)
    refused(tree, rcp, "changed since the receipt")                         # the new link is not in the receipt
    (tree / "evil").unlink()
    (tree / "link").unlink(); (tree / "link").symlink_to(outside); reage(tree)   # a receipt-listed name now pointing elsewhere
    refused(tree, rcp, "changed since the receipt")
    assert (outside / "keep.txt").read_text() == "keep"


def test_hard_links_to_outside_files_survive(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    outside = tmp_path / "store_obj"; outside.write_bytes((tree / "physical/a/own2.bin").read_bytes())
    os.unlink(tree / "physical/a/own2.bin"); os.link(outside, tree / "physical/a/own2.bin"); os.utime(outside, (OLD, OLD)); reage(tree)
    sha_before = S.sha_file(str(outside))
    rc, out = go(tree, rcp, execute=True)
    assert rc == 0 and not tree.exists() and outside.exists() and S.sha_file(str(outside)) == sha_before and outside.stat().st_nlink == 1


def test_tree_changed_between_verification_and_delete(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    real = S.walk_stat
    def late(t, *a):
        (Path(t) / "appeared.txt").write_text("x")
        return real(t, *a)
    monkeypatch.setattr(S, "walk_stat", late)
    rc, out = go(tree, rcp, execute=True)
    assert rc == 1 and "changed while it was being verified" in out and (tree / "physical").exists()


def test_unusable_receipt(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc = json.loads(rcp.read_text()); rc["schema"] = "sealed-tree-archive-receipt-v0"; rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    rc_, out = go(tree, rcp)
    assert rc_ == 1 and "receipt unusable" in out and tree.exists()


def test_unique_list_must_match_its_sha(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (tmp_path / "receipt.json.unique.tsv").write_text("0" * 64 + "\tphysical/a/own1.txt\n")
    rc_, out = go(tree, rcp)
    assert rc_ == 1 and "does not match its sha256" in out


# the real guard: only the TREE'S OWN sealed marker is answered by the receipt
def _lane(tmp_path):
    return Path(os.path.realpath(tmp_path)) / "srv" / "claude" / "lane"


def test_real_guard_ordinary_delete_still_refuses_a_sealed_tree(tmp_path):
    t = _lane(tmp_path) / "a" / "tree"; t.mkdir(parents=True); (t / ".fork.json").write_text("{}")
    assert "sealed source tree" in G.sealed_refusal(str(t))
    assert G.sealed_refusal(str(t), root_marker_ok=True) is None


def test_real_guard_ancestor_marker_and_source_dirs_still_refuse(tmp_path):
    top = _lane(tmp_path) / "a"; top.mkdir(parents=True); (top / "sealed.json").write_text("{}")
    t = top / "b" / "tree"; t.mkdir(parents=True); (t / ".fork.json").write_text("{}")
    assert "sealed source tree" in (G.sealed_refusal(str(t), root_marker_ok=True) or "")
    src = _lane(tmp_path) / "x" / "tree_mat" / "source_1"
    assert "tree_mat/source_" in (G.sealed_refusal(str(src), root_marker_ok=True) or "")


def test_receipt_sha_of_a_unique_file_is_checked_not_just_the_name(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    tsv = tmp_path / "receipt.json.unique.tsv"
    tsv.write_text(tsv.read_text().replace(S.sha_file(str(tree / "physical/a/own1.txt")), "1" * 64))
    rc = json.loads(rcp.read_text()); rc["unique_list"]["sha256"] = S.sha_file(str(tsv)); rc["archives"] = [rc["archive"]]; rcp.write_text(json.dumps(rc))
    refused(tree, rcp, "in the receipt with another sha256")


def test_parent_file_of_the_same_size_but_other_bytes_is_not_identical(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (parent / "physical/a/same.txt").write_text("shared bytez")           # same length as 'shared bytes'
    refused(tree, rcp, "same.txt")


def test_directory_mtime_alone_is_enough_to_refuse(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    os.utime(tree, None)
    refused(tree, rcp, "tree directory itself")


def test_fifo_is_reported_not_skipped(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    os.mkfifo(tree / "pipe"); reage(tree)
    refused(tree, rcp, "fifo")


def test_guard_list_form_is_asked_with_the_sealed_marker_allowed_too(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    g = Guard()
    rc, out = go(tree, rcp, g=g, protected=set())
    assert rc == 0 and g.sealed_ok_seen == [True]


def test_ordinary_refuse_never_allows_the_sealed_marker(monkeypatch, tmp_path):
    seen = []
    monkeypatch.setattr(G, "sealed_refusal", lambda t, ptext=None, root_marker_ok=False: seen.append(root_marker_ok) or "sealed")
    monkeypatch.setattr(G, "keep_tree_up", lambda t, now=None: None)
    monkeypatch.setenv("OT_GUARD_LEGACY", "")
    t = str(Path(os.path.realpath(tmp_path)) / "a" / "b" / "c" / "d" / "tree")
    os.makedirs(t)
    assert G.refuse(t) == "sealed" and G.refuse(t, sealed_ok=True) == "sealed" and seen == [False, True]


def _rewrite_archive(rc_path, arch, members):
    with tarfile.open(arch, "w") as tf:
        for name, data in members:
            ti = tarfile.TarInfo(name); ti.size = len(data)
            import io
            tf.addfile(ti, io.BytesIO(data))
    rc = json.loads(rc_path.read_text()); rc["archive"].update(sha256=S.sha_file(str(arch)), bytes=arch.stat().st_size); rc["archives"] = [rc["archive"]]; rc_path.write_text(json.dumps(rc))


def test_archive_member_with_other_content_is_refused(tmp_path, monkeypatch):
    """PR-REVIEW #729 hole 1: right names, right size, WRONG bytes (a file changed after archiving)"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    members = [(".fork.json", (tree / ".fork.json").read_bytes()), ("physical/a/own1.txt", b"X" * len((tree / "physical/a/own1.txt").read_bytes())),
               ("physical/a/own2.bin", (tree / "physical/a/own2.bin").read_bytes())]
    _rewrite_archive(rcp, arch, members + [("link", b"")])
    refused(tree, rcp, "differs from the tree file")


def test_archive_with_empty_members_is_refused(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    _rewrite_archive(rcp, arch, [(".fork.json", b""), ("physical/a/own1.txt", b""), ("physical/a/own2.bin", b""), ("link", b"")])
    refused(tree, rcp, "differs from the tree file")


def test_archive_member_of_other_size_is_refused(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    _rewrite_archive(rcp, arch, [(".fork.json", (tree / ".fork.json").read_bytes()), ("physical/a/own1.txt", (tree / "physical/a/own1.txt").read_bytes() + b"+"),
                                 ("physical/a/own2.bin", (tree / "physical/a/own2.bin").read_bytes()), ("link", b"")])
    refused(tree, rcp, "differs from the tree file")


def test_archive_of_a_file_changed_on_the_tree_side_is_refused_even_when_receipt_matches(tmp_path, monkeypatch):
    """tree file changed AND receipt rebuilt from the changed tree, archive still old: only the member hash check catches it"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    (tree / "physical/a/own2.bin").write_bytes(os.urandom(5000)); reage(tree)
    S.build_receipt(str(tree), json.loads(rcp.read_text())["archive"], [str(parent)], [], str(rcp))
    refused(tree, rcp, "differs from the tree file")


def test_build_refuses_the_tree_itself_or_inside_or_above_as_a_parent(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    a = json.loads(rcp.read_text())["archive"]
    for ref in (tree, tree / "physical", tree.parent, tree.parent.parent):
        with pytest.raises(SystemExit, match="is the tree, contains it or lies inside it"):
            S.build_receipt(str(tree), a, [str(ref)], [], str(tmp_path / "x.json"))


def test_verify_refuses_such_references_in_a_receipt_too_symlink_and_bind_alike(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    alias = tmp_path / "alias"; alias.symlink_to(tree)                      # a path that resolves to the tree (a bind mount shows the same dev/ino)
    for ref in (str(tree), str(tree / "physical"), str(tree.parent), str(alias)):
        rc = json.loads(rcp.read_text()); rc["references"] = [{"tree": ref}]; r2 = tmp_path / "r2.json"; r2.write_text(json.dumps(rc))
        refused(tree, r2, "is the tree, contains it or lies inside it")


def test_all_reference_receipt_needs_the_explicit_switch(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    for r in ("physical/a/own1.txt", "physical/a/own2.bin", ".fork.json"):                  # make every file a copy in the parent
        (parent / r).write_bytes((tree / r).read_bytes()); os.utime(parent / r, (OLD, OLD))
    os.unlink(tree / "link"); (tree / "link").symlink_to("physical/a/own1.txt")
    os.unlink(tree / "link"); reage(tree)
    rc = S.build_receipt(str(tree), json.loads(rcp.read_text())["archive"], [str(parent)], [], str(rcp))
    refused(tree, rcp, "nothing in this receipt is archived")
    out = []
    code = S.sealed_delete(str(tree), str(rcp), False, Guard(), runner=runner, out=out.append, allow_all_reference=True)
    assert code == 0 and "WOULD-DELETE" in "\n".join(out)


def test_cli_switch_allow_all_reference_belongs_to_the_receipt_mode(tmp_path):
    assert D.main(["--allow-all-reference", str(tmp_path)], guard=Guard()) == 2


def test_failed_manifest_write_stops_before_the_first_unlink(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    blocker = tmp_path / "blocker"; blocker.write_text("a file, not a directory")
    monkeypatch.setenv("OT_DELETE_MANIFEST_DIR", str(blocker / "sub"))
    gone = []
    rc, out = go(tree, rcp, execute=True, rmtree=lambda t: gone.append(t))
    assert rc == 1 and "manifest could not be written" in out and gone == [] and (tree / "physical").exists()


def test_bind_mount_like_alias_is_caught_by_device_and_inode_not_by_name(tmp_path, monkeypatch):
    """a bind mount of the tree has another path and the same (st_dev, st_ino): the names cannot tell, the identity can"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    alias = tmp_path / "alias"; alias.symlink_to(tree)
    above = tree.parent
    monkeypatch.setattr(S.os.path, "realpath", lambda p: str(p))            # names only: no resolving
    assert S.reference_problems(str(tree), [{"tree": str(alias)}])
    monkeypatch.undo()
    bind_above = tmp_path / "alias_above"; bind_above.symlink_to(above)
    monkeypatch.setattr(S.os.path, "realpath", lambda p: str(p))
    assert S.reference_problems(str(tree), [{"tree": str(bind_above)}])


def test_two_archives_cover_what_one_lacks_and_each_is_verified(tmp_path, monkeypatch):
    """COORD 12-22: varF2 had 12 files the first tar lacks: a second tar listed in the receipt"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    with tarfile.open(arch, "w") as tf:                                      # the first archive lacks own2.bin and the link
        tf.add(tree / ".fork.json", arcname=".fork.json"); tf.add(tree / "physical/a/own1.txt", arcname="physical/a/own1.txt")
    a2 = tmp_path / "arch" / "second.tar"
    with tarfile.open(a2, "w") as tf:
        tf.add(tree / "physical/a/own2.bin", arcname="physical/a/own2.bin"); tf.add(tree / "link", arcname="link")
    A1 = dict(host="archhost", path=str(arch), sha256=S.sha_file(str(arch)), bytes=arch.stat().st_size)
    A2 = dict(host="archhost", path=str(a2), sha256=S.sha_file(str(a2)), bytes=a2.stat().st_size)
    S.build_receipt(str(tree), A1, [str(parent)], [], str(rcp))                # one archive: refused
    refused(tree, rcp, "not a member of any archive")
    S.build_receipt(str(tree), A1, [str(parent)], [], str(rcp), extra_archives=[A2])
    rc_, out = go(tree, rcp)
    assert rc_ == 0 and "2 archive(s)" in out
    bad = json.loads(rcp.read_text()); bad["archives"][1]["sha256"] = "0" * 64; rcp.write_text(json.dumps(bad))
    refused(tree, rcp, "sha256")                                              # the second archive is checked like the first
    bad["archives"][1]["sha256"] = A2["sha256"]; bad["archives"][1]["host"] = S.me(); rcp.write_text(json.dumps(bad))
    refused(tree, rcp, "on THIS host")


def _leftovers(tree):
    return [p for p in tree.parent.iterdir() if ".deleting-" in p.name]


def test_tree_is_renamed_before_manifest_and_old_path_is_gone_meanwhile(tmp_path, monkeypatch):
    """PR-REVIEW #729: a writer using the old path fails from the rename on"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    seen = {}
    real = S.write_manifest
    def hook(t, name_as=None):
        seen["old_exists"], seen["moved"] = tree.exists(), t
        return real(t, name_as)
    monkeypatch.setattr(S, "write_manifest", hook)
    rc, out = go(tree, rcp, execute=True)
    assert rc == 0 and seen["old_exists"] is False and ".deleting-" in seen["moved"] and not tree.exists() and _leftovers(tree) == []


def test_file_added_during_the_manifest_write_stops_and_restores(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    real = S.write_manifest
    def hook(t, name_as=None):
        r = real(t, name_as)
        (Path(t) / "physical/a/late.txt").write_text("late")          # after the manifest walk, before the first unlink
        return r
    monkeypatch.setattr(S, "write_manifest", hook)
    gone = []
    rc, out = go(tree, rcp, execute=True, rmtree=lambda t: gone.append(t))
    assert rc == 1 and "renamed back" in out and gone == [] and (tree / "physical/a/late.txt").exists() and _leftovers(tree) == []


def test_file_added_before_the_manifest_walk_stops_and_restores(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    real = S.write_manifest
    def hook(t, name_as=None):
        (Path(t) / "physical/a/late.txt").write_text("late")
        return real(t, name_as)
    monkeypatch.setattr(S, "write_manifest", hook)
    rc, out = go(tree, rcp, execute=True, rmtree=lambda t: pytest.fail("deleted"))
    assert rc == 1 and "renamed back" in out and (tree / "physical/a/late.txt").exists()


def test_manifest_file_set_must_equal_the_verified_set(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    real = S.write_manifest
    monkeypatch.setattr(S, "write_manifest", lambda t, name_as=None: (lambda r: (r[0], r[1] - {"physical/a/own1.txt"}))(real(t, name_as)))
    rc, out = go(tree, rcp, execute=True, rmtree=lambda t: pytest.fail("deleted"))
    assert rc == 1 and "file set differs" in out and tree.exists() and _leftovers(tree) == []


def test_open_handle_seen_after_the_rename_stops_and_restores(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    class G2(Guard):
        n = 0
        def live_usage_refusal(self, t, *, fresh=False):
            G2.n += 1
            return "a running process uses it" if ".deleting-" in t else None
    rc, out = go(tree, rcp, execute=True, g=G2(), rmtree=lambda t: pytest.fail("deleted"))
    assert rc == 1 and "a running process uses it" in out and "renamed back" in out and tree.exists() and _leftovers(tree) == []


def test_old_path_handles_are_checked_too(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    class G3(Guard):
        def live_usage_refusal(self, t, *, fresh=False):
            return "a command line names the old path" if ".deleting-" not in t else None
    rc, out = go(tree, rcp, execute=True, g=G3(), rmtree=lambda t: pytest.fail("deleted"))
    assert rc == 1 and "names the old path" in out and tree.exists()


def test_rename_back_failure_is_loud(tmp_path, monkeypatch):
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    real = os.rename
    calls = []
    def ren(a, b):
        calls.append((a, b))
        if len(calls) == 2:
            raise OSError("busy")
        return real(a, b)
    monkeypatch.setattr(S.os, "rename", ren)
    rc, out = go(tree, rcp, execute=True, g=Guard(live_now="x"), rmtree=lambda t: pytest.fail("deleted"))
    assert rc == 1 and "rename back FAILED" in out and ".deleting-" in out


def test_live_usage_is_checked_once_more_directly_before_chmod_and_rmtree(tmp_path, monkeypatch):
    """PR-REVIEW #729: a process that opens the tree between the manifest and the delete"""
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    class G4(Guard):
        calls = 0
        def live_usage_refusal(self, t, *, fresh=False):
            G4.calls += 1
            return "opened after the manifest" if G4.calls > 2 else None          # calls 1-2: the two names after the rename; 3rd: before chmod
    chmods = []
    monkeypatch.setattr(S, "make_writable", lambda t: chmods.append(t))
    rc, out = go(tree, rcp, execute=True, g=G4())
    assert rc == 1 and "opened after the manifest" in out and "renamed back" in out and chmods == [] and tree.exists()


def test_manifest_carries_the_original_name(tmp_path, monkeypatch):
    import gzip
    tree, parent, arch, rcp = mk(tmp_path, monkeypatch)
    rc, out = go(tree, rcp, execute=True)
    mf = next((tmp_path / "mf").rglob("*.jsonl.gz"))
    head = json.loads(gzip.open(mf, "rt").readline())
    assert rc == 0 and head["tree"] == str(tree) and ".deleting-" in head["walked"] and ".deleting-" not in mf.name
