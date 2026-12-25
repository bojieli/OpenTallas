"""KV-CAL-A 2026-12-03: audit of every artifact compiled through the pre-c718e8a52e0 periodic frame code (3 raw copies).
Each calendar is regenerated with the OLD compiler (c718e8a52e0^), shown to reproduce the committed record, checked by
the brute-force checker (mu_frame_brute) and by the current compiler (same schedule accepted).
    python3 -m qwen_static_schedule.mu_frame_audit --scratch DIR --out record.json
"""
from __future__ import annotations

import argparse, gzip, hashlib, importlib, json, math, os, pickle, shutil, subprocess, sys
from pathlib import Path

from . import mu_frame_brute as B

ROOT = Path(__file__).resolve().parents[2]
FIX = "c718e8a52e095eb2d238d93964a5ffab840f4332"
ROPE = "results/arch/kv_rope_row73_1021/pair/program/calendar.json"


def git(*a):
    return subprocess.check_output(["git", "-C", str(ROOT), *a])


def sha(p):
    return hashlib.sha256(git("show", "HEAD:" + p)).hexdigest()


def load_json(p):
    return json.loads(git("show", "HEAD:" + p))


def words(p):
    return [int(x, 16) for x in git("show", "HEAD:" + p).split()]


def old_compiler(scratch):
    """the pre-fix package as `oldqss` under a shadow root (mu_calendar loads helpers relative to its root)"""
    r = Path(scratch) / "oldroot"
    shutil.rmtree(r, ignore_errors=True)
    (r / "tools").mkdir(parents=True)
    for e in (ROOT / "tools").iterdir():
        if e.name != "qwen_static_schedule":
            os.symlink(e, r / "tools" / e.name)
    for n in ("results", "rtl", "physical"):
        os.symlink(ROOT / n, r / n)
    d = r / "tools/oldqss"
    shutil.copytree(ROOT / "tools/qwen_static_schedule", d, ignore=shutil.ignore_patterns("__pycache__"))
    for f in ("mu_opcal.py", "mu_calendar.py"):
        (d / f).write_bytes(git("show", f"{FIX}^:tools/qwen_static_schedule/{f}"))
    sys.path.insert(0, str(r / "tools"))
    return {n: importlib.import_module(f"oldqss.{n}") for n in ("mu_calendar", "mu_opcal", "mu_d2d_ovl")}


def new_compiler():
    return {n: importlib.import_module(f"qwen_static_schedule.{n}") for n in ("mu_calendar", "mu_opcal", "mu_d2d_ovl")}


def same_schedule(a, b):
    f = lambda c: {u: [(n, t) for n, t, _ in s] for u, s in c["schedule"].items()}
    return a["H"] == b["H"] and f(a) == f(b)


def controls(cal):
    """seeded mutations of the audited frame itself: user 2's first unit moved onto user 1's first unit must clash, the
    same cycle three frames later must stay clean, and the clash three frames later must still be seen"""
    H, s = cal["H"], cal["schedule"]
    u1, u2 = sorted(s)[1:3]
    t1, (n, t2, blk) = s[u1][0][1], s[u2][0]

    def hit(t):
        m = dict(s)
        m[u2] = [(n, t, blk)] + list(s[u2][1:])
        return bool(B.check_frame(m, H)["clashes"])
    return dict(onto_user_fails=hit(t1), same_residue_3H_later_clean=not hit(t2 + 3 * H),
                onto_user_3H_later_fails=hit(t1 + 3 * H))


def frame_entry(cal):
    r = B.check_frame(cal["schedule"], cal["H"])
    mx = max(t0 for s in cal["schedule"].values() for _, t0, _ in s)
    return dict(F=cal["frame_tokens"], layers=cal["layers"], H=cal["H"], tokens_per_frame=cal["tokens_per_frame"],
                first_starts=[cal["schedule"][u][0][1] for u in sorted(cal["schedule"])],
                max_unit_start_over_H=round(mx / cal["H"], 4), aggregate_tok_s=round(cal["aggregate_tok_s"], 1),
                brute_frame=r, controls=controls(cal))


