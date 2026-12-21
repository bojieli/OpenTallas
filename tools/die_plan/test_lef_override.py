import hashlib
import json
from pathlib import Path
from types import SimpleNamespace

import pytest

import lef_override as L


def setup(tmp_path, monkeypatch, base="BASE\n", new="NEW\n"):
    d = tmp_path / "ov"; d.mkdir()
    (d / "m.lef").write_text(new)
    sha = lambda s: hashlib.sha256(s.encode()).hexdigest()
    (d / "map.json").write_text(json.dumps({"m.lef": dict(base_sha256=sha(base), sha256=sha(new), md5=hashlib.md5(new.encode()).hexdigest())}))
    monkeypatch.setattr(L, "DIR", d); monkeypatch.setattr(L, "_map", None); monkeypatch.setattr(L, "APPLIED", {})
    p = tmp_path / "v"; p.mkdir(); (p / "m.lef").write_text(base)
    return d, p / "m.lef"


def test_no_map_is_a_noop(tmp_path, monkeypatch):
    monkeypatch.setattr(L, "DIR", tmp_path / "none"); monkeypatch.setattr(L, "_map", None)
    assert L.select("a/m.lef", Path) == "a/m.lef"


def test_base_match_takes_corrected_same_name(tmp_path, monkeypatch):
    d, p = setup(tmp_path, monkeypatch)
    got = L.select(str(p), Path)
    assert got == str(d / "m.lef") and Path(got).name == "m.lef"


def test_type_macros_uses_design_root_for_override_and_cache(tmp_path, monkeypatch):
    import gen_phys

    corrected, base = setup(tmp_path, monkeypatch)
    other_root = tmp_path / "other"
    (other_root / "v").mkdir(parents=True)
    relative_lef = str(base.relative_to(tmp_path))
    (other_root / relative_lef).write_text("DIFFERENT VIEW\n")
    monkeypatch.setattr(gen_phys, "_VIEW_LEF", {})
    monkeypatch.delenv("OT_SIGNED_VIEW_SHA", raising=False)
    core = {"inst": "u_m", "module": "m", "lef": relative_lef, "origin_um": [0, 0]}
    plan = SimpleNamespace(types={"t": {"hard_cores": [core]}})

    assert gen_phys.type_macros(plan, "t", other_root)[0][2] == relative_lef
    assert gen_phys.type_macros(plan, "t", tmp_path)[0][2] == str(corrected / "m.lef")


def test_other_view_of_the_module_is_left_alone(tmp_path, monkeypatch):
    _, p = setup(tmp_path, monkeypatch)
    p.write_text("A DIFFERENT VIEW\n")
    assert L.select(str(p), Path) == str(p) and not L.APPLIED


def test_md5_mismatch_stops(tmp_path, monkeypatch):
    d, p = setup(tmp_path, monkeypatch)
    (d / "m.lef").write_text("TAMPERED\n")
    with pytest.raises(ValueError, match="md5"):
        L.select(str(p), Path)


def test_hard_landing_view_refused(tmp_path, monkeypatch):
    _, p = setup(tmp_path, monkeypatch)
    (p.parent / "landing_evidence").mkdir()
    with pytest.raises(ValueError, match="landing"):
        L.select(str(p), Path)


def test_receipt_only_when_used(tmp_path, monkeypatch):
    d, p = setup(tmp_path, monkeypatch)
    kd = tmp_path / "kit"; kd.mkdir()
    L.write_receipt(kd, [("i", "m", str(p), None, 0, 0, "R0")])
    assert not (kd / "lef_override.json").exists()
    f = L.select(str(p), Path)
    L.write_receipt(kd, [("i", "m", f, None, 0, 0, "R0")])
    r = json.loads((kd / "lef_override.json").read_text())
    assert r["rows"][0]["lef"] == "m.lef" and r["rows"][0]["md5"]


FIVE_OVERRIDDEN = ("dsdv_bksel_c.lef", "dsdv_bksel_q.lef", "dsdv_gunit_l1f_bf.lef", "dsfd_coll_lane_e_safe8_ntf.lef", "dsfd_coll_lane_w_safe8_ntf.lef")


