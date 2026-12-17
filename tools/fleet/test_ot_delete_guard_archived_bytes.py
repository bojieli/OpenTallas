"""ARCHIVED-BYTES 12-16 (COORD ruling): a counted database is released by the delete guard only when an archive copy of its BYTES was verified (exists,
INDEX size, INDEX sha256).  12-16: 674 of 905 counted shas rested on RTX-FULL-AGI-META rows whose rtx-pro 6_final.odb no longer existed, and the guard
released them because exported_records.txt listed every INDEX ODB sha.  Fixture: the real INDEX columns and statuses, archive roots under tmp."""
import hashlib, os, shlex, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "autopilot"))
sys.path.insert(0, str(HERE.parent / "die_plan"))
import ot_delete_guard as G  # noqa: E402
import auto_export as AE  # noqa: E402

HDR = "die\telement\tkind\trecord\tdb\trtx_db\tsize\tsha256\tpack\tmeta\tstatus\tsrc"


def body(tag):
    return (b"routed-database-%s-" % tag.encode()) * 60000      # > 1 MiB, one content per unit


def sha(b):
    return hashlib.sha256(b).hexdigest()


class World:
    """an AGIdock root, an rtx-pro root, a build-host tree and the INDEX that ties them (rows as auto_export writes them)"""

    def __init__(self, tmp, monkeypatch):
        self.tmp = tmp
        self.agi, self.rtx = tmp / "archive" / "opentallas-signed-1114", tmp / "home" / "signed-export-1114"
        monkeypatch.setattr(AE, "AGI_ROOT", str(self.agi))
        monkeypatch.setattr(AE, "RTX_ROOT", str(self.rtx))
        monkeypatch.setattr(AE, "STATE", str(tmp / "hub-state"))
        self.kit = tmp / "srv" / "opentallas-scratch2" / "claude" / "LANE" / "attempt"
        self.rows, self.counted = [], {}
        self.b = {}

    def unit(self, name, status, counted=True, agi_bytes=None, rtx_bytes=None, on_host=True):
        """agi_bytes / rtx_bytes: the bytes present at the archive path (None: absent); the INDEX always states the true size + sha of the database"""
        b = body(name)
        s = sha(b)
        self.b[name] = b
        sha10 = s[:10]
        db = ""
        if status != "RTX-FULL-AGI-META":                       # split units carry an empty AGIdock db column
            db = str(self.agi / "s81" / name / "6_final.odb")
            if agi_bytes is not None:
                Path(db).parent.mkdir(parents=True, exist_ok=True)
                Path(db).write_bytes(agi_bytes)
        rdir = self.rtx / "s81" / ("%s__ax_%s" % (name, sha10))
        rdir.mkdir(parents=True, exist_ok=True)
        (rdir / "signoff.json").write_text("{}")                # what is left in the real dirs: signoff/face_guard/land_slots json
        rtx_db = str(rdir / "6_final.odb")
        if rtx_bytes is not None:
            Path(rtx_db).write_bytes(rtx_bytes)
        self.rows.append(["s81", name, "t", "0" * 64, db, rtx_db, str(len(b)), s, "", str(self.agi / "s81" / name / "signoff.json"), status,
                          "AUTO-EXPORT-1118 epyc8:/srv/x R-MINIMAL SIGNED TT 1 FF 1"])
        if counted:
            self.counted[s] = name
        if on_host:
            d = self.kit / name / "results"
            d.mkdir(parents=True, exist_ok=True)
            (d / "6_final.odb").write_bytes(b)
        return s

    def write_index(self, root):
        root.mkdir(parents=True, exist_ok=True)
        (root / "INDEX.tsv").write_text(HDR + "\n" + "".join("\t".join(r) + "\n" for r in self.rows))

    def local_agi(self, items):
        return AE.verify_bytes(items, str(self.tmp / "agi-cache.json"), 1e9, AE.ARCHIVE_REVERIFY_S)

    def publish(self, monkeypatch, verify_agi=None, rtx_report=True, now=None):
        """hub drain -> archived_dbs.txt; rtx-pro report first (unless rtx_report is False); the guard reads the files the builders wrote"""
        self.write_index(self.rtx)
        os.makedirs(AE.STATE, exist_ok=True)
        if rtx_report:
            rep = AE.rtx_verified_report(root=str(self.rtx), cache_path=str(self.tmp / "rtx-cache.json"), budget_s=1e9, now=now)
            Path(AE.STATE, "rtx_verified_dbs.txt").write_text(rep)
        text = AE.build_guard_archived(AE.parse_index(HDR + "\n" + "".join("\t".join(r) + "\n" for r in self.rows)),
                                       verify_agi=verify_agi or self.local_agi, counted=set(self.counted), now=now)
        lst = self.tmp / "guard" / "archived_dbs.txt"
        lst.parent.mkdir(parents=True, exist_ok=True)
        lst.write_text(text)
        cl = self.tmp / "guard" / "counted_dbs.txt"
        cl.write_text("# built %d enabled 1\n" % time.time() + "".join("%s\t%s\ts81\n" % kv for kv in self.counted.items()))
        monkeypatch.setattr(G, "ARCHIVED_LIST", str(lst))
        monkeypatch.setattr(G, "COUNTED_LIST", str(cl))
        return text

    def refusal(self, name):
        return G.counted_db_refusal(str(self.kit / name), cache_path=str(self.tmp / "odb-cache.json"), alert_path=str(self.tmp / "alerts.log"))


