"""KV-CAL2-I 2026-12-03: cross-die link / dependency check of a Qwen KV boot image against the compute-die calendar and the
pair link calendar of the SAME build.  Reads the image WORDS (target1 stage rows + GAP[4][36], target3 ownership,
d2d_cal_image.svh), the compute calendar ROM IMAGES (program.memh segments, leaf_rom.memh filler starts,
user0_face_starts.json) and the link calendar's MESSAGES.  No priced model op window is used for any dependency or slot:
every command edge is decoded from the ROMs, every send / arrive edge from the link calendar.

    python3 -m tools.qwen_static_schedule.mu_kv_link_check --image DIR [--link DIR]      (DIR/link by default)
    python3 -m tools.qwen_static_schedule.mu_kv_link_check --image DIR --cal DIR --pair FILE --starts FILE
    python3 -m tools.qwen_static_schedule.mu_kv_link_check --build IMG_OUT GATE_OUT      (run_mu833 + token_gate outputs:
                      compiles the compute calendar of that build's frame, writes GATE_OUT/link/, checks it)

Checks (a finding names the rule in brackets; any finding = exit 1):
 [image]      471 words, seals, targets.sha256, link layer starts = D2D_CAL_START, link layer lengths = KV stage lengths
 [causality]  every compute-die command after a layer's attention (o_proj first) issues on or after the edge the KV
              RESULT of that (user, token, stage) is visible over the real link calendar
 [link-slot]  the compute die's attention command sits on the link calendar's q send; the KV stage words keep one
              distance to the link's q / result slots in all 36 stages; no two users' messages share a send edge on a
              (die, port) in either direction
 [stage]      every attention command plays at the KV stage begin of the image (GAP words + token starts) + front + its
              segment offset; every layer command plays once a user-stage instance
 [unit]       stream unit, matrix unit, embedding path, command and start edges: no two users, all-pairs over residues mod
              the frame (mu_frame_brute.clashes_of: nested intervals included), windows placed at the DECODED command edges
              (busy length and its centred offset in the op window from mu_calendar.LAYER_WINDOWS: measured units,
              modelled placement)
 [ownership]  target3 leave / deadline = the roots of the image GAP words AND of the GAP words the compute calendar implies
"""
from __future__ import annotations

import argparse
import hashlib
import json
import pickle
import re
import shutil
from pathlib import Path

from .calendar import ScheduleError
from . import mu_calendar as M
from .mu_frame_brute import clashes_of

USERS, STAGES, IMG_BASE = 4, 36, 64
HEAD_STAGE, TOKEN_STAGE = 37, 0
OP_OFS = 8                  # a segment command issues at its op start + 8 (mu_opcal.OP_ENTRY_OFS)
N59_LAND = 8                # RESULT visible = last arrive + CS_RXV + 4 + n59 land + 2 (layer_compile.sys_face_events)
LINK_KIND_Q, LINK_KIND_RESULT = 1, 3
LIMIT = 4                   # examples printed per finding


def _hex(p):
    return [int(x, 16) for x in Path(p).read_text().split()]


def decode_program(path):
    """program.memh (1024 PW + 8 DW) -> {seg: [(offset from the segment origin, command)]}, {seg: (first, cnt)}"""
    w = _hex(path)
    pw, dw = w[:1024], w[1024:1032]
    if len(w) != 1032 or dw[0] >> 32 != 0x43414C44:
        raise ScheduleError(f"{path}: not a DV calendar image ({len(w)} words)")
    desc = {s: ((dw[1 + s] >> 16) & 0xFFFF, dw[1 + s] & 0xFFFF) for s in range(4)}
    ent = {}
    for e in range(dw[0] & 0xFFFF):
        v = pw[IMG_BASE + 2 * e] | (pw[IMG_BASE + 2 * e + 1] << 64)
        ent[e] = (v >> 116, v & ((1 << 116) - 1))
    return ent, desc


