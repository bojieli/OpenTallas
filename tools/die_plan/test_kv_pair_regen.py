"""KV-PAIR-REGEN: the stale-pair trigger, ZB_ADD law, record rewrite, period gate and the fail-closed install."""
import hashlib
import json
from pathlib import Path

import pytest

import kv_pair_regen as PR

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
Q = ROOT / PR.Q

ERR = ("PARAM_REGEN kv_pv_col_regen_d24.py: pair image pair_image_txdp.json is stale for this bind: record K [174, 162, 155, 3] "
       "XDIE_SEAM_K 95,95,93,93,93,77,77 HOST_REC_RT 158 vs bind K [176, 165, 158, 3] XDIE_SEAM_K 97,97,95,95,95,77,77 "
       "HOST_REC_RT 161; recompile the pair image on this bind")
VALUES = dict(KST="97,97,95,95,95,77,77", HOST_REC_RT=161, EMB_RT=155, ZB_ADD=97)
OLD = dict(XDIE_SEAM_K="95,95,93,93,93,77,77", HOST_REC_RT=158, EMB_RT=152, D2D_TXDP_K=[174, 162, 155, 3], source=dict(kv="D28"))


def chain(zn_ws=6, bad=False):
    land = []
    for st in PR.STACKS:
        for e in range(8):
            m = [dict(sink_port="qi", landed_stages=[68, 59, 50, 41, 32, 23, 14, 4][e])]
            if e:
                m.append(dict(sink_port="zi", landed_stages=5))
            if bad and st == "EN" and e == 3:
                m.append(dict(sink_port="qi", landed_stages=40))
            land.append(dict(sink=f"astk_{st}__u_strip_u_strip_g_ep_{e}__u_ep", members=m))
        land.append(dict(sink=f"native_composite_hub_Wo_astk_{st}",
                         members=[dict(sink_port="u_strip_u_strip_g_zn_0_u_zn__zi", landed_stages=zn_ws if st == "WS" else 5)]))
    return dict(landing=land)


def law():
    f = Q / "r8/kv_ep_offset_regen.py"
    if not f.is_file():
        pytest.skip("kv_ep_offset_regen.py not in this tree")
    return PR._load("o_t", f)


def test_trigger_only_on_the_stale_pair_error():
    assert PR.stale_in(["EMIT kv3_hgi: x", ERR])
    assert not PR.stale_in(["PARAM_REGEN kv_pv_col_regen_d24.py: PV columns not equalised", "R8_STALE x"])
    assert not PR.stale_in(None)


def test_zb_add_is_the_bind_law():
    assert PR.zb_add(chain(), law()) == 97
    assert PR.zb_add(chain(zn_ws=8), law()) == 99


def test_zb_add_unequal_chain_refused():
    with pytest.raises(PR.Refuse, match="unequal"):
        PR.zb_add(chain(bad=True), law())


def test_stale_and_record_rewrite():
    assert PR.is_stale(VALUES, OLD)
    k = 176 | 165 << 8 | 158 << 16 | 3 << 24
    rec = PR.new_pair_record(OLD, dict(D2D_TXDP_K=k, D2D_TXDP_C=0x15011213), VALUES, "7,7,7,8,8,8", "new")
    assert rec["D2D_TXDP_K"] == [176, 165, 158, 3] and rec["sv_literal"] == f"32'h{k:08x}"
    assert rec["XDIE_DIE_STAGES"] == "7,7,7,8,8,8/97,97,95,95,95,77,77" and rec["source"] == dict(kv="new", kv_prev="D28")
    assert not PR.is_stale(VALUES, rec) and OLD["HOST_REC_RT"] == 158


def test_period_gate():
    recipe = dict(T=293439, clock_hz=1.2e9)
    assert PR.period_gate(293439, recipe, False)["tok_s"] == 4089.4
    with pytest.raises(PR.Refuse, match="token period moved"):
        PR.period_gate(293575, recipe, False)
    assert PR.period_gate(293575, recipe, True)["delta"] == 136