def test_five_reformed_views_bind_the_counted_source_databases():
    # Independent of the store and of the corrected view digests. A view
    # regenerated for the same macro must still come from its counted ODB.
    expected = {
        "dsdv_bksel_c.lef": "e1f3b821e2ab8dfd9e4bfac2b27794de9892e3393ce2318fbce85183a4afc3ca",
        "dsdv_bksel_q.lef": "ac34039bf1b1d98894b9777d4a8a6c4368e9408136a96b880c572ccd59bb3993",
        "dsdv_gunit_l1f_bf.lef": "5a662c50270a42a94c687ba04df7ae79649a77abcc7094ecb37c3deb86ee31fb",
        "dsfd_coll_lane_e_safe8_ntf.lef": "78b18bc6b81dcc6200728590678dce9ba782d5ece66059a2fff925c7146831ff",
        "dsfd_coll_lane_w_safe8_ntf.lef": "1dd595852586df8c17a93935cc315f8187a626e53156abeaf10481382ba44bf2",
    }
    assert set(expected) == set(FIVE_OVERRIDDEN)
    rows = json.loads((L.DIR / "map.json").read_text())
    manifest = (L.DIR / "EXTERNAL-VIEWS.tsv").read_text().splitlines()[1:]
    for name, source in expected.items():
        view = rows[name]["sha256"]
        matches = [line.split("\t")[1:5] for line in manifest if line.startswith(view + "\t")]
        assert matches == [[rows[name]["md5"], rows[name]["base_sha256"], source, Path(name).stem]], name


def setup_external(tmp_path, monkeypatch, base="BASE\n", new="NEW\n"):
    d, p = setup(tmp_path, monkeypatch, base, new)
    store = tmp_path / "store"; store.mkdir()
    sha = hashlib.sha256(new.encode()).hexdigest()
    (store / sha).mkdir()
    (d / "m.lef").unlink()                                   # the corrected view is NOT in the repo dir
    m = json.loads((d / "map.json").read_text()); m["m.lef"]["external"] = True
    (d / "map.json").write_text(json.dumps(m))
    monkeypatch.setenv("OT_LEF_VIEW_STORE", str(store)); monkeypatch.setattr(L, "FALLBACK", {})
    return store, sha, p