def run_of(ent, first, cnt):
    """[(entry index, edge after the start, command)] of a played entry range"""
    t, out = 0, []
    for e in range(first, first + cnt):
        d, c = ent[e]
        t += d
        out.append((e, t, c))
    return out


def op_of(c):
    """the layer programme op of a go command (mu_opcal.layer_entries encoding), None = not a layer op command"""
    if not c & 1:
        return None
    kind, dst = (c >> 1) & 7, (c >> 112) & 15
    names = [o for o, _, _, _ in M.LAYER_WINDOWS]
    if dst == 14:
        return "attention" if kind == 2 else None
    if kind == 1:
        i = ((c >> 4) & 0x1FF) - 1
    elif kind == 2:
        i = (((c >> 26) & 0xFFFFFF) - 0x100) // 0x40
    elif kind == 4:
        k = (((c >> 4) & 0xFFFFFF) - 0x800) // 0x100
        i = [j for j, x in enumerate(M.LAYER_WINDOWS) if x[1] == "coll"][k]
    else:
        return "xc"
    return names[i]


def decode_calendar(cal, T, H):
    """the compute calendar's ROM images -> (go commands [(edge mod H, user, stage, op, offset in its segment, word)],
    starts [(edge mod H, user, stage)], layer-segment offsets {op: offset})"""
    cal = Path(cal)
    ent, desc = decode_program(cal / "program.memh")
    rom = _hex(cal / "leaf_rom.memh")
    h = rom[0]
    if h >> 56 != 0x4F50 or (h >> 34) & 0x3FFFFF != H or h & 0x3FFFFF != T or (h >> 22) & 0xFFF != len(rom) - 1:
        raise ScheduleError(f"leaf ROM header: magic/H/T/entries != this frame (H {H}, T {T}, {len(rom) - 1} entries)")
    seg_off = {}
    for e, t, c in run_of(ent, *desc[1]):
        o = op_of(c)
        if o and o != "xc":
            seg_off[o] = t
    if sorted(seg_off) != sorted(o for o, _, _, _ in M.LAYER_WINDOWS):
        raise ScheduleError(f"layer segment commands do not cover the layer programme: {sorted(seg_off)}")
    face = json.loads((cal / "user0_face_starts.json").read_text())
    # ROM time 0 = the RTL leaf's anchor, the latency user's first stage-1 h_start (qfd_sys_face_mu_dhuser OPSEG)
    anchor = min(x["cycle"] for x in face if x["stage"] == 1)
    runs = []                                                   # (start edge, user, stage, first, cnt)
    for w in rom[1:]:
        t, u, stg = (w >> 19) & 0x3FFFFF, (w >> 41) & 3, (w >> 43) & 63
        runs.append(((t + 1 + anchor) % H, u, stg, (w >> 49) & 0x3FF, (w >> 59) & 0x3FF))
    F = H // T
    for k in range(F):
        for x in face:
            seg = {HEAD_STAGE: 2, TOKEN_STAGE: 0}.get(x["stage"], 1)
            runs.append((x["cycle"] + k * T, 0, x["stage"], *desc[seg]))
    fires, starts = [], []
    for S, u, stg, f, n in runs:
        starts.append((S % H, u, stg))
        layer = 1 <= stg <= STAGES
        base = desc[1][0] if layer else f
        tp = sum(ent[e][0] for e in range(base, f))             # segment offset of the entry before the range
        for e, t, c in run_of(ent, f, n):
            if c & 1:
                off = tp + t
                o = op_of(c) if layer else ("emb" if (c >> 112) & 15 == 14 and (c >> 1) & 7 == 1 else "token")
                fires.append(((S + t) % H, u, stg, o, off, c))
    return fires, starts, seg_off