# ------------------------------------------------------------------------------------------------ KV die MU images
KV = {  # name: (image dir, F, requested filler starts, filler_tokens, KV_ATT_END, phase profile, note)
    "kvboot_F2_1019": ("results/rtl/mu_qwen_1018/kvboot", 2, (4409, 4066, 4308), None, 1784,
                       dict(lo=200, hi=600, groups=67, core_u=625, beat_u=768), "att_end / phase = module defaults"),
    "mu833_F2_1025": ("results/rtl/kv_mu_frame833_1025/bundle_mu", 2, (2003, 4006, 6009), None, 1964,
                      dict(lo=625, hi=625, groups=56, core_u=625, beat_u=625),
                      "att_end 1964 not recorded: recovered as the value reproducing all 144 GAP words"),
    "mu833_F3_1025": ("results/rtl/kv_mu_frame833_1025/bundle_muf3", 3, (2003, 297445, 592887), 1, 1964,
                      dict(lo=625, hi=625, groups=56, core_u=625, beat_u=625),
                      "att_end 1964 recovered from the GAP words"),
    "b15_mu833_F2_1025": ("results/rtl/kv_b15_mu833_1025", 2, (2003, 4006, 6009), None, 1942,
                          dict(lo=625, hi=625, groups=56, core_u=625, beat_u=625), "att_end / groups: report.json mu_frame"),
    "vreq_mu833_F5_1203": ("results/rtl/kv_img_mu833_1203_vreq", 5, (2003, 297445, 592887), 1, 2036,
                           dict(lo=625, hi=625, groups=97, core_u=625, beat_u=625),
                           "image of record, compiled by the FIXED compiler; att_end 2036 from the KV-BOOT frame-search dump"),
}


def kv_run(C, rows, F, starts, ft, att, phase):
    MC, O = C["mu_calendar"], C["mu_opcal"]
    keep = MC.KV_ATT_END, dict(MC.KV_PHASE)
    MC.KV_ATT_END = att
    MC.KV_PHASE.update(PH0=0, **phase)
    try:
        cal = O.compile_frame(F, p=MC.kv_frame_params(rows), starts=list(starts), filler_tokens=ft)
        gaps, _ = MC.kv_gap_table(cal)
        st = MC.kv_frame_starts(cal)
        chk = MC.check_kv_programme(rows, gaps, st, cal["H"])
        return cal, gaps, st, chk
    finally:
        MC.KV_ATT_END = keep[0]
        MC.KV_PHASE.clear()
        MC.KV_PHASE.update(keep[1])


def kv_brute(MC, rows, gaps, st, H, att):
    return B.check_kv(rows, gaps, st, H, att, MC.KV_LP_ROOTS[:8], MC.KV_GO_ROOTS, MC.KV_META_HOLD)


def kv_controls(MC, rows, gaps, st, H, att):
    def f(t):
        return bool(kv_brute(MC, rows, gaps, {**st, 2: t}, H, att)["clashes"])
    return dict(onto_user_fails=f(st[1]), same_residue_3H_later_clean=not f([x + 3 * H for x in st[2]]),
                onto_user_3H_later_fails=f([x + 3 * H for x in st[1]]))


