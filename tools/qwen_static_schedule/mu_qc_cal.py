"""KV-CAL-B 2026-12-03: the Qwen compute-die (DV) 4-user calendar compiled from the SAME frame as the KV die boot image
of record, with a cross-die consistency check.

    python3 -m tools.qwen_static_schedule.mu_qc_cal [--image DIR] [--inputs DIR] [--out DIR] [--mutant NAME]

Inputs (nothing is searched):
  --image   the KV image of record (results/rtl/kv_img_mu833_1203_vreq): target1.hex (the 36 KV stage rows + GAP[4][36]),
            target3.hex (ownership), price.json (F, H, T, filler first starts), d2d_cal_image.svh
  --inputs  kv_fs_inputs.json (the KV compile's frame-search inputs: rows, F, ATT_END, PHASE), kv_bench_starts.txt (the
            token starts the KV RTL boot bench tb_mu_kv_boot played on the image) and pair_calendar.json (the pair link
            calendar the same KV build compiled: program/calendar.json)
Compile = mu_opcal.compile_frame(F, kv_frame_params(rows) + dv_l0_front, starts = price.json's, 1 filler token)
  op_latency   NOT in the KV image's inputs: the compute die's layer windows under that pair image (pair program.windows:
               qkv carries the VM result face, attn_kv the service pad and STATUS tail).  The frame of record uses the KV
               compile's priced model windows, so check_link() FAILS on it; successor() compiles the candidate with them
  dv_l0_front  the compute die's L0 begins at pair layers[0].start (after the embedding window)
check() fails closed on: frame / GAP table != the KV image; any compute-die layer command not at (KV image stage begin +
front) + its image offset; the latency user's stage starts != the pair calendar's layer starts; command-edge collisions.  check_unit_windows(): unit double booking at the played positions.  check_link(): q send / attention op / o_proj issue against the
pair link calendar's KV RESULT.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import re
from pathlib import Path

from .calendar import ScheduleError
from . import mu_calendar as M
from . import mu_opcal as O

ROOT = Path(__file__).resolve().parents[2]
IMAGE = ROOT / "results/rtl/kv_img_mu833_1203_vreq"
OUT = ROOT / "results/rtl/qc_cal_mu833_1203_f5"
INPUTS = OUT / "inputs"
PAIR_OPS = (("rmsnorm1", "rmsnorm1"), ("qkv", "qkv"), ("qknorm_rope", "qknorm_rope"), ("attn_kv", "attention"))
N59_LAND = 8                # layer_compile.sys_face_events: KV RESULT visible = arrive + CS_RXV + 4 + n59 land + 2
CTX_EMPTY = (0, O.CTX_TAG << 48)          # DW5 / DW6: the tagged empty boot record (fillers arrive on ctx_x, CTX_SRC 1)
MUTANTS = {                 # name -> text the refusal must contain
    "collide_me": "unit collision on me",
    "gap": "KV GAP table",
    "gap_dvm": "cross-die layer command",
    "f3": "frame F",
    "old_playback": "cross-die layer command",
    "successor_vs_image": "KV GAP table",
    "link_model_windows": "before the KV RESULT",
    "leaf_anchor": "leaf ROM anchor",
}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def hexw(p):
    return [int(x, 16) for x in Path(p).read_text().split()]


def load(image=IMAGE, inputs=INPUTS):
    image, inputs = Path(image), Path(inputs)
    fs = json.loads((inputs / "kv_fs_inputs.json").read_text())
    pair = json.loads((inputs / "pair_calendar.json").read_text())
    price = json.loads((image / "price.json").read_text())["frame"]
    mu = hexw(image / "target1.hex")
    if len(mu) != M.KV_LP_SEAL_MU + 1 or mu[-1] != M.KV_LP_SEAL_MU and mu[-1] != M.KV_LP_SEAL:
        raise ScheduleError(f"KV MU image: {len(mu)} words")
    rows = M.kv_rows_from_image(mu[:M.KV_LP_GAP0] + [M.KV_LP_SEAL])
    if rows != fs["rows"]:
        raise ScheduleError("KV stage rows of the compile inputs differ from the KV image of record")
    gaps = [mu[M.KV_LP_GAP0 + 36 * u: M.KV_LP_GAP0 + 36 * (u + 1)] for u in range(4)]
    svh = (image / "d2d_cal_image.svh").read_text()
    v = int(re.search(r"D2D_CAL_START = 720'h([0-9a-f]+)", svh).group(1), 16)
    cal_start = [(v >> (20 * i)) & 0xFFFFF for i in range(36)]
    lay = pair["program"]["layers"]
    if [x["start"] for x in lay][1:] != cal_start[1:]:
        raise ScheduleError("pair_calendar.json is not the calendar of the image's d2d_cal_image.svh")
    return dict(image=image, inputs=inputs, fs=fs, pair=pair, price=price, rows=rows, gaps=gaps,
                own=hexw(image / "target3.hex"))


def params(d, link=False):
    """link False: the KV image's own compile inputs (frame of record).  link True: the CANDIDATE successor frame, the
    compute die's op windows taken from the pair link calendar and the L0 front reserved where it is played"""
    M.KV_PHASE.update(d["fs"]["PHASE"])
    M.KV_ATT_END = d["fs"]["ATT_END"]
    p = M.kv_frame_params(d["rows"])
    prog = d["pair"]["program"]
    w = prog["windows"]
    if w["L0"] != w["L1_35"]:
        raise ScheduleError("pair calendar: L0 and L1..35 op windows differ")
    if link:
        p["op_latency"] = {ours: int(w["L1_35"][theirs]) for theirs, ours in PAIR_OPS}
        p["dv_l0_reserve"] = 1
    front = int(prog["layers"][0]["start"])
    if front != p["l0_extra"] or front != prog["embed"]["cycles"]:
        raise ScheduleError(f"L0 front {front} != KV stage-1 excess {p['l0_extra']} / embedding window")
    p["dv_l0_front"] = front
    return p