def load(image, cal, pair, starts):
    image = Path(image)
    d = dict(image=image, cal=Path(cal))
    d["t1"], d["t3"] = _hex(image / "target1.hex"), _hex(image / "target3.hex")
    d["svh"] = (image / "d2d_cal_image.svh").read_text()
    d["price"] = json.loads((image / "price.json").read_text())["frame"]
    d["pair"] = json.loads(Path(pair).read_text())
    st = {u: [] for u in range(USERS)}
    for ln in Path(starts).read_text().split("\n"):
        if ln.strip():
            s, u, i = map(int, ln.split())
            if i < d["price"]["tokens_per_frame"][u]:
                st[u].append(s)
    d["starts"] = st
    return d


def stage_begins(rows, gaps, starts, H):
    """{(user, token, stage 1..36): KV stage begin mod H} of the image words"""
    out = {}
    for u, ss in starts.items():
        for k, s0 in enumerate(ss):
            b = s0
            for s in range(STAGES):
                b += gaps[u][s] + (rows[s - 1]["stage_end"] if s else 0)
                out[(u, k, s + 1)] = b % H
    return out


def sdiff(a, b, H):
    return (a - b + H // 2) % H - H // 2


def check(d):
    """-> (findings [str], record)"""
    F_ = []
    rec = {}
    pr, pair, t1, t3, img = d["price"], d["pair"], d["t1"], d["t3"], d["image"]
    H, T = pr["H"], pr["T_latency_user"]
    prog = pair["program"]
    front = int(prog["layers"][0]["start"])
    # [image]
    if len(t1) != M.KV_LP_SEAL_MU + 1 or t1[-1] != M.KV_LP_SEAL:
        return [f"[image] target1: {len(t1)} words / seal (want {M.KV_LP_SEAL_MU + 1})"], rec
    if len(t3) != 4 or t3[0] != 3 or t3[3] != M.KV_OWN_SEAL:
        F_.append(f"[ownership] target3 {t3}: not [3, leave, deadline, seal]")
    shaf = img / "targets.sha256"
    if shaf.is_file():
        for ln in shaf.read_text().split("\n"):
            if ln.strip():
                h, n = ln.split()
                p = img / Path(n).name
                if p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() != h:
                    F_.append(f"[image] {p.name} differs from targets.sha256")
    rows = M.kv_rows_from_image(t1[:M.KV_LP_GAP0] + [M.KV_LP_SEAL])
    gaps = [t1[M.KV_LP_GAP0 + STAGES * u:M.KV_LP_GAP0 + STAGES * (u + 1)] for u in range(USERS)]
    v = int(re.search(r"D2D_CAL_START = 720'h([0-9a-f]+)", d["svh"]).group(1), 16)
    lay = prog["layers"]
    if [x["start"] for x in lay][1:] != [(v >> (20 * i)) & 0xFFFFF for i in range(36)][1:]:
        F_.append("[image] link calendar layer starts != D2D_CAL_START of the image's d2d_cal_image.svh")
    lens = [lay[0]["start"] + lay[0]["cycles"]] + [x["cycles"] for x in lay[1:]]
    badl = [(s + 1, rows[s]["stage_end"], lens[s]) for s in range(STAGES) if rows[s]["stage_end"] != lens[s]]
    if badl:
        F_.append(f"[image] KV stage lengths != link calendar layer lengths (stage, image, link) {badl[:LIMIT]}")
    st = d["starts"]
    if [len(st[u]) for u in range(USERS)] != pr["tokens_per_frame"]:
        return F_ + [f"[image] token starts {st} do not form the frame {pr['tokens_per_frame']}"], rec
    begins = stage_begins(rows, gaps, st, H)

    # link messages: segment 0 = a decode layer (from the stage begin), segment 1 = the token run (stage 1, from the token
    # start: the embedding window then L0)
    msg = {s: [m for m in pair["messages"] if m["seg"] == s] for s in (0, 1)}
    pick = lambda seg, src, kind, k: sorted(m[k] for m in msg[seg] if m["src"] == src and m["kind"] == kind)
    q = {s: pick(s, "C", LINK_KIND_Q, "cyc")[0] for s in (0, 1)}
    res_tx = {s: pick(s, "K", LINK_KIND_RESULT, "cyc")[0] for s in (0, 1)}
    vis = {s: pick(s, "K", LINK_KIND_RESULT, "arrive")[-1] + pair["die_stages"]["CS_RXV"] + 4 + N59_LAND + 2 for s in (0, 1)}
    org = {0: 0, 1: front}                                      # compute layer origin from the KV stage begin
    for name, x in (("q send", q), ("RESULT send", res_tx), ("RESULT visible", vis)):
        if x[1] - front != x[0]:
            F_.append(f"[link-slot] link calendar: token-run L0 {name} {x[1]} is not the decode layer's {x[0]} + front {front}")
    for k, ref in (("attention_issue", q), ("attention_run", res_tx)):
        bad = [(s + 1, rows[s][k] - ref[s == 0], rows[1][k] - ref[0]) for s in range(STAGES)
               if rows[s][k] - ref[s == 0] != rows[1][k] - ref[0]]
        if bad:
            F_.append(f"[link-slot] KV stage word {k} is not at one distance from its link slot (stage, distance, decode) {bad[:LIMIT]}")

    try:
        fires, cstarts, seg_off = decode_calendar(d["cal"], T, H)
    except ScheduleError as e:
        return F_ + [f"[image] compute calendar: {e}"], rec
    t_att = seg_off["attention"]
    if t_att - OP_OFS != q[0]:
        F_.append(f"[link-slot] compute attention command at layer edge {t_att} (q record at {t_att - OP_OFS}) != link "
                  f"calendar q send {q[0]} (command {q[0] + OP_OFS})")
    oproj = seg_off["o_proj"]

    inst = {}
    for (u, k, s), b in begins.items():
        inst.setdefault((u, s), []).append((k, b))
    layer = {}
    for e, u, s, o, off, c in fires:
        if 1 <= s <= STAGES and o != "xc":
            layer.setdefault((u, s, o), []).append(e)
    names = [o for o, _, _, _ in M.LAYER_WINDOWS]
    at, count_bad = {}, []                                      # (user, token, stage, op) -> command edge
    for (u, s), ks in sorted(inst.items()):
        s1 = int(s == 1)
        for o in names:
            have = list(layer.get((u, s, o), []))
            if len(have) != len(ks):
                count_bad.append((u, s, o, len(have), len(ks)))
                continue
            for k, b in sorted(ks):
                nom = (b + org[s1] + seg_off[o]) % H
                e = min(have, key=lambda x: abs(sdiff(x, nom, H)))
                have.remove(e)
                at[(u, k, s, o)] = e
    if count_bad:
        F_.append(f"[stage] layer commands not played once a stage instance (user, stage, op, played, instances) "
                  f"{count_bad[:LIMIT]} ({len(count_bad)})")

    # [stage] and [causality]
    q_bad, early, n_dep, worst = [], [], 0, None
    after = names[names.index("attention") + 1:]
    for (u, k, s), b in sorted(begins.items()):
        s1 = int(s == 1)
        o0 = b + org[s1]
        if (u, k, s, "attention") in at:
            lag = sdiff(at[(u, k, s, "attention")], o0 + t_att, H)
            if lag:
                q_bad.append((u, k, s, lag))
        for o in after:
            if (u, k, s, o) not in at:
                continue
            edge = sdiff(at[(u, k, s, o)], o0, H)               # issue edge from the compute layer origin
            seen = vis[s1] - org[s1]
            n_dep += 1
            m = edge - seen
            if o == "o_proj" and (worst is None or m < worst[0]):
                worst = (m, edge, seen, u, k, s)
            if m < 0:
                early.append((u, k, s, o, edge, seen))
    if early:
        e = next((x for x in early if x[3] == "o_proj"), early[0])
        F_.append(f"[causality] {e[3]} issues at layer edge {e[4]}, before the KV RESULT is visible at {e[5]} "
                  f"(user {e[0]} token {e[1]} stage {e[2]}; {len(early)} early commands)")
    if q_bad:
        F_.append(f"[stage] attention command off the KV stage begin of the image + front + segment offset (user, token, "
                  f"stage, lag) {q_bad[:LIMIT]} ({len(q_bad)})")

    # the GAP words the compute calendar implies (KV stage begin = attention command - segment offset - front)
    cb = {(u, k, s): (at[(u, k, s, "attention")] - t_att - org[int(s == 1)]) % H
          for (u, k, s) in begins if (u, k, s, "attention") in at}
    implied = [list(g) for g in gaps]
    gbad = []
    for u in range(USERS):
        for s in range(STAGES):
            vals = set()
            for k, s0 in enumerate(st[u]):
                if (u, k, s + 1) not in cb or (s and (u, k, s) not in cb):
                    continue
                prev = cb[(u, k, s)] + rows[s - 1]["stage_end"] if s else s0
                vals.add(sdiff(cb[(u, k, s + 1)], prev, H))
            if vals and vals != {gaps[u][s]}:
                implied[u][s] = sorted(vals)[0]
                gbad.append((M.KV_LP_GAP0 + STAGES * u + s, u, s + 1, gaps[u][s], sorted(vals)[:2]))
    if gbad:
        F_.append(f"[stage] KV GAP words differ from the compute calendar (word, user, stage, image, calendar) "
                  f"{gbad[:LIMIT]} ({len(gbad)})")

    # [link-slot] message exclusivity, both directions, all users, the frame cyclic
    lanes = {}
    for (u, k, s), b in begins.items():
        for m in msg[int(s == 1)]:
            lanes.setdefault((m["src"], m["tx_port"]), []).append((b + m["cyc"], b + m["cyc"] + 1, u, (k, s, m["kind"])))
    n_msg = sum(map(len, lanes.values()))
    for key, items in sorted(lanes.items()):
        bad = clashes_of(items, H, lambda x, y: x[2] == y[2])
        if bad:
            x, y, c = bad[0]
            F_.append(f"[link-slot] die {key[0]} port {key[1]}: two users send on edge {c}: user {x[2]} (token, stage, kind) "
                      f"{x[3]} and user {y[2]} {y[3]}")

    # [unit]
    res = {"su": [], "me": [], "emb": [], "cp.cmd": [], "cp.start": []}
    for (u, k, s, o), e in at.items():
        _, unit, n, busy = next(x for x in M.LAYER_WINDOWS if x[0] == o)
        if unit in ("me", "su"):
            bz = min(busy, n)
            a = e - OP_OFS + (n - bz) // 2
            res[unit].append((a, a + bz, u, (k, f"L{s - 1}.{o}", e)))
    chunk = M.SOURCED["head_cycles"] // 8
    emb_fire = {}
    for e, u, s in cstarts:
        res["cp.start"].append((e, e + 1, u, (0, f"stage {s}", e)))
        if s == HEAD_STAGE:
            for r in ("su", "me"):
                res[r].append((e, e + chunk, u, (0, "head chunk", e)))
    for e, u, s, o, off, c in fires:
        res["cp.cmd"].append((e, e + 1, u, (0, f"stage {s} {o}", e)))
        if o == "emb":
            emb_fire.setdefault(u, []).append(e)
    margin = None
    for (u, k, s), b in begins.items():
        if s == 1:                                              # the embedding path: token start -> L0 origin
            res["emb"].append((b, b + front, u, (k, "token-run embedding", b)))
            if emb_fire.get(u):
                m = min((b + front - e) % H for e in emb_fire[u])
                margin = m if margin is None else min(margin, m)
    if margin is None or margin < prog["embed"]["priced"]:
        F_.append(f"[unit] embedding path: EMB request to the user's next L0 origin {margin} < fetch {prog['embed']['priced']}")
    label = {"su": "stream unit", "me": "matrix unit", "emb": "embedding path", "cp.cmd": "command edge", "cp.start": "start edge"}
    for r, items in res.items():
        bad = clashes_of(items, H, lambda x, y: x[2] == y[2], limit=64)
        if bad:
            # name a stage-1 (L0) participant first: the placement of L0 behind the embedding front is where users meet
            bad.sort(key=lambda p: not any(str(i[3][1]).startswith("L0.") for i in p[:2]))
            x, y, c = bad[0]
            if x[2] > y[2]:
                x, y = y, x
            F_.append(f"[unit] {label[r]} double booked: user {x[2]} {x[3][1]} [{x[0] % H},{x[0] % H + x[1] - x[0]}) and user "
                      f"{y[2]} {y[3][1]} [{y[0] % H},{y[0] % H + y[1] - y[0]}) (frame edges mod H; {len(bad)} pairs)")

    # [ownership]
    lead = d.get("lead")
    own, per = M.kv_ownership_roots_mu(rows, gaps)
    cown, _ = M.kv_ownership_roots_mu(rows, implied)
    for who, o in (("image GAP words", own), ("compute-calendar GAP words", cown)):
        if t3[2] != o[2]:
            F_.append(f"[ownership] target3 deadline {t3[2]} != {o[2]} of the {who}")
        ld = t3[1] - o[1]
        if ld not in ((0, 2) if lead is None else (lead,)):                  # c32 guard lead on the MU leave root
            F_.append(f"[ownership] target3 leave {t3[1]} != {o[1]} of the {who} + guard lead")
    rec.update(F=pr["F"], H=H, T=T, front=front, stage_instances=len(begins), dependent_commands=n_dep,
               o_proj_min_margin=None if worst is None else dict(edges=worst[0], issue=worst[1], visible=worst[2]),
               q_send=q[0], attention_command=t_att, o_proj_command=oproj, result_visible=vis[0],
               link_messages=n_msg, unit_windows={r: len(v) for r, v in res.items()}, emb_margin=margin,
               ownership=t3[1:3], gap_words_equal=144 - len(gbad))
    return F_, rec


def emit_calendar(cal, out):
    """the compute-die ROM images of a compiled frame (mu_qc_cal.images without its own verdicts)"""
    from . import mu_opcal as O
    from . import mu_qc_cal as Q
    out = Path(out)
    out.mkdir(parents=True, exist_ok=True)
    pb = O.playback(cal)
    words = O.rom_words(cal, O.leaf_list(cal, pb))
    dw = list(pb["dw"])
    dw[O.CTX_DW[0]], dw[O.CTX_DW[1]] = Q.CTX_EMPTY
    (out / "program.memh").write_text("".join(f"{x:016x}\n" for x in list(pb["pw"]) + dw))
    (out / "leaf_rom.memh").write_text("".join(f"{x:018x}\n" for x in words))
    (out / "qfd_tt_ctlm_opseg.viamap.hex").write_text(O.viamap_hex(words))
    (out / "receipt.json").write_text(json.dumps(O.receipt(cal, pb), indent=1, default=str) + "\n")
    (out / "user0_face_starts.json").write_text(json.dumps(
        [dict(cycle=S, stage=stg) for S, u, stg, f, n, src, _ in pb["starts"] if src == "face" and S < cal["T"]]) + "\n")


def bundle_from_build(img_out, gate_out):
    """run_mu833 IMG_OUT + token_gate GATE_OUT -> GATE_OUT/link/{image/, dv/, pair_calendar.json, kv_bench_starts.txt,
    kv_fs_inputs.json}: the compute calendar of the frame THIS build compiled"""
    from . import mu_qc_cal as Q
    I, G = Path(img_out), Path(gate_out)
    L = G / "link"
    (L / "image").mkdir(parents=True, exist_ok=True)
    for n in ("target1.hex", "target3.hex"):
        shutil.copyfile(I / "cmp_mu833" / n, L / "image" / n)
    shutil.copyfile(I / "img_bnd/d2d_cal_image.svh", L / "image/d2d_cal_image.svh")
    shutil.copyfile(I / "img_bnd/program/calendar.json", L / "pair_calendar.json")
    fs = pickle.load(open(G / "fs_in.pkl", "rb"))
    keep = M.KV_LINK, dict(M.KV_PHASE), M.KV_ATT_END
    try:
        M.KV_PHASE.update(fs["PHASE"])
        M.KV_ATT_END = fs["ATT_END"]
        M.KV_LINK = fs.get("LINK")
        ft = fs["filler_tokens"]
        hint, cal = M.kv_frame_search(fs["rows"], fs["F"], filler_tokens=ft)
        if M.KV_LINK is None:                                   # priced-window frame: played as mu_qc_cal's frame of record
            p = M.kv_frame_params(fs["rows"])
            p["dv_l0_front"] = int(json.loads((L / "pair_calendar.json").read_text())["program"]["layers"][0]["start"])
            from . import mu_opcal as O
            cal = O.compile_frame(fs["F"], p=p, starts=list(hint), filler_tokens=ft)
        st = M.kv_frame_starts(cal)
        gaps, _ = M.kv_gap_table(cal)
        if gaps != [_hex(L / "image/target1.hex")[M.KV_LP_GAP0 + 36 * u:M.KV_LP_GAP0 + 36 * (u + 1)] for u in range(4)]:
            print("note: the recompiled compute frame's GAP words differ from the image (reported by the check)")
        emit_calendar(cal, L / "dv")
    finally:
        M.KV_LINK, M.KV_ATT_END = keep[0], keep[2]
        M.KV_PHASE.clear()
        M.KV_PHASE.update(keep[1])
    H = cal["H"]
    two = sorted((s + k * H, u, i + k * len(ss)) for u, ss in st.items() for i, s in enumerate(ss) for k in (0, 1))
    (L / "kv_bench_starts.txt").write_text("".join(f"{s} {u} {i}\n" for s, u, i in two))
    (L / "image/price.json").write_text(json.dumps(dict(frame=dict(
        F=fs["F"], H=H, T_latency_user=cal["T"], tokens_per_frame=[cal["tokens_per_frame"][u] for u in range(4)],
        filler_first_starts=list(hint))), indent=1) + "\n")
    return load(L / "image", L / "dv", L / "pair_calendar.json", L / "kv_bench_starts.txt")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--image")
    ap.add_argument("--link", help="directory with dv/, pair_calendar.json, kv_bench_starts.txt (default IMAGE/link)")
    ap.add_argument("--cal")
    ap.add_argument("--pair")
    ap.add_argument("--starts")
    ap.add_argument("--build", nargs=2, metavar=("IMG_OUT", "GATE_OUT"))
    ap.add_argument("--json", help="also write the verdict record here")
    a = ap.parse_args(argv)
    if a.build:
        d = bundle_from_build(*a.build)
    elif a.image:
        L = Path(a.link) if a.link else Path(a.image) / "link"
        d = load(a.image, a.cal or L / "dv", a.pair or L / "pair_calendar.json", a.starts or L / "kv_bench_starts.txt")
    else:
        ap.error("--image or --build")
    fails, rec = check(d)
    out = dict(schema="opentallas.qwen.kv_cross_die_link_check.v1", verdict="FAIL" if fails else "PASS", findings=fails, **rec)
    if a.json:
        Path(a.json).write_text(json.dumps(out, indent=1) + "\n")
    for f in fails:
        print("FINDING", f)
    print(f"KV_LINK_CHECK_{out['verdict']} " + json.dumps(rec))
    return 1 if fails else 0


if __name__ == "__main__":
    raise SystemExit(main())