def test_external_view_applied_from_store(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    (store / sha / "m.lef").write_text("NEW\n")
    assert L.select(str(p), Path) == str(store / sha / "m.lef") and not L.FALLBACK


def test_external_view_sha_mismatch_stops(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    (store / sha / "m.lef").write_text("TAMPERED\n")
    with pytest.raises(ValueError, match="pinned sha256"):
        L.select(str(p), Path)


def test_external_view_absent_falls_back_loudly_and_is_receipted(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    logs = []
    assert L.select(str(p), Path, log=logs.append) == str(p)
    assert len(logs) == 1 and "ADVISORY" in logs[0] and "NOT APPLIED" in logs[0]
    kd = tmp_path / "kit"; kd.mkdir()
    L.write_receipt(kd, [("i", "m", str(p), None, 0, 0, "R0")])
    r = json.loads((kd / "lef_override.json").read_text())
    assert r["rows"] == [] and r["fallbacks"][0]["sha256"] == sha


def test_map_external_rows_are_pinned_and_do_not_shadow_existing_rows():
    here = Path(L.__file__).parent / "lef_overrides"
    rows = json.loads((here / "map.json").read_text())
    ext = {k: v for k, v in rows.items() if v.get("external")}
    assert len(ext) >= 39
    for k, v in ext.items():
        assert len(v["sha256"]) == 64 and len(v["md5"]) == 32 and len(v["base_sha256"]) == 64 and v["sha256"] != v["base_sha256"], k
        assert not (here / k).exists(), k
    # Gate on the unchanged PLAN view. The new hashes include the signed
    # core's cut OBS and its metal and pin corrections, including the QRX C clock.
    ovr = {
        "dsdv_gunit_l1f_bf.lef": ("34e6eb6763947142", "fa6623e924b7eab1", {"V4": 2882, "V5": 494}),
        "dsdv_bksel_c.lef": ("30d472575082edf3", "e63805a7e0039b68", {"V4": 3487, "V5": 631}),
        "dsdv_bksel_q.lef": ("11447d06bb79742f", "c64422b30fa74885", {"V4": 725, "V5": 11}),
        "dsfd_coll_lane_e_safe8_ntf.lef": ("7dd372f620449413", "b9ade13ac7b9313e", {"V4": 2218, "V5": 29}),
        "dsfd_coll_lane_w_safe8_ntf.lef": ("5774eb26b80a8a59", "03271a8398bfd425", {"V4": 2218, "V5": 29}),
    }
    assert set(ovr) == set(FIVE_OVERRIDDEN)
    for k, (base, new, counts) in ovr.items():
        assert rows[k]["external"] and rows[k]["base_sha256"].startswith(base) and rows[k]["sha256"].startswith(new), k
        view = L.store_dir() / rows[k]["sha256"] / k
        if view.is_file():
            import abstract_exact as AE
            raw = view.read_bytes()
            assert hashlib.sha256(raw).hexdigest() == rows[k]["sha256"], k
            assert hashlib.md5(raw).hexdigest() == rows[k]["md5"], k
            obs = AE.existing_cut_obs(raw.decode().splitlines())
            assert {layer: len(rects) for layer, rects in obs.items()} == counts, k
        assert not (here / (k[:-4] + ".splice.json")).exists(), k       # the old corrected LEFs and receipts are gone (git history keeps them)


def test_external_row_with_non_hex_sha_is_refused(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    for bad in ("../x", "A" * 64, sha[:-1], "a" * 63 + "/"):
        m = json.loads((L.DIR / "map.json").read_text()); m["m.lef"]["sha256"] = bad
        (L.DIR / "map.json").write_text(json.dumps(m)); monkeypatch.setattr(L, "_map", None)
        with pytest.raises(ValueError, match="lowercase hex"):
            L.select(str(p), Path)


def test_external_view_truncated_file_stops(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    (store / sha / "m.lef").write_text("NEW\n"[:2])          # a half-copied store file (right name, short bytes)
    with pytest.raises(ValueError, match="pinned sha256"):
        L.select(str(p), Path)
    (store / sha / "m.lef").write_text("")                   # and an empty one
    with pytest.raises(ValueError, match="pinned sha256"):
        L.select(str(p), Path)


def test_strict_turns_absent_view_into_a_stop(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    monkeypatch.setenv("OT_LEF_STRICT", "1")
    with pytest.raises(ValueError, match="OT_LEF_STRICT"):
        L.select(str(p), Path)
    monkeypatch.setenv("OT_LEF_STRICT", "0")                  # explicit 0 = default behaviour (loud fallback)
    assert L.select(str(p), Path, log=lambda *_: None) == str(p)


def test_fallback_is_receipted_even_if_a_later_step_rewrote_the_staged_path(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    L.select(str(p), Path, log=lambda *_: None)
    kd = tmp_path / "kit"; kd.mkdir()
    staged = kd / "macros" / "m.lef"                          # the staged copy has another directory but the same file name
    L.write_receipt(kd, [("i", "m", str(staged), None, 0, 0, "R0")])
    assert json.loads((kd / "lef_override.json").read_text())["fallbacks"][0]["sha256"] == sha


def test_pg_precheck_does_not_judge_the_old_view_when_the_override_stops(tmp_path, monkeypatch):
    import types as T
    import pg_precheck as PP
    import schema as S
    import lef_override as LO
    gp = T.SimpleNamespace(type_macros=lambda P, tn: [("u_m", "m", "a/m.lef", None, 0.0, 0.0, "R0")],
                           phy_pg_domains=lambda P, tn: [], core_pg_tile_pdn=lambda t: (None, (0.0, 0.0)), pg_top_stripes=lambda p: {})
    monkeypatch.setattr(PP, "_gp", lambda: gp)
    monkeypatch.setattr(S, "Plan", lambda raw, path: T.SimpleNamespace(types={"t": {}}))
    plan = tmp_path / "plan.json"; plan.write_text("{}")
    (tmp_path / "a").mkdir(); (tmp_path / "a" / "m.lef").write_text("MACRO m\n  SIZE 1 BY 1 ;\nEND m\n")   # resolvable: without the stop it WOULD be judged

    def boom(lef, resolve, log=print):
        log("OT_LEF_OVERRIDE ADVISORY x")
        raise ValueError("stored view does not match")
    monkeypatch.setattr(LO, "select", boom)
    rec = PP.judge_plan(plan, root=tmp_path)["t"]
    m = rec["macros"][0]
    assert m["verdict"] == "UNJUDGED" and any("lef_override stopped" in w for w in m["why"]) and any("ADVISORY" in w for w in m["why"])
    assert any("could not be taken" in w for w in m["why"]), m["why"]     # the stop branch ran: nothing was read from the plan view
    assert not any("no VDD/VSS pin" in w for w in m["why"]), m["why"]          # the plan view was not read and judged in the override's place


def test_external_row_with_non_hex_md5_or_base_sha_is_refused(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    for key in ("md5", "base_sha256"):
        for bad in ("../x", "G" * (32 if key == "md5" else 64), "ab"):
            m = json.loads((L.DIR / "map.json").read_text()); good = m["m.lef"][key]
            m["m.lef"][key] = bad
            (L.DIR / "map.json").write_text(json.dumps(m)); monkeypatch.setattr(L, "_map", None)
            with pytest.raises(ValueError, match="lowercase hex"):
                L.select(str(p), Path)
            m["m.lef"][key] = good; (L.DIR / "map.json").write_text(json.dumps(m)); monkeypatch.setattr(L, "_map", None)


def test_plan_view_with_sibling_gds_is_refused_for_an_external_view(tmp_path, monkeypatch):
    store, sha, p = setup_external(tmp_path, monkeypatch)
    (store / sha / "m.lef").write_text("NEW\n")
    assert L.select(str(p), Path) == str(store / sha / "m.lef")          # control: no sibling, applied
    for suf in (".gds", ".gds.gz", ".gds.json"):
        q = p.with_suffix(suf); q.write_text("x")
        with pytest.raises(ValueError, match="sibling"):
            L.select(str(p), Path)
        q.unlink()


def test_every_external_row_matches_the_extraction_manifest_so_a_typo_cannot_never_match():
    """EXTERNAL-VIEWS.tsv is written from the abstract_exact receipts (base_sha256 = sha of the plan LEF the view was formed from, taken from
    the live plan source tree): a typo in a map row's base_sha256 or sha256 no longer finds its manifest row"""
    here = Path(L.__file__).parent / "lef_overrides"
    rows = json.loads((here / "map.json").read_text())
    man = {}
    for ln in (here / "EXTERNAL-VIEWS.tsv").read_text().splitlines()[1:]:
        v, md5, b, db, t, _src = ln.split("\t")
        assert v not in man
        man[v] = (b, db, t, md5)
    ext = {k: r for k, r in rows.items() if r.get("external")}
    assert set(man) == {r["sha256"] for r in ext.values()}
    for k, r in ext.items():
        assert man[r["sha256"]][0] == r["base_sha256"], f"{k}: base_sha256 is not the sha of the plan LEF the view was formed from"
        assert len(man[r["sha256"]][1]) == 64
        assert man[r["sha256"]][3] == r["md5"], f"{k}: md5 differs from the manifest (the loader checks sha256 AND md5)"


def test_hcpost_view_is_formed_on_the_plan_native_base_not_the_ref_tile_lef():
    """ot_dsrom_su_hcpost_lane_pr (S81-LEAF-2 12-19): the first exact view (7dde3e79) was spliced onto the ref_tile 343-pin LEF dc901846, so its
    receipt said 'detailed export PIN section != base' (PR #286 held it).  The kits bind the plan-native signed_1101 view (6d30752d, 279 pins =
    the pin set of the counted ODB ae9461d88bbb); on THAT base the splice reports no problem.  The row must name the native base."""
    rows = json.loads((Path(L.__file__).parent / "lef_overrides" / "map.json").read_text())
    r = rows["ot_dsrom_su_hcpost_lane_pr.lef"]
    assert r["base_sha256"].startswith("6d30752d8cca3bd7") and r["external"] is True
    assert not r["base_sha256"].startswith("dc901846") and r["sha256"] != "7dde3e79e2e7c4cd8ea12454a1e3f14252ccf5f5cd74f03c1ffa9c9ad5b37c9d"


def test_pg_precheck_keeps_real_advisories_but_not_the_expected_second_select_noise(tmp_path, monkeypatch):
    import types as T
    import pg_precheck as PP
    import schema as S
    import lef_override as LO
    gp = T.SimpleNamespace(type_macros=lambda P, tn: [("u_m", "m", "a/m.lef", None, 0.0, 0.0, "R0")],
                           phy_pg_domains=lambda P, tn: [], core_pg_tile_pdn=lambda t: (None, (0.0, 0.0)), pg_top_stripes=lambda p: {})
    monkeypatch.setattr(PP, "_gp", lambda: gp)
    monkeypatch.setattr(S, "Plan", lambda raw, path: T.SimpleNamespace(types={"t": {}}))
    plan = tmp_path / "plan.json"; plan.write_text("{}")
    (tmp_path / "a").mkdir(); (tmp_path / "a" / "m.lef").write_text("MACRO m\n  SIZE 1 BY 1 ;\nEND m\n")

    def sel(lef, resolve, log=print):
        log('OT_LEF_OVERRIDE {"lef": "m.lef", "action": "not applied: plan LEF is not the base of this correction"}')
        log('OT_LEF_OVERRIDE ADVISORY {"action": "NOT APPLIED: corrected view absent on this host, plan view kept"}')
        return lef
    monkeypatch.setattr(LO, "select", sel)
    why = PP.judge_plan(plan, root=tmp_path)["t"]["macros"][0]["why"]
    assert any("NOT APPLIED" in w for w in why) and not any("is not the base" in w for w in why), why