def build(d, F=None, p=None, link=False):
    p = params(d, link) if p is None else p
    pr = d["price"]
    return O.compile_frame(F or pr["F"], p=p, starts=pr["filler_first_starts"], filler_tokens=1)


def kv_stage_begins(d):
    """{(user, token, stage 1..36): begin} played by the KV die from the IMAGE alone (rows + GAP table + token starts)"""
    pr = d["price"]
    if "starts" in d:                                    # successor(): the candidate's own table and token starts
        st = d["starts"]
        begins = M.kv_programme_events(d["rows"], d["gaps"], st, pr["H"], detail=True)[4]
        M.check_kv_programme(d["rows"], d["gaps"], st, pr["H"])
        return {(u, k, s): b for u, k, s, b in begins}, st
    st = {u: [] for u in range(4)}                       # the host token starts the KV RTL boot bench played, frame 0
    for ln in (d["inputs"] / "kv_bench_starts.txt").read_text().split("\n"):
        if ln.strip():
            s, u, i = map(int, ln.split())
            if i < pr["tokens_per_frame"][u]:
                st[u].append(s)
    if st[0] != [k * pr["T_latency_user"] for k in range(pr["F"])] or [len(st[u]) for u in range(4)] != pr["tokens_per_frame"]:
        raise ScheduleError(f"KV bench token starts do not form the image frame: {st}")
    begins = M.kv_programme_events(d["rows"], d["gaps"], st, pr["H"], detail=True)[4]
    M.check_kv_programme(d["rows"], d["gaps"], st, pr["H"])
    return {(u, k, s): b for u, k, s, b in begins}, st


def played(cal, pb):
    """every go entry as played: [(edge, user, stage, word, start)] (edge = start + entry offset, not reduced mod H)"""
    desc, segs, out = pb["desc"], cal["segs"], []
    for S, u, stg, f, cnt, src, _ in pb["starts"]:
        seg = next(k for k, (a, n) in desc.items() if a <= f < a + n) if isinstance(desc, dict) else \
            next(k for k in range(len(desc)) if desc[k][0] <= f < desc[k][0] + desc[k][1])
        i0 = f - desc[seg][0]
        tp = segs[seg][i0 - 1][0] if i0 else 0
        out += [(S + t - tp, u, stg, c, S) for t, c in segs[seg][i0:i0 + cnt] if c & 1]
    return out