def incident_world(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("meta_only", "RTX-FULL-AGI-META")                                                       # (a) the 674: rtx_db gone, no AGIdock db
    w.unit("both_ok", "ARCHIVED-BOTH", agi_bytes=body("both_ok"))                                   # (b) AGIdock bytes verified
    w.unit("rtx_ok", "RTX-FULL-AGI-META", rtx_bytes=body("rtx_ok"))                                 # (b) rtx-pro bytes verified
    w.unit("sha_bad", "ARCHIVED-BOTH-NO-VIEWPACK", agi_bytes=body("sha_bax"))                      # (c) same size, other content
    w.unit("rtx_sha_bad", "RTX-FULL-AGI-META", rtx_bytes=body("rtx_sha_bax"))                      # (c) on rtx-pro
    w.unit("size_bad", "ARCHIVED-AGIDOCK-1106-RTX-PENDING", agi_bytes=body("size_bad")[:-7])       # size differs
    w.unit("agi_gone", "ARCHIVED-BOTH")                                                             # (a) AGIdock db path in the row, bytes gone
    w.unit("not_counted", "RTX-FULL-AGI-META", counted=False)                                       # (f)
    return w


def test_a_meta_only_row_with_missing_rtx_db_is_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish(monkeypatch)
    assert text.startswith("# archived-bytes-verified ")
    assert w.counted and all(s not in text for s, n in w.counted.items() if n == "meta_only")
    why = w.refusal("meta_only")
    assert why and "meta_only" in why and "not archived" in why and "untrusted" not in why
    # the incident: exported_records.txt (still built for the signed-record rules) lists it, and the guard no longer reads it for counted databases
    monkeypatch.setattr(AE, "HOME", str(tmp_path / "hubhome"))
    AE.write_guard_exported(dict(units={}), w.rows, (), push=False, git_dir=str(tmp_path / "no.git"))
    exl = (tmp_path / "hubhome" / ".local/state/ot-delete-guard/exported_records.txt").read_text()
    assert sha(w.b["meta_only"]) in exl
    monkeypatch.setattr(G, "EXPORTED_LIST", str(tmp_path / "hubhome" / ".local/state/ot-delete-guard/exported_records.txt"))
    assert "meta_only" in w.refusal("meta_only")


def test_b_verified_bytes_release_on_agidock_and_rtx(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish(monkeypatch)
    assert "%s\tagidock\t" % sha(w.b["both_ok"]) in text
    assert "%s\trtx-pro\t" % sha(w.b["rtx_ok"]) in text
    assert w.refusal("both_ok") is None
    assert w.refusal("rtx_ok") is None


def test_c_size_match_but_sha_mismatch_is_not_released(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    w.publish(monkeypatch)
    assert len(body("sha_bax")) == len(w.b["sha_bad"])
    for n in ("sha_bad", "rtx_sha_bad", "size_bad", "agi_gone"):
        why = w.refusal(n)
        assert why and n in why and "not archived" in why, n


def test_d_legacy_or_unverified_header_fails_closed(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    text = w.publish(monkeypatch)
    rows = text.split("\n", 1)[1]
    lst = Path(G.ARCHIVED_LIST)
    for head in ("# built %d (auto_export drain: INDEX record + ODB shas, ledger done, main records)" % time.time(),
                 "# archived-bytes-UNVERIFIED %d AGIdock byte verification failed" % time.time(),
                 "# archived-bytes-verified %d" % (time.time() - (G.ARCHIVED_MAX_AGE_H + 1) * 3600),
                 "# archived-bytes-verified %d" % (time.time() + 7200),
                 "garbage"):
        lst.write_text(head + "\n" + rows)                               # the very rows of a verified list, under an untrusted header
        why = w.refusal("both_ok")
        assert why and "untrusted" in why, head
        assert w.refusal("not_counted") is None, head                   # (f) holds under a failed list too
    assert "FAIL-CLOSED" in (tmp_path / "alerts.log").read_text()
    lst.unlink()
    assert "untrusted" in w.refusal("both_ok")


def test_e_unreachable_source_is_not_marked_verified(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)

    def down(items):
        raise RuntimeError("ssh: connect to host 155.103.253.53 port 22: Connection timed out")
    text = w.publish(monkeypatch, verify_agi=down)
    assert text.startswith("# archived-bytes-UNVERIFIED ") and len(text.splitlines()) == 1
    assert "untrusted" in w.refusal("both_ok")
    # rtx-pro report missing (rtx-pull not reporting) -> unverified as well
    Path(AE.STATE, "rtx_verified_dbs.txt").unlink()
    text = w.publish(monkeypatch, rtx_report=False)
    assert text.startswith("# archived-bytes-UNVERIFIED ") and "rtx-pro" in text
    assert "untrusted" in w.refusal("both_ok")
    # rtx-pro report older than its bound -> unverified
    old = time.time() - (AE.RTX_REPORT_MAX_AGE_H + 1) * 3600
    w.write_index(w.rtx)
    Path(AE.STATE, "rtx_verified_dbs.txt").write_text(AE.rtx_verified_report(root=str(w.rtx), cache_path=str(tmp_path / "r.json"), budget_s=1e9, now=old))
    text = AE.build_guard_archived(w.rows, verify_agi=w.local_agi)
    assert text.startswith("# archived-bytes-UNVERIFIED ") and "h old" in text


def test_f_non_counted_odb_unaffected(tmp_path, monkeypatch):
    w = incident_world(tmp_path, monkeypatch)
    w.publish(monkeypatch)
    assert w.refusal("not_counted") is None


def test_agidock_verify_runs_the_shipped_source(tmp_path, monkeypatch):
    """agidock_verify ships verify_bytes as source; run it the way agi() would (a shell on the far side), with a cache under the far side's HOME"""
    w = incident_world(tmp_path, monkeypatch)
    home = tmp_path / "agidock-home"
    home.mkdir()

    def runner(cmd, input=None, timeout=None):
        return subprocess.run(["bash", "-c", cmd], input=input, capture_output=True, text=True, timeout=timeout, env=dict(os.environ, HOME=str(home)))
    w.publish(monkeypatch)                                                # the rtx-pro report the hub holds
    text = AE.build_guard_archived(w.rows, verify_agi=lambda items: AE.agidock_verify(items, 600, runner=runner))
    assert text.startswith("# archived-bytes-verified ")
    assert "%s\tagidock\t" % sha(w.b["both_ok"]) in text
    assert sha(w.b["sha_bad"]) not in text and sha(w.b["size_bad"]) not in text
    assert (home / ".local/state/ot-archive-verify/sha_cache.json").is_file()

    def failing(cmd, input=None, timeout=None):
        return subprocess.CompletedProcess(cmd, 255, "", "ssh: Could not resolve hostname")
    assert AE.build_guard_archived(w.rows, verify_agi=lambda items: AE.agidock_verify(items, 600, runner=failing)).startswith("# archived-bytes-UNVERIFIED")


def test_cache_reverifies_and_notices_vanished_bytes(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch)
    w.unit("u", "ARCHIVED-BOTH", agi_bytes=body("u"))
    cp = str(tmp_path / "c.json")
    item = [[str(w.agi / "s81" / "u" / "6_final.odb"), len(w.b["u"]), sha(w.b["u"])]]
    assert AE.verify_bytes(item, cp, 1e9, 3600)[0][0] == "ok"
    assert AE.verify_bytes(item, cp, 0, 3600)[0][0] == "ok"               # cached: no hashing needed within budget 0
    assert AE.verify_bytes(item, cp, 0, 3600, now=time.time() + 7200)[0][0] == "pending"   # cache entry too old, no budget: not listed
    short = [[item[0][0], item[0][1] + 1, item[0][2]]]
    assert AE.verify_bytes(short, cp, 0, 3600, now=time.time() + 7200)[0][0] == "size"      # a size mismatch is decided without hashing
    os.unlink(item[0][0])
    assert AE.verify_bytes(item, cp, 1e9, 3600)[0][0] == "missing"       # a cached sha never outlives the file


def test_full_refuse_path_refuses_the_meta_only_odb(tmp_path, monkeypatch):
    """ot-delete's refuse() (the guard every delete tool calls) refuses the build-host copy of a counted database whose archive bytes are gone"""
    w = incident_world(tmp_path, monkeypatch)
    w.publish(monkeypatch)
    monkeypatch.setattr(G, "ODB_SHA_CACHE", str(tmp_path / "odb-cache.json"))
    monkeypatch.setattr(G, "GUARD_ALERTS", str(tmp_path / "alerts.log"))
    monkeypatch.setenv("OT_GUARD_LEGACY", "0")
    monkeypatch.setattr(G, "live_usage_refusal", lambda t, ptext=None: None)
    monkeypatch.setattr(G, "spool_refusal", lambda t: None)
    monkeypatch.setattr(G, "recent_write_refusal", lambda t: None)
    why = G.refuse(str(w.kit / "meta_only"))
    assert why and "meta_only" in why and "not archived" in why
    assert G.refuse(str(w.kit / "both_ok")) is None                     # verified archive bytes: the same path deletes


def test_rtx_report_line_must_be_an_index_row(tmp_path, monkeypatch):
    """the hub lists an rtx-pro copy only for the very (sha256, rtx_db path, size) of an INDEX row: a report line for another path does not release"""
    w = incident_world(tmp_path, monkeypatch)
    w.publish(monkeypatch)
    rep = Path(AE.STATE, "rtx_verified_dbs.txt")
    s = sha(w.b["meta_only"])
    rep.write_text(rep.read_text() + "%s\t%s/s81/elsewhere/6_final.odb\t%d\t%d\n" % (s, w.rtx, len(w.b["meta_only"]), time.time()))
    text = AE.build_guard_archived(w.rows, verify_agi=w.local_agi)
    assert text.startswith("# archived-bytes-verified ") and s not in text