def audit_kv(old, new):
    out = {}
    for name, (d, F, starts, ft, att, phase, note) in KV.items():
        img = words(d + "/target1.hex")
        rows = new["mu_calendar"].kv_rows_from_image(img[:326] + [img[470]])
        gimg = [img[326 + 36 * u: 362 + 36 * u] for u in range(4)]
        fixed_only = name.startswith("vreq")
        C = new if fixed_only else old
        cal, gaps, st, chk = kv_run(C, rows, F, starts, ft, att, phase)
        e = dict(files={p: sha(p) for p in (d + "/target1.hex", d + "/target3.hex")}, note=note,
                 compiler="current (fixed)" if fixed_only else FIX[:11] + "^", requested_filler_starts=list(starts),
                 filler_tokens=ft, kv_att_end=att, kv_phase=phase, gap_words_reproduced=gaps == gimg,
                 token_starts=st, own_compiler_check=chk, **frame_entry(cal))
        e["brute_kv_on_image_gaps"] = kv_brute(new["mu_calendar"], rows, gimg, st, cal["H"], att)
        e["controls_kv"] = kv_controls(new["mu_calendar"], rows, gimg, st, cal["H"], att)
        own, _ = C["mu_calendar"].kv_ownership_roots_mu(rows, gimg)
        t3 = words(d + "/target3.hex")
        e["ownership_leave_lead"] = t3[1] - own[1]
        e["ownership_reproduced"] = [t3[0], t3[2], t3[3]] == [own[0], own[2], own[3]] and 0 <= t3[1] - own[1] <= 8
        if not fixed_only:
            ncal = kv_run(new, rows, F, starts, ft, att, phase)[0]
            e["fixed_compiler_same_schedule"] = same_schedule(cal, ncal)
        if name == "kvboot_F2_1019":
            rec = load_json(d + "/kv_gap_receipt.json")
            e["receipt_match"] = (rec["token_starts"] == {str(u): v for u, v in st.items()} and rec["gaps"] == gimg
                                  and rec["frame"]["H"] == cal["H"])
            e["brute_kv_on_receipt_starts"] = kv_brute(new["mu_calendar"], rows, rec["gaps"],
                                                       {int(u): v for u, v in rec["token_starts"].items()},
                                                       rec["frame"]["H"], att)
            m = words(d + "/mut_collide.hex")                      # the committed hand-made violation must be seen
            e["committed_mut_collide_detected"] = bool(kv_brute(
                new["mu_calendar"], rows, [m[326 + 36 * u: 362 + 36 * u] for u in range(4)], st, cal["H"], att)["clashes"])
            p = d + "/bench_events.txt"                              # the event list the RTL bench was held to
            at = {}
            for line in git("show", "HEAD:" + p).decode().split("\n"):
                if line.strip():
                    c, u = map(int, line.split()[:2])
                    at.setdefault(c % cal["H"], set()).add(u)
            e["files"][p] = sha(p)
            e["bench_events_two_user_residues"] = sum(len(v) > 1 for v in at.values())
        out[name] = e
    # KV-PROG17 r16 frame of record (9,300.6): rows committed, no image committed
    p = "results/arch/kv_prog17_1020/rows_r16_ew595.json"
    rep = "results/arch/kv_prog17_1020/prod_report.json"
    rows, m = load_json(p), load_json(rep)["mu_frame"]
    phase = dict(lo=200, hi=600, groups=68, core_u=625, beat_u=768)
    cal, gaps, st, chk = kv_run(old, rows, 3, (1764, 261576, 521389), 1, 1998, phase)
    e = dict(files={p: sha(p), rep: sha(rep)}, compiler=FIX[:11] + "^", kv_att_end=1998, kv_phase=phase, filler_tokens=1,
             note="starts = prod_report first_starts; no MU image committed (prod_targets.sha256 only)",
             report_match=(cal["H"] == m["H"] and [cal["schedule"][u][0][1] for u in range(4)] == m["first_starts"]
                           and round(cal["aggregate_tok_s"], 1) == m["aggregate_tok_s"]),
             token_starts=st, own_compiler_check=chk, **frame_entry(cal))
    e["brute_kv_on_image_gaps"] = kv_brute(new["mu_calendar"], rows, gaps, st, cal["H"], 1998)
    e["fixed_compiler_same_schedule"] = same_schedule(cal, kv_run(new, rows, 3, (1764, 261576, 521389), 1, 1998, phase)[0])
    out["kvprog17_r16_F3_1020"] = e
    return out


def tracked(p):
    return bool(git("ls-tree", "--name-only", "HEAD", p).strip())


def check_lists(lists, rec):
    """the stored per-calendar start ROM lists of a d2d OVL frame, decoded and checked on their own: one playhead a
    calendar, each start busy for its segment's occupancy"""
    bad, n = [], 0
    for c, ws in lists.items():
        seg = {0: "req" if c in ("C_tx", "K_rx") else "rsp", 1: "tok_tx" if c in ("C_tx", "K_rx") else "tok_rx"}
        ln = {k: rec["segments"][v][c]["occ"][1] - rec["segments"][v][c]["occ"][0] for k, v in seg.items()}
        t, items = 0, []
        for w in ws:
            t += w >> 12
            if w >> 11 & 1:
                items.append((t, t + ln[w >> 10 & 1], w >> 8 & 3, w >> 10 & 1))
        H = t
        if H != rec["H"] or not ws[-1] >> 7 & 1:
            bad.append(dict(resource=c, error=f"list period {H} != frame {rec['H']}"))
        n += len(items)
        bad += [dict(resource=c, residue=r, items=[x, y]) for x, y, r in B.clashes_of(items, H, lambda x, y: False)]
    return dict(calendars=len(lists), starts=n, clashes=bad)