def check_unit_windows(cal, front):
    """the reservations moved to the PLAYED positions (L0: the rmsnorm1 stream-unit window and the command-plane edges of
    the L0 image start at the L0 front), then every resource disjoint over all users, cyclically"""
    H, per = cal["H"], {}
    for u, seq in cal["schedule"].items():
        for n, t0, b in seq:
            l0 = not cal["inputs"].get("dv_l0_reserve") and b.get("stage") == 1 and \
                (b["kind"] == "layer" or b.get("group", "").startswith("rmsnorm1"))
            for res, iv in b["windows"].items():
                for a, bb in iv:
                    off = front if l0 and (res.startswith("cp.") or (res == "su" and a < 15)) else 0
                    r0 = (a + t0 + off) % H
                    for k in (-1, 0, 1):
                        per.setdefault(res, []).append((r0 + k * H, r0 + bb - a + k * H, u, n))
    bad = []
    for res, lst in sorted(per.items()):
        if res in M.SELF_OK:                  # one user's own events may share; two users' not, nested ones included
            pairs = [(x + (None,), y + (None,)) for x, y in M.other_user_overlaps({(a, b, u) for a, b, u, _ in lst})]
        else:                                 # nothing may share: sorted neighbours disjoint <=> all pairs disjoint
            lst.sort()
            pairs = [(x, y) for x, y in zip(lst, lst[1:]) if y[0] < x[1]]
        for x, y in pairs[:1]:
            bad.append(f"unit collision on {res}: user {x[2]} {x[3]} [{x[0]},{x[1]}) and user {y[2]} {y[3]} [{y[0]},{y[1]})")
    return bad


def successor(d):
    """the candidate link-consistent frame and the KV GAP table / token starts it would need: (cal, d with them)"""
    cal = build(d, link=True)
    gaps, _ = M.kv_gap_table(cal)
    st = M.kv_frame_starts(cal)
    M.check_kv_programme(d["rows"], gaps, st, cal["H"])
    d2 = dict(d, gaps=gaps, starts=st)
    d2["own"] = M.kv_ownership_roots_mu(d["rows"], gaps)[0]
    return cal, d2


def check_link(cal, d):
    """the compute die's attention op against the pair link calendar of the same KV build: q record out, KV RESULT back,
    o_proj issue -> (failures, record)"""
    pair = d["pair"]
    front = int(pair["program"]["layers"][0]["start"])
    msgs, stages = pair["messages"], pair["die_stages"]
    ops = dict(M.layer_block(cal["inputs"])["ops"])
    pick = lambda seg, src, kind, k: [m[k] for m in msgs if m["seg"] == seg and m["src"] == src and m["kind"] == kind]
    q, ql0 = min(pick(0, "C", 1, "cyc")), min(pick(1, "C", 1, "cyc"))
    res, resl0 = max(pick(0, "K", 3, "arrive")), max(pick(1, "K", 3, "arrive"))
    vis = res + stages["CS_RXV"] + 4 + N59_LAND + 2
    ent = O.layer_entries(cal["inputs"])
    oproj = min(t for t, c, o in ent if o == "o_proj")
    seg_t = min(t for t, c, o in ent if o == "attention")
    end = pair["program"]["layer"]["attn_end"]
    fails = []
    if ql0 - front != q or resl0 - front != res:
        fails.append(f"pair calendar: L0 q / RESULT ({ql0}, {resl0}) are not the decode ones + front {front}")
    if oproj < vis:
        fails.append(f"link: o_proj issues at layer edge {oproj}, before the KV RESULT is visible at {vis}")
    if ops["attention"] != (q, end):
        fails.append(f"link: compute-die attention op {ops['attention']} != link calendar (q send {q}, attention end {end})")
    return fails, dict(q_send=q, attn_end=end, kv_result_last_arrive=res, kv_result_visible=vis, o_proj_issue=oproj,
                       attention_seg_issue=seg_t, attention_op=ops["attention"])