def fixture(tmp_path, monkeypatch, T=293439, old=OLD, verify_fail=False, drop=None, bad_bundle=False):
    tree, tools, bind = tmp_path / "tree", tmp_path / "tools_root", tmp_path / "bind"
    for d in (tree / PR.Q / "bind/kvbind1025", tree / Path(PR.INCLUDE_REL).parent, tree / PR.Q / "boot_v36",
              tools / PR.Q / "boot_v36", tools / "tools/qwen_static_schedule", bind):
        d.mkdir(parents=True)
    (tree / PR.PAIR_REL).write_text(json.dumps(old))
    (tree / PR.INCLUDE_REL).write_text("localparam integer D2D_FIRST_TOKEN = 1357;\n")
    (tree / PR.RECIPE_REL).write_text(json.dumps(dict(T=293439, clock_hz=1.2e9, env=dict(CST="7,7,7,8,8,8"))))
    (tools / PR.Q / "boot_v36/run_mu833.sh").write_text("# ONE-PERIOD\n")
    real = ROOT / "tools/qwen_static_schedule/xdie_period_check.py"
    if not real.is_file():
        pytest.skip("xdie_period_check.py not in this tree")
    (tools / "tools/qwen_static_schedule/xdie_period_check.py").write_text(real.read_text())
    (bind / "bus_groups.json").write_text(json.dumps(chain()))
    content = tree / PR.CONTENT_REL
    content.mkdir(parents=True)
    (content / "kv_dcal.profile.json").write_text("OLD CALENDAR")
    content.chmod(0o555)
    monkeypatch.setattr(PR, "bind_values", lambda b, t: dict(VALUES))
    k = 176 | 165 << 8 | 158 << 16 | 3 << 24
    text = (f"localparam integer D2D_FIRST_TOKEN = 1360;\nlocalparam [31:0] D2D_TXDP_K = 32'h{k:08x};\n"
            f"localparam [31:0] D2D_TXDP_C = 32'h15011213;\n")

    def compile_pair(b, plan, out, tools_, recipe, values):
        img = out / "img"
        (img / "img_bnd").mkdir(parents=True)
        (img / "cmp_mu833").mkdir()
        (img / "img_bnd/d2d_cal_image.svh").write_text(text)
        for n in PR.TARGETS:
            if n != drop:
                (img / "cmp_mu833" / n).write_text(n)
        (img / "cmp_mu833/boot_bundle.json").write_text("{}")
        for n in ("compile.env", "RECIPE"):
            (img / n).write_text(n)
        sha = hashlib.sha256(b"{}").hexdigest() if not bad_bundle else "0" * 64
        (img / "cmp_mu833/report.json").write_text(json.dumps(dict(mu_frame=dict(F=5, H=5 * T, T=T), boot_bundle_sha256=sha)))
        return img, 160

    def verify(img, out, tools_, recipe):
        if verify_fail:
            raise PR.Refuse("token_gate.sh rc 5")
        (out / "record/profile").mkdir(parents=True)
        (out / "record/d2d_cal_image.svh").write_text(text)
        for n in PR.PROFILE_FILES:
            (out / "record/profile" / n).write_text("new " + n)
        return {}
    monkeypatch.setattr(PR, "compile_pair", compile_pair)
    monkeypatch.setattr(PR, "verify", verify)
    return tree, tools, bind


def digest(tree):
    return {str(p.relative_to(tree)): hashlib.sha256(p.read_bytes()).hexdigest() for p in tree.rglob("*") if p.is_file()}


def test_regen_installs_after_verify(tmp_path, monkeypatch):
    tree, tools, bind = fixture(tmp_path, monkeypatch)
    R = PR.regen(bind, tree, tmp_path / "out", tmp_path / "plan.json", tools=tools)
    assert R["verdict"] == "PASS", R.get("why")
    assert json.loads((tree / PR.PAIR_REL).read_text())["D2D_TXDP_K"] == [176, 165, 158, 3]
    assert "1360" in (tree / PR.INCLUDE_REL).read_text() and R["compute_cobind_required"]
    assert (tree / PR.PROFILE_REL / "kv_dcal.profile.json").is_file()
    c = tree / PR.CONTENT_REL
    assert (c / "kv_dcal.profile.json").read_text() == "new kv_dcal.profile.json"           # the stale calendar is replaced
    assert (c / "kv_dcal.viamap.hex").read_bytes() == (c / "kv_dcal_r0_c0.viamap.hex").read_bytes()
    boot = tree / PR.BOOT_REL
    assert all((boot / n).read_text() == n for n in PR.TARGETS) and (boot / "boot_bundle.json").is_file()
    for line in (boot / "SHA256SUMS").read_text().splitlines():
        s, n = line.split()
        assert hashlib.sha256((boot / n).read_bytes()).hexdigest() == s
    pair = json.loads((tree / PR.PAIR_REL).read_text())
    assert pair["kv_boot_image"]["lanes_sha256"] == PR.lanes_sha(bind) and len(pair["kv_boot_image"]["targets_sha256"]) == 14
    assert len(R["installed"]) == 2 + 2 * 4 + 1 + 14 + 4 + 1


@pytest.mark.parametrize("kw,why", [(dict(T=293575), "token period moved"), (dict(verify_fail=True), "token_gate"),
                                     (dict(drop="target9.hex"), "boot image incomplete"), (dict(bad_bundle=True), "not the compile report")])