def audit_bench_family(art):
    """RTL d2d benches that played a default F16 OVL frame (compiled at their own commit; only counts are stored)"""
    ref = {}
    old = sys.modules["oldqss.mu_d2d_ovl"]
    tp = ROOT / "results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz"
    for codec in (1, 2):
        cal = old.build(old.STAGES, 16, kv_prog=True, kv_codec=codec, token_path=tp)["cal"]
        ref = dict(H_frame=cal["H"],
                   tokens_per_frame={str(u): sum(n == "head" for n, _, _ in s) for u, s in cal["schedule"].items()},
                   exchanges_per_frame={str(u): sum("d2d_q" in b["windows"] for _, _, b in s)
                                        for u, s in cal["schedule"].items()})
    for p in ("results/rtl/tokfunc_qw_1021/ovl4u/result.json", "results/rtl/tokfunc2_qw_1021/ovl4u_rel/result.json",
              "results/rtl/tokfunc3_qw_1021/ovl4u/result.json",
              "results/rtl/tokfunc3_qw_1021/release_r17_lt0_1022/ovl4u/result.json",
              "results/rtl/tokfunc3_qw_1021/release_r17_lt0_main_1022/ovl4u/result.json",
              "results/rtl/tokqwm_1023/stages/ovl4u.json", "results/token_pass/codex_qwen_current_1029/pair/ovl4u.json",
              "results/token_pass/qc_1024/link_meth/ovl4u/result.json",
              "results/token_pass/qc_kv_link_b48_1026/raw/ovl4u_result.json",
              "results/token_pass/qc_kv_link_bind5_1028/raw/ovl4u_result.json",
              "results/token_pass/qc_tok_1024/link/ovl4u/result.json"):
        d = load_json(p)
        c = d.get("cycles", {})
        match = {k: c.get(k) == v for k, v in ref.items() if k in c}
        art["bench:" + p] = dict(files={p: sha(p)}, src_commit=d.get("src_commit"), counts_match_audited_frame=match,
                                 verdict="CLEAN (inherits d2d_ovl frame; counts equal, schedule itself not stored)"
                                 if match and all(match.values()) else "NOT-CHECKABLE (counts differ or absent)")


# ------------------------------------------------------------------------------------------------ compute-die frames
def audit_opcal(old, new):
    out = {}
    for name, layers, rec in (("opcal_F16", 36, "results/rtl/mu_qwen_1018/b1/receipt_F16.json"),
                              ("opcal_F16_L2", 2, "results/rtl/mu_qwen_1018/b1/receipt_F16_L2.json")):
        cal = old["mu_opcal"].compile_frame(16, layers=layers)
        r = old["mu_opcal"].receipt(cal)
        want = load_json(rec)
        norm = json.loads(json.dumps(r))
        diff = sorted(k for k in set(norm) | set(want) if norm.get(k) != want.get(k)
                      and not (k == "aggregate_tok_s" and math.isclose(norm[k], want[k], rel_tol=1e-12)))
        e = dict(files={rec: sha(rec)}, compiler=FIX[:11] + "^", receipt_keys_differing=diff, **frame_entry(cal))
        if layers == 36:
            p = "results/rtl/mu_qwen_1018/b1/rom/qfd_tt_ctlm_opseg.viamap.hex"
            e["files"][p] = sha(p)
            O = old["mu_opcal"]
            plain = O.viamap_hex(O.rom_words(cal)).encode()
            e["leaf_rom_viamap_reproduced"] = plain == git("show", "HEAD:" + p)
        e["fixed_compiler_same_schedule"] = same_schedule(cal, new["mu_opcal"].compile_frame(16, layers=layers))
        out[name] = e
    return out


def ovl_build(C, *a, **kw):
    """mu_d2d_ovl.build with a pair calendar rebinds mu_calendar.LAYER_WINDOWS for the process: restore it"""
    D = C["mu_d2d_ovl"]
    keep = D.M.LAYER_WINDOWS
    try:
        return D.build(*a, **kw)
    finally:
        D.M.LAYER_WINDOWS = keep