def check_layer_commands(cal, pb, begins, front):
    """every compute-die layer command against the KV stage begins of the image: lag = played edge - (KV stage begin +
    front (stage 1) + image offset).  The q-record group (the attention LOCAL SEG) has lag 0: it is the cross-die event.
    Every command is played exactly once a layer; lags never decrease along the image; before the q group <= 0, after it
    >= 0; stage 1 never < 0 (nothing before the embedding has landed); the latency user is rigid (all 0).
    -> (failures, commands checked, commands that wait)"""
    H = cal["H"]
    ent = [(t, c) for t, c in cal["segs"][1] if c & 1]
    qi = [i for i, (t, c) in enumerate(ent) if (c >> 112) & 15 == 14 and (c >> 1) & 7 == 2]
    if len(qi) != 1:
        return [f"cross-die layer command: {len(qi)} attention q records in the layer image"], 0, 0
    qi = qi[0]
    have = {}
    for e, u, s, c, _ in played(cal, pb):
        if 1 <= s <= 36:
            have.setdefault((u, s, O.reloc(c, u)), []).append(e % H)
    bad, n, waits, inst = [], 0, 0, {}
    for (u, k, s), b in begins.items():
        inst.setdefault((u, s), []).append((k, b))
    for (u, s), ks in sorted(inst.items()):
        off = front if s == 1 else 0
        lags = {k: [] for k, _ in ks}
        for t, c in ent:
            word = O.reloc(c, u)
            got = list(have.pop((u, s, word), []))
            if len(got) != len(ks):
                bad.append(f"user {u} stage {s}: command at image offset {t} played {len(got)} times a frame, want {len(ks)}")
                lags = None
                break
            for k, b in ks:
                nom = (b + off + t) % H
                e = min(got, key=lambda x: min((x - nom) % H, (nom - x) % H))
                got.remove(e)
                lags[k].append(((e - nom + H // 2) % H) - H // 2)
                n += 1
        for k, lg in (lags or {}).items():
            waits += sum(1 for x in lg if x)
            why = None
            if lg[qi] != 0:
                why = f"q record {lg[qi]:+d} edges from KV stage begin + front + image offset"
            elif any(x > y for x, y in zip(lg, lg[1:])):
                why = f"commands out of the image's spacing (lags {lg})"
            elif s == 1 and min(lg) < 0:
                why = f"a stage-1 command {min(lg):+d} edges before the L0 origin (embedding not landed)"
            elif u == 0 and any(lg):
                why = f"latency user not rigid (lags {lg})"
            if why:
                bad.append(f"user {u} token {k} stage {s}: {why}")
    if have:
        bad.append(f"{len(have)} layer commands with no KV stage")
    return ([f"cross-die layer command: {len(bad)} layers wrong; first: {bad[0]}"] if bad else []), n, waits


def check(cal, d):
    """the frame against the KV die: -> (failures, record).  Independent of the compiler's reservations; includes the
    command-edge collisions.  The link calendar's attention window (check_link) and the unit windows at the played
    positions (check_unit_windows) are separate verdicts."""
    fails, rec = [], {}
    pr, pair, H = d["price"], d["pair"], d["price"]["H"]
    front = int(pair["program"]["layers"][0]["start"])
    got = dict(F=cal["frame_tokens"], H=cal["H"], T=cal["T"],
               tokens_per_frame=[cal["tokens_per_frame"][u] for u in range(4)])
    want = dict(F=pr["F"], H=H, T=pr["T_latency_user"], tokens_per_frame=pr["tokens_per_frame"])
    if got != want:
        return [f"cross-die: compute-die frame F/H/T/tokens {got} != KV image frame {want}: calendar refused"], rec
    st = M.kv_frame_starts(cal)
    first = [min(st[u]) for u in (1, 2, 3)]
    begins, kvst = kv_stage_begins(d)
    try:
        gaps, _ = M.kv_gap_table(cal)
    except ScheduleError as e:
        return [f"cross-die: KV GAP table cannot be derived from the compute-die calendar: {e}"], rec
    ndiff = [(u, s + 1, gaps[u][s], d["gaps"][u][s]) for u in range(4) for s in range(36) if gaps[u][s] != d["gaps"][u][s]]
    if ndiff:
        fails.append(f"cross-die: KV GAP table of the compute-die calendar != KV image: {len(ndiff)} words, "
                     f"(user, stage, compute, KV) {ndiff[:4]}")
    if {u: list(v) for u, v in st.items()} != {u: list(v) for u, v in kvst.items()}:
        fails.append(f"cross-die: token starts {st} != KV image {kvst}")
    own, _ = M.kv_ownership_roots_mu(d["rows"], d["gaps"])
    if own[2] != d["own"][2]:
        fails.append(f"cross-die: ownership deadline {own[2]} != KV target3 {d['own'][2]}")
    pb = O.playback(cal)
    lf, nl, nw = check_layer_commands(cal, pb, begins, front)
    fails += lf
    # the RTL leaf (qfd_sys_face_mu_dhuser OPSEG) anchors its frame counter on the latency user's first stage-1 h_start:
    # the leaf ROM times must be relative to exactly that frame time
    anchor = min(S for S, u, stg, f, n, src, _ in pb["starts"] if src == "face" and stg == 1) % H
    if cal.get("leaf_anchor", 0) != anchor:
        fails.append(f"cross-die: leaf ROM anchor {cal.get('leaf_anchor', 0)} != the latency user's L0 face start {anchor}: "
                     f"every filler start would play {(anchor - cal.get('leaf_anchor', 0)) % H} edges late")
    # the latency user's face stage starts = the pair link calendar's layer starts
    T = cal["T"]
    face = {(S // T, stg): S % T for S, u, stg, f, n, src, _ in pb["starts"] if src == "face" and 1 <= stg <= 36}
    lay = [x["start"] for x in pair["program"]["layers"]]
    badf = [(k, s, face.get((k, s)), lay[s - 1]) for k in range(cal["frame_tokens"]) for s in range(1, 37)
            if face.get((k, s)) != lay[s - 1]]
    if badf:
        fails.append(f"cross-die: latency-user stage starts != pair calendar layer starts (token, stage, calendar, link) {badf[:3]}")
    # token turn-round: every user's EMB request leaves in time for that user's next token's L0 (front) start
    emb = [(e % H, u) for e, u, s, c, _ in played(cal, pb) if s == 0 and O._is_emb(c)]
    margin = None
    for e, u in emb:
        nxt = min((b + front - e) % H for (uu, k, s), b in begins.items() if uu == u and s == 1)
        margin = nxt if margin is None else min(margin, nxt)
    if margin is None or margin < pair["program"]["embed"]["priced"]:
        fails.append(f"cross-die: EMB request to next L0 start {margin} < embedding fetch {pair['program']['embed']['priced']}")
    edges, starts = {}, {}
    for e, u, s, c, _ in played(cal, pb):
        edges.setdefault(e % H, set()).add(u)
    for S, u, *_ in pb["starts"]:
        starts.setdefault(S % H, []).append(u)
    if any(len(v) > 1 for v in edges.values()) or any(len(v) > 1 for v in starts.values()):
        fails.append("unit collision on cp: two users' commands or starts on one edge")
    rec = dict(frame=got, leaf_anchor=cal.get("leaf_anchor", 0), filler_first_starts=first, token_starts=st, gap_words_equal=144 - len(ndiff),
               kv_stage_begins=len(begins), layer_commands_checked=nl, layer_commands_waiting_off_the_q_group=nw,
               l0_front=front, emb_to_next_l0_min=margin,
               ownership_deadline=own[2], face_stage_starts_checked=36 * cal["frame_tokens"])
    return fails, rec


def full_check(cal, d):
    return check(cal, d)[0] + check_unit_windows(cal, cal["inputs"].get("dv_l0_front", 0)), None


def mutant(name, d):
    """hand-made wrong calendars; each must be refused with MUTANTS[name]"""
    if name == "f3":                                       # the older F 3 frame against the F 5 image
        return full_check(O.compile_frame(3), d)
    if name == "successor_vs_image":                       # the candidate frame must not pass against the KV image of record
        return full_check(build(d, link=True), d)
    cal = build(d)
    if name == "leaf_anchor":                              # the leaf ROM built relative to the token start (12-03 defect)
        del cal["leaf_anchor"]
        return full_check(cal, d)
    if name == "link_model_windows":                       # the priced model op windows against the link calendar
        return check_link(cal, d)
    if name == "old_playback":                             # merged filler L0 runs / face L0 at the token start
        del cal["inputs"]["dv_l0_front"]
        return full_check(cal, d)
    cal, d = successor(d)                                  # the hand-made faults start from the fully passing candidate
    cal = copy.deepcopy(cal)
    s1 = cal["schedule"][1]
    if name == "collide_me":                               # filler 1 L5.o_proj moved onto the latency user's ME window
        i = next(i for i, x in enumerate(s1) if x[0] == "L5.o_proj")
        n, t0, b = s1[i]
        a = b["windows"]["me"][0][0]
        H = cal["H"]
        u0 = sorted((t + x) % H for nn, t, bb in cal["schedule"][0] for x, _ in bb["windows"].get("me", []))
        tgt = min(u0, key=lambda x: abs(x - (t0 + a) % H))
        s1[i] = (n, t0 + (tgt - (t0 + a) % H), b)
    elif name == "gap":                                    # one KV gap changed: filler 2 from layer 7 on, 8 edges late
        s2 = cal["schedule"][2]
        i = next(i for i, x in enumerate(s2) if x[0].startswith("L7."))
        cal["schedule"][2] = [(n, t0 + (8 if k >= i else 0), b) for k, (n, t0, b) in enumerate(s2)]
    elif name == "gap_dvm":                                # one compute-only unit moved 8 edges (no KV window in it)
        i = next(i for i, x in enumerate(s1) if x[0] == "L9.gate_up")
        n, t0, b = s1[i]
        s1[i] = (n, t0 - 8, b)
    else:
        raise ValueError(name)
    return full_check(cal, d)


def images(cal, d, out):
    """check the frame, then write the DV calendar images -> (record, link verdict)"""
    out.mkdir(parents=True, exist_ok=True)
    fails, rec = check(cal, d)
    uf = check_unit_windows(cal, cal["inputs"]["dv_l0_front"])
    if fails:
        raise ScheduleError("; ".join(fails))
    lf, lr = check_link(cal, d)
    pb = O.playback(cal)
    L = O.leaf_list(cal, pb)
    words = O.rom_words(cal, L)
    dw = list(pb["dw"])
    if any(dw[i] for i in O.CTX_DW):
        raise ScheduleError("DW5 / DW6 not empty")
    dw[O.CTX_DW[0]], dw[O.CTX_DW[1]] = CTX_EMPTY
    (out / "program.memh").write_text("".join(f"{x:016x}\n" for x in list(pb["pw"]) + dw))
    (out / "leaf_rom.memh").write_text("".join(f"{x:018x}\n" for x in words))
    (out / "qfd_tt_ctlm_opseg.viamap.hex").write_text(O.viamap_hex(words))
    (out / "receipt.json").write_text(json.dumps(O.receipt(cal, pb), indent=1, default=str) + "\n")
    (out / "user0_face_starts.json").write_text(json.dumps(
        [dict(cycle=S, stage=stg) for S, u, stg, f, n, src, _ in pb["starts"] if src == "face" and S < cal["T"]]) + "\n")
    rec.update(leaf_entries=len(L), fires_per_frame=len(pb["fires"]),
               tok_s=dict(latency_user=round(cal["frame_tokens"] * O.CLK / cal["H"], 1), aggregate=round(cal["aggregate_tok_s"], 1)),
               dhobs_lists_equal_rtl_default_f16=O.dhobs_lists(cal) == O.dhobs_lists(O.compile_frame(16)))
    return rec, dict(verdict="FAIL" if lf else "PASS", failures=lf, **lr), dict(verdict="FAIL" if uf else "PASS", failures=uf)


def emit(d, out):
    out = Path(out)
    rec, link, units = images(build(d), d, out / "dv")
    cand, d2 = successor(d)
    crec, clink, cunits = images(cand, d2, out / "candidate_link")
    flat = lambda g: [x for r in g for x in r]
    diff = [dict(word=M.KV_LP_GAP0 + i, user=i // 36, stage=i % 36 + 1, image=a, candidate=b)
            for i, (a, b) in enumerate(zip(flat(d["gaps"]), flat(d2["gaps"]))) if a != b]
    (out / "candidate_link/kv_gap_delta.json").write_text(json.dumps(
        dict(target1_words_changed=diff, ownership_image=d["own"], ownership_candidate=d2["own"],
             token_starts=d2["starts"]), indent=1) + "\n")
    mut = {}
    for n, key in MUTANTS.items():
        f, _ = mutant(n, d)
        hit = [x for x in f if key in x]
        mut[n] = dict(refused=bool(f), required=key, matched=bool(hit), message=(hit or f or [""])[0][:600], failures=len(f))
    img = d["image"]
    names = ("target1.hex", "target3.hex", "d2d_cal_image.svh", "boot_bundle.json.gz", "price.json", "targets.sha256")
    p = cand["inputs"]
    eq = dict(schema="opentallas.qwen.qc_cal_cross_die.v1",
              kv_image=str(img.resolve().relative_to(ROOT)), kv_image_sha256={n: sha(img / n) for n in names},
              inputs_sha256={q.name: sha(q) for q in sorted(d["inputs"].iterdir())},
              frame_of_record=dict(directory="dv", frame_equality="PASS", check=rec, link_calendar=link, unit_windows_as_played=units,
                                   compile=dict(dv_l0_front=build(d)["inputs"]["dv_l0_front"], filler_tokens=1)),
              candidate_link=dict(directory="candidate_link", status="CANDIDATE, not adopted: needs a successor KV boot image",
                                  frame_vs_own_kv_table="PASS", check=crec, link_calendar=clink, unit_windows_as_played=cunits,
                                  compile=dict(op_latency=p["op_latency"], dv_l0_front=p["dv_l0_front"], dv_l0_reserve=1),
                                  kv_gap_words_changed=len(diff)),
              source_sha256={f: sha(ROOT / f) for f in ("tools/qwen_static_schedule/mu_qc_cal.py",
                                                         "tools/qwen_static_schedule/mu_opcal.py",
                                                         "tools/qwen_static_schedule/mu_calendar.py")},
              static_mutants=mut)
    eq["verdict"] = dict(frame_equality_with_kv_image="PASS", frame_of_record_link=link["verdict"],
                         frame_of_record_units_as_played=units["verdict"], candidate_link=clink["verdict"],
                         candidate_units_as_played=cunits["verdict"],
                         mutants="PASS" if all(m["matched"] for m in mut.values()) else "FAIL")
    (out / "equality.json").write_text(json.dumps(eq, indent=1, default=str) + "\n")
    return eq


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--image", default=IMAGE)
    ap.add_argument("--inputs", default=INPUTS)
    ap.add_argument("--out")
    ap.add_argument("--mutant", choices=sorted(MUTANTS))
    a = ap.parse_args(argv)
    d = load(a.image, a.inputs)
    if a.mutant:
        f, _ = mutant(a.mutant, d)
        print(f"QC_CAL_{'FAIL' if f else 'PASS'} mutant {a.mutant}: " + " | ".join(x[:400] for x in f))
        return 1 if f else 0
    if a.out:
        eq = emit(d, a.out)
        print(json.dumps(eq, indent=1, default=str))
        return 0 if eq["verdict"]["mutants"] == "PASS" else 1
    cal = build(d)
    f, rec = check(cal, d)
    print(f"QC_CAL_FRAME_{'FAIL' if f else 'PASS'} " + (" | ".join(f) if f else json.dumps(rec, default=str)))
    lf, lr = check_link(cal, d)
    print(f"QC_CAL_LINK_{'FAIL' if lf else 'PASS'} " + (" | ".join(lf) if lf else json.dumps(lr)))
    uf = check_unit_windows(cal, cal["inputs"]["dv_l0_front"])
    print(f"QC_CAL_UNITS_{'FAIL' if uf else 'PASS'} " + " | ".join(uf))
    return 1 if f or lf or uf else 0


if __name__ == "__main__":
    raise SystemExit(main())