def test_regen_failure_leaves_tree(tmp_path, monkeypatch, kw, why):
    tree, tools, bind = fixture(tmp_path, monkeypatch, **kw)
    before = digest(tree)
    R = PR.regen(bind, tree, tmp_path / "out", tmp_path / "plan.json", tools=tools)
    assert R["verdict"] == "FAIL" and why in R["why"] and digest(tree) == before


def test_regen_noop_when_record_matches(tmp_path, monkeypatch):
    tree, tools, bind = fixture(tmp_path, monkeypatch, old=dict(OLD, XDIE_SEAM_K=VALUES["KST"], HOST_REC_RT=161, EMB_RT=155))
    before = digest(tree)
    assert PR.regen(bind, tree, tmp_path / "out", "p", tools=tools)["verdict"] == "NOOP" and digest(tree) == before


def test_old_compiler_refused(tmp_path, monkeypatch):
    tree, tools, bind = fixture(tmp_path, monkeypatch)
    (tools / PR.Q / "boot_v36/run_mu833.sh").write_text("# pre-KV-PERIOD\n")
    R = PR.regen(bind, tree, tmp_path / "out", "p", tools=tools)
    assert R["verdict"] == "FAIL" and "ONE-PERIOD" in R["why"]


def test_gate_step(tmp_path):
    ok = dict(verdict="PASS", values=VALUES)
    assert PR.gate_step(tmp_path, tmp_path, "p", tmp_path, ["EMIT x"], regen_fn=lambda *a, **k: ok) is None

    def rebind():
        (tmp_path / "param_regen.json").write_text(json.dumps(dict(record=dict(ep_offset=dict(zb_add=zb)))))
        return 0
    zb = 97
    r = PR.gate_step(tmp_path, tmp_path, "p", tmp_path, [ERR], rebind=rebind, regen_fn=lambda *a, **k: ok)
    assert r["why"] is None and r["rebind_rc"] == 0
    zb = 99
    assert "ZB_ADD" in PR.gate_step(tmp_path, tmp_path, "p", tmp_path, [ERR], rebind=rebind, regen_fn=lambda *a, **k: ok)["why"]
    bad = dict(verdict="FAIL", why="Refuse: x")
    r = PR.gate_step(tmp_path, tmp_path, "p", tmp_path, [ERR], rebind=rebind, regen_fn=lambda *a, **k: bad)
    assert r["why"].startswith("PAIR-REGEN FAIL") and r["rebind_rc"] is None


def test_local_token_gate_rewrites_the_two_lines():
    f = ROOT / "results/rtl/kv_img_mu833_1025/token_gate.sh"
    if not f.is_file():
        pytest.skip("token_gate.sh not in this checkout")
    out = PR.local_token_gate(f.read_text(), f.parent, ROOT, "/x/face.sv")
    wide = PR.local_token_gate(f.read_text(), f.parent, ROOT, "/x/face.sv", wide=True)
    assert "tb_boot_age_miter_wide.sv" in wide and "qkd_kv_ctl_c32_dcfg_wide.sv" in wide
    assert "tb_boot_age_miter_wide.sv" not in out
    assert 'cp "/x/face.sv" "$G/src/nc32_face.sv"' in out and "git show" not in out.split("(B)+(C)")[1]
    with pytest.raises(PR.Refuse):
        PR.local_token_gate("#!/bin/bash\n", f.parent, ROOT, "/x")


def test_install_failure_rolls_back(tmp_path, monkeypatch):
    tree, tools, bind = fixture(tmp_path, monkeypatch)
    before = digest(tree)
    real, seen = PR._replace, []

    def flaky(src, dst):
        if dst.name == "target7.hex" and not seen:
            seen.append(1)
            raise OSError("disk full")
        real(src, dst)
    monkeypatch.setattr(PR, "_replace", flaky)
    R = PR.regen(bind, tree, tmp_path / "out", "p", tools=tools)
    assert R["verdict"] == "FAIL" and "disk full" in R["why"] and digest(tree) == before


def test_moved_lanes_make_the_boot_image_stale(tmp_path, monkeypatch):
    tree, tools, bind = fixture(tmp_path, monkeypatch)
    assert PR.regen(bind, tree, tmp_path / "out", "p", tools=tools)["verdict"] == "PASS"
    pair = json.loads((tree / PR.PAIR_REL).read_text())
    assert not PR.boot_stale(bind, pair) and PR.gate_step(bind, tree, "p", tmp_path / "o2", []) is None
    (bind / "bus_groups.json").write_text(json.dumps(chain(zn_ws=7)))      # same seams, other lane depths
    assert PR.boot_stale(bind, pair)
    called = []

    def fake(*a, **k):
        called.append(1)
        return dict(verdict="PASS", values=VALUES)
    r = PR.gate_step(bind, tree, "p", tmp_path / "o3", [], rebind=lambda: called.append("rebind"), regen_fn=fake)
    assert called == [1] and r["why"] is None                            # boot only: regenerated, no second bind