def audit_ovl(old, new):
    out = {}
    stages = old["mu_d2d_ovl"].STAGES
    tp = ROOT / "results/rtl/qwen_layer_tput_1018/compiled_L1/d2d/token_path_compiled.json.gz"
    cases = [("d2d_ovl_codec1_1019", "results/token_pass/measured_qwen_1019/link/d2d_4u_ovl/codec1/ovl_pass.json", 1, None),
             ("d2d_ovl_codec2_1019", "results/token_pass/measured_qwen_1019/link/d2d_4u_ovl/codec2/ovl_pass.json", 2, None),
             ("d2d_ovl_rope_pair_1021", "results/arch/kv_rope_row73_1021/ovl/ovl.json", 2, ROPE),
             ("d2d_ovl_rope_candidate_1024", "results/rtl/qwen_rom_pair_candidate_1024/playback/ovl.json", 2,
              "results/rtl/qwen_rom_pair_candidate_1024/calendar.json")]
    for name, rec, codec, pair in cases:
        try:
            want = load_json(rec)
            kw = dict(kv_prog=want["kv_prog"] and not pair, kv_codec=codec, token_path=tp,
                      pair_calendar=ROOT / pair if pair else None)
            b = ovl_build(old, want["stages"], 16, **kw)
            cal = b["cal"]
            lists = old["mu_d2d_ovl"].start_lists(b)
            _, enc = old["mu_d2d_ovl"].encode(lists, cal["H"])
            rep = dict(H=cal["H"] == want["H"], encode=json.loads(json.dumps(enc)) == want["encode"],
                       tokens={str(u): sum(1 for n, _, _ in s if n == "head") for u, s in cal["schedule"].items()}
                       == want["tokens_per_frame"],
                       aggregate=round(cal["aggregate_tok_s"], 1) == want["rate"]["aggregate_tok_s"])
            e = dict(files={rec: sha(rec)}, compiler=FIX[:11] + "^", reproduced=rep, **frame_entry(cal))
            d = rec.rsplit("/", 1)[0]
            words_, _ = old["mu_d2d_ovl"].encode(lists, cal["H"])
            stored = [c for c in old["mu_d2d_ovl"].CALS if tracked(f"{d}/list_{c}.memh")]
            if stored:                                                # the played start lists themselves
                rep["start_lists"] = all(words(f"{d}/list_{c}.memh") == words_[c] for c in stored)
                e["files"].update({f"{d}/list_{c}.memh": sha(f"{d}/list_{c}.memh") for c in stored})
                e["brute_start_lists"] = check_lists({c: words(f"{d}/list_{c}.memh") for c in stored}, want)
            fs = d + "/frame_schedule.json.gz"
            if tracked(fs):
                sc = json.loads(gzip.decompress(git("show", "HEAD:" + fs)))
                e["files"][fs] = sha(fs)
                e["brute_stored_schedule"] = B.check_frame(sc["schedule"], sc["H"])
            if pair:
                e["files"][pair] = sha(pair)
            nb = ovl_build(new, want["stages"], 16, **kw)
            e["fixed_compiler_same_schedule"] = same_schedule(cal, nb["cal"])
        except Exception as ex:                                       # reported as NOT-CHECKABLE, never as clean
            e = dict(files={rec: sha(rec)}, error=f"{type(ex).__name__}: {ex}"[:600])
        out[name] = e
    # the one-playhead reference rate (9,834 tok/s) quoted beside the OVL frame
    O, M = old["mu_opcal"], old["mu_calendar"]
    p = M._need(dict(M.SOURCED, users=O.NU, occupancy="measured", head_chunks=8))
    att = M.layer_block(p)["ops"]["attention"]
    cal = O.compile_frame(16, p={"seg_windows": {"layer": {"d2dcal": [tuple(att)]}}})
    out["d2d_single_playhead_reference"] = dict(files={}, compiler=FIX[:11] + "^", **frame_entry(cal))
    return out