@pytest.mark.parametrize("table", [None, "pc_group_depths.json"])
def test_compile_env_is_the_recipe_alone(tmp_path, monkeypatch, table):
    seen, asked = [], []

    def depths(bind, plan, out, tools):
        asked.append((bind, plan, out, tools))
        return table and out / table
    monkeypatch.setattr(PR, "pc_group_depths", depths)

    def run(cmd, env=None, **k):
        seen.append(env)
        Path(cmd[3]).mkdir(parents=True)
        (Path(cmd[3]) / "service_pad.json").write_text('{"pad": 160}')
        return type("P", (), dict(returncode=0))()
    monkeypatch.setattr(PR.subprocess, "run", run)
    dirty = dict(PATH="/bin", OT_KV_MU_FRAME_F="3", OT_KV_ATTN_SERVICE_PAD="1", D2D_CAL_OFS="9", KST="1", OT_BIND_YOSYS="y",
                 OT_KV_PC_GROUP_DEPTHS="legacy-declared")
    (tmp_path / "out_").mkdir()
    img, pad = PR.compile_pair(tmp_path, tmp_path / "plan", tmp_path / "out_", tmp_path, dict(env=dict(CST="7")), VALUES, env0=dirty)
    first, second = seen
    assert pad == 160 and "OT_KV_MU_FRAME_F" not in first and "KST" not in first and "D2D_CAL_OFS" not in first
    assert "OT_KV_ATTN_SERVICE_PAD" not in first and second["OT_KV_ATTN_SERVICE_PAD"] == "160" and first["CST"] == "7"
    assert first["OT_KV_ASTK_ZB_ADD"] == "97" and first["OT_BIND_YOSYS"] == "y"
    # KV-LD-BOUND: both compiles read the table made from THIS bind and plan; a caller's own setting never gets through
    assert asked == [(tmp_path, tmp_path / "plan", tmp_path / "out_", tmp_path)]
    assert [e.get("OT_KV_PC_GROUP_DEPTHS") for e in seen] == [table and str((tmp_path / "out_" / table).resolve())] * 2


def test_pinned_recipe_beside_the_tool():
    r = json.loads((PR.PINS / "pair_recipe.json").read_text())
    f = PR.PINS / r["nc32_face"]["path"]
    assert hashlib.sha256(f.read_bytes()).hexdigest() == r["nc32_face"]["sha256"] and r["T"] == 293439


def test_token_gate_env_disables_ccache():
    e = PR.gate_env(dict(PATH="/bin", CCACHE_DISABLE="0", OBJCACHE="ccache"))
    assert e["CCACHE_DISABLE"] == "1" and e["PATH"] == "/bin"
    assert e["OBJCACHE"] == ""
    assert PR.gate_env({"PATH": "/bin"})["OBJCACHE"] == ""


def test_build_failure_names_its_reason(tmp_path):
    assert PR.build_reason(tmp_path) == ""
    (tmp_path / "mu").mkdir()
    (tmp_path / "mu/build.log").write_text("ccache g++ -c x\nccache: error: Read-only file system\nmake: *** [verilated.mk:290: Vtb__ALL.o] Error 1\n")
    assert "mu/build.log: ccache: error: Read-only file system" in PR.build_reason(tmp_path)


def test_install_into_sealed_directories(tmp_path, monkeypatch):
    """KV m2 sandbox: every directory of the sealed tree is 0555, and three of the install directories do not exist yet"""
    tree, tools, bind = fixture(tmp_path, monkeypatch)
    (tree / PR.Q / "dcal_rom/profiles").mkdir()
    content = tree / PR.CONTENT_REL
    content.chmod(0o755)
    (content / "kv_dcal.profile.json").unlink()
    content.rmdir()
    dirs = sorted((p for p in tree.rglob("*") if p.is_dir()), key=lambda p: -len(p.parts))
    for d in dirs:
        d.chmod(0o555)
    try:
        R = PR.regen(bind, tree, tmp_path / "out", "p", tools=tools)
        assert R["verdict"] == "PASS", R.get("why")
        assert all((tree / rel).is_file() for rel in R["installed"]) and len(R["installed"]) == 30
    finally:
        for d in [p for p in tree.rglob("*") if p.is_dir()]:
            d.chmod(0o755)