def verdict(e):
    if "error" in e:
        return "NOT-CHECKABLE"
    bad = e["brute_frame"]["clashes"] + e.get("brute_kv_on_image_gaps", {}).get("clashes", []) \
        + e.get("brute_kv_on_receipt_starts", {}).get("clashes", []) \
        + e.get("brute_start_lists", {}).get("clashes", []) + e.get("brute_stored_schedule", {}).get("clashes", [])
    if bad or e.get("bench_events_two_user_residues"):
        return "REAL COLLISION"
    if not all(all(e.get(k, {}).values()) for k in ("controls", "controls_kv")) \
            or e.get("committed_mut_collide_detected") is False:
        return "NOT-CHECKABLE (checker control did not behave)"
    rep = [e.get(k) for k in ("gap_words_reproduced", "ownership_reproduced", "receipt_match", "report_match",
                              "leaf_rom_viamap_reproduced") if k in e]
    if "brute_stored_schedule" in e and e.get("reproduced", {}).get("start_lists") is False:
        return "CLEAN (stored schedule and start lists checked directly; this regeneration places the fillers differently)"
    rep += list(e.get("reproduced", {}).values())
    if "receipt_keys_differing" in e:
        rep.append(not set(e["receipt_keys_differing"]) & {"H", "T", "users", "aggregate_tok_s", "leaf_entries",
                                                           "starts_per_frame", "fires_per_frame", "descriptors"})
    return "CLEAN" if all(rep) else "NOT-CHECKABLE (committed record not reproduced)"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--scratch", required=True)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    old, new = old_compiler(a.scratch), new_compiler()
    art = {}
    for f in (audit_kv, audit_opcal, audit_ovl):
        art.update(f(old, new))
    for n, e in art.items():
        e["verdict"] = verdict(e)
        print(n, e["verdict"], e.get("H"), e.get("max_unit_start_over_H"),
              e.get("brute_frame", {}).get("span_over_H"), e.get("brute_kv_on_image_gaps", {}).get("span_over_H"),
              {k: e[k] for k in ("gap_words_reproduced", "ownership_reproduced", "receipt_match", "report_match",
                                 "receipt_keys_differing", "leaf_rom_viamap_reproduced", "reproduced",
                                 "controls", "controls_kv", "committed_mut_collide_detected", "bench_events_two_user_residues",
                                 "fixed_compiler_same_schedule", "error") if k in e}, flush=True)
    audit_bench_family(art)
    for n, e in art.items():
        if n.startswith("bench:"):
            print(n, e["verdict"], e["counts_match_audited_frame"], flush=True)
    tools = ["tools/qwen_static_schedule/" + f for f in ("mu_frame_audit.py", "mu_frame_brute.py", "mu_opcal.py",
                                                         "mu_calendar.py", "mu_d2d_ovl.py")]
    p = "results/rtl/kv_img_mu833_1025/dry_run4/gate_nocontract/static.json"
    art["dry_run4_mu833_F2_1025"] = dict(files={p: sha(p)}, verdict="NOT-CHECKABLE: diagnostic dry run (not token "
                                         "evidence), no MU image / GAP block committed and its bind is outside the repo")
    scope = dict(
        old_code_exactness="the pre-fix placement lookup and KV attention check are exact when all windows of a frame "
                           "span <= 2 H raw cycles (a missed pair needs a 2-frame shift), the pre-fix whole-frame check "
                           "when <= 3 H; span_over_H is recorded per artifact",
        not_on_this_path={
            "tools/s81_dv/dv_mu_calendar.py, dv_mu_calendar_phys.py": "own calendar code; starts reduced s % P before "
            "comparison (collisions() / interval_collisions()): no raw-copy defect by code reading; records not re-run",
            "tools/s81_dv/layer_prog/xs_field_calendar.py mu_check, xs_kslot_check.py mu_ret": "residues mod period",
            "mu_calendar.compile_calendar (mu_cal.json, rtl_layer cases)": "finite linear horizon, not periodic",
            "mu_calendar.lemma_frame": "+-1 copies of one layer frame, report-only (never a gate)",
            "tools/qwen_split/qc_prog_roms.py, gc3_payload": "use mu_opcal.ctx_words only (no calendar)",
            "qc_dcal / kv_dcal ROMs, d2d_cal_image_mu*.svh": "single-token link calendar (d2d_cal_seq_image.py)",
            "RTL qfd_sys_face_mu_dhobs defaults": "user-0 stage list of compile_frame(16); tools/qwen_split/test_dhobs.py"},
        other_weaknesses=["compile_frame whole-frame check and check_kv_programme compare adjacent sorted intervals "
                          "only; with same-user overlaps allowed (kv.lp) a nested interval of another user could pass",
                          "mu_d2d_ovl.build(pair_calendar=...) rebinds mu_calendar.LAYER_WINDOWS for the process"])
    rec = dict(scope=scope, schema="opentallas.qwen.kv_cal_audit.v1", lane="KV-CAL-A", date="2026-12-03", fix_commit=FIX,
               audited_head=git("rev-parse", "HEAD").decode().strip(),
               sources={t: hashlib.sha256((ROOT / t).read_bytes()).hexdigest() for t in tools}, artifacts=art)
    a.out.write_text(json.dumps(rec, indent=1, default=str) + "\n")


if __name__ == "__main__":
    main()
