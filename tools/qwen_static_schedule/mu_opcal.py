"""MU-QW-B1 2026-10-19 (coordinator: B1 = option 2): op-granular playback of the Qwen ROM 4-user static calendar.

Why.  The 4-user calendar of record (mu_calendar.compile_calendar, op granularity, ~14,054 tok/s) lets a filler user wait
between the programme ops of a decode layer.  The RTL as built (qfd_dv_cmd_cal_mu) starts one rigid segment per stage
start, and the stage starts come from the closed qfd_sys_face T calendar (NE 64 events a token period), so the RTL can
only play whole layers: 2 users, 9,291 tok/s (MU-ADOPT-TOK F-TOK-2).  A filler needs ~150 op starts a token; the T
calendar cannot carry them and the closed face is not re-closed (coordinator).

What this compiles (one source for the three images):
  1. the DV calendar image (qfd_dv_cmd_cal_mu PW/DW): the decode-layer segment is laid out in OP GROUPS (programme ops;
     an op shorter than MIN_OP_CYC cycles is fused with the next op), every group's first entry 4-aligned (NOP pads after
     the previous group) and >= T0_MIN edges after the previous entry.  A group run [g_i .. g_j] of one layer is then a
     contiguous entry sub-range [first, first + cnt) of the layer segment that plays with the layer segment's own deltas.
  2. the op-start list of the observer leaf qfd_sys_face_mu_dhuser (OPSEG mode, beside the closed qfd_sys_face): one
     entry per filler segment start {t, user, stage, first, cnt}; the leaf plays it at compiled edges (frame counter
     anchored on the latency user's L0 stage start, period H) and qfd_dv_cmd_cal_mu starts that user's playhead on the
     explicit range.  A filler that does not wait between groups keeps playing (no start); after a wait w >= 1 the leaf
     starts the next run at S' = (the previous run's last entry edge) + w, so every entry fires exactly where the
     calendar placed its op.  The latency user (user 0) keeps the face's layer-granular stage starts: its timeline, its
     segments and its command edges are the single-user ones (cycle-identical).
  3. a PERIODIC frame: the record is a finite-horizon greedy list schedule; a ROM-played list must repeat.  Frame =
     F latency-user tokens (H = F x T); reservations are cyclic (every window also at +-H); a filler places WHOLE tokens
     inside [s_k, s_k + H) (priority policy = the record's: user 1 first, then 2, 3), so the frame repeats exactly.
Command-plane resources the RTL faults on are scheduled too (record_cp): cp.start (one start port: the face's stage
starts and the leaf's starts), cp.cmd (one cmd register), cp.done (one done register), cp.stn (F-TOK-1 station window),
and am.root (the argmax root merge, item 2 of the coordinator: the root (qfd_dv_scalar2) merges one user's candidates
at a time, so two users' LM-head emits must never be in flight at the root together; the RTL carries the user with the
candidates and faults on a mixed merge; here it is a reserved window, checked again by check_root_merge()).
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .calendar import ScheduleError
from . import mu_calendar as M
from . import mu_tok_cases as C

NU = 4
T0_MIN = 4 + (NU - 1)       # qfd_dv_cmd_cal_mu: a filler playhead's first entry T_0 >= 4 + (NU - 1)
MIN_OP_CYC = 16             # an op shorter than this cannot open a run (T0_MIN + 3 NOP pads + its own entry offset)
OP_ENTRY_OFS = 8            # every op's commands from its op start + 8 (the smoke image convention, >= T0_MIN)
AM_EMIT_T = 8               # the token-start segment emits the previous token's argmax at T = 8
# argmax root merge span: the AMAX emit reaches slice i of a 12-slice chain i edges after issue (cmd_eo register per
# slice), its AMI/AMV beats travel <= 11 hops x 2 edges (scalar out register + the top's pin register) + 2 beats to the
# root; 1 + 11 + 22 + 2 = 36 edges after the emit the last candidate has merged.  48 = 36 + 12 margin.
AM_ROOT_SPAN = 48
# MU-OPCAL-EMB 10-19: the token-start segment's LOCAL EMB sends tok_b[user] (qfd_tt_ctlm_dv: emb_token <= tok_b[b_rd] on
# the edge after the entry's issue edge), so it must issue only once the user's argmax result is IN the bank.  Edges from
# the AMAX emit's issue edge I (u_cal cmd register), RTL as built:
AM_CMD_PIN = 1      # I -> W5 slice cmd_q (qfd_dv_slice2 pin register; die bind tt_ctlm.cmd -> dvs_W5.cmd_wi direct,
                    #     tools/qwen_split/dv_case.W5_PEERS) = e, the am_root_window reference edge
ST_REG = 1          # W5 scalar tok_v register -> qfd_dv_slice2 st register (st[24] tok_v, st[23:0] tok_idx, st[27:26] user)
SS_PIN = 1          # st (= ss_wo) -> qfd_tt_ctlm_dv ss_q pin register (die bind dvs_W5.ss_wo -> tt_ctlm.ss5 direct)
BANK_WR = 1         # ss_q tok_v (r_fill) -> tok_b[u] register
# (a relay stage the die GEN inserts on cmd or ss5 adds one edge each to AM_CMD_PIN / SS_PIN and moves EMB_T with it)


def tok_slice0_edge(n=M.AM_SLICES):
    """edges after e on which W5's (slice 0's) qfd_dv_scalar2 tok_v register is set, worst case over the root position r.
    The root's last candidate merges on edge X(r) = max(own 2r + 2, slice k's 2k + 2|k - r| + 3) (mu_calendar
    am_root_window); on X the root sets tok_v (r = 0: that is W5) and tk_send; its TOK broadcast leaves dn_o on X + 1 and
    travels 2 edges a hop (neighbour pin register scd_q, then its pass register / tok_v): slice 0 sets tok_v on
    X + 2r + 1.  n = 12 -> 48 (r = 0: 47; r >= 1: 48)."""
    worst = 0
    for r in range(n):
        x = max([2 * r + 2] + [2 * k + 2 * abs(k - r) + 3 for k in range(n) if k != r])
        worst = max(worst, x if r == 0 else x + 2 * r + 1)
    return worst


RES_SSQ = AM_CMD_PIN + tok_slice0_edge() + ST_REG + SS_PIN     # 51: ctlm ss_q holds the result (bench ss5 event edge)
RES_BANK = RES_SSQ + BANK_WR                                    # 52: tok_b[u] written on I + 52
EMB_T = AM_EMIT_T + RES_BANK    # 60: EMB issue edge S + 60 -> emb_token sampled on S + 61 >= the write edge + 1
EMB_T_SMOKE = 16                # the pre-fix image (mu_tok_cases smoke segment 0): EMB before the result (stale token)
UVM, PIDX, UTAG = M.DV_UVM_STRIDE, M.DV_PIDX_STRIDE, M.DV_UTAG_LSB
LAST_STAGE = C.LAST_STAGE
CLK = 1.2e9
# leaf ROM (ot_rom_4096x72_m8): word 0 header, words 1.. entries
ROM_WORDS = 4096
LEAF_MAGIC = 0x4F50                     # "OP"
TB, UB_, SB, FB, CB = 22, 2, 6, 10, 10  # entry fields: t, user, stage, first, cnt  (+ flag FIRST)
# leaf spacing rule (qfd_sys_face_mu_dhuser OPSEG): the leaf consumes an entry on edge e and issues the ROM read of the
# next entry on that same edge (1-edge read).  The hardened leaf (PINREG 1, MU-LEAF-KIT2 2026-10-19) lands rd_out in a
# capture register on e + 1 and loads the prefetch register on e + 2, so the next entry can be consumed on e + 3 at the
# earliest (PINREG 0: e + 2): consecutive t_rom (and the frame wrap, last -> first + H) >= LEAF_MIN_GAP.  The op start
# edges do not move (the fire edge is t_rom either way).  F16 image: minimum gap 7, wrap 24,246.
LEAF_MIN_GAP = 3


# ---------------------------------------------------------------------------------------------------- image
def F(**kv):
    return C.F(**kv)


def ports_w(ar, dd, em):
    return C.ports(ar, dd, em)


def op_groups(p=None):
    """[(group name, [ops])]: every op of the layer programme; an op shorter than MIN_OP_CYC is fused with the NEXT op
    (rmsnorm1 15 -> qkv, attn_tail 2 -> rmsnorm2): a run can only open on a group"""
    p = dict(M.SOURCED, **(p or {}))
    ops = M.layer_block(p)["ops"]
    names = [o for o, _, _, _ in M.LAYER_WINDOWS]
    out, cur = [], []
    for o in names:
        cur.append(o)
        a, b = ops[o]
        if b - a >= MIN_OP_CYC:
            out.append(("+".join(cur), list(cur)))
            cur = []
    if cur:
        out[-1] = (out[-1][0] + "+" + "+".join(cur), out[-1][1] + cur)
    return out


def layer_entries(p=None):
    """decode-layer segment commands (layer-relative T, cmd), one command group per op at op start + 8, user-0 regions
    inside [0, UVM) so the per-user relocation never overlaps users"""
    p = dict(M.SOURCED, **(p or {}))
    ops = M.layer_block(p)["ops"]
    ent, k = [], 0
    for i, (op, unit, _, _) in enumerate(M.LAYER_WINDOWS):
        a = ops[op][0] + OP_ENTRY_OFS
        if unit == "me":
            ent.append((a, C.stn(0x100 + 0x40 * i, kc=C.MATVEC_KC[op]), op))
        elif unit == "su":
            ent.append((a, C.su(1 + i), op))
        elif unit == "kv":
            ent.append((a, C.loc_seg(0x10), op))
        elif unit == "coll":
            ent += [(a, ports_w(0x800 + 0x100 * k, 0xA00, 0xC00), op), (a + 4, C.xc(k, p["ar_words"]), op)]
            k += 1
    return sorted(ent)


def op_layer_image(p=None):
    """the layer segment in op-group layout: entries [(T, cmd)] (NOP = cmd 0) and per group {first, cnt, T_prev,
    T_first, T_last, a, b} (entry indices relative to the segment; layer-relative times; a, b = the group's op span)"""
    p = dict(M.SOURCED, **(p or {}))
    ops = M.layer_block(p)["ops"]
    raw = layer_entries(p)
    ent, grp, prev = [], {}, 0
    for gname, gops in op_groups(p):
        a, b = ops[gops[0]][0], ops[gops[-1]][1]
        mine = [(t, c) for t, c, o in raw if o in gops]
        if not mine:
            mine = [(a + OP_ENTRY_OFS, 0)]                     # a group without commands still opens with a NOP
        while len(ent) % 4:
            prev += 1
            ent.append((prev, 0))
        t_prev = prev if ent else 0
        if mine[0][0] - t_prev < T0_MIN or mine[0][0] < a:
            raise ScheduleError(f"group {gname}: first entry {mine[0][0]} too close to the previous entry {t_prev}")
        f = len(ent)
        ent += mine
        prev = ent[-1][0]
        if prev >= b:
            raise ScheduleError(f"group {gname}: entry {prev} outside its span [{a}, {b})")
        grp[gname] = dict(first=f, cnt=len(mine), T_prev=t_prev, T_first=mine[0][0], T_last=prev, a=a, b=b,
                          ops=gops)
    for (t0, _), (t1, _) in zip(ent, ent[1:]):
        if not 1 <= t1 - t0 <= 4095:
            raise ScheduleError(f"layer entry delta {t1 - t0}")
    return ent, grp


def segments(p=None):
    """the DV calendar image segments: 1 decode layer (op-group layout), 0 token start (emit the previous argmax, open
    the next, embedding), 2 one LM-head row chunk (amax STN), 3 boot -- the MU-ADOPT-TOK smoke image's 0 / 2 / 3"""
    lay, grp = op_layer_image(p)
    s = C.segments(p)
    s[1] = lay
    emb_t = (p or {}).get("emb_t", EMB_T)
    s[0] = [(t, c) if not _is_emb(c) else (emb_t, c) for t, c in s[0]]       # MU-OPCAL-EMB: EMB after the result
    s[0].sort()
    return s, grp


def _is_emb(c):
    return c & 1 and (c >> 112) & 15 == 14 and (c >> 1) & 7 == 1


def _is_emit(c):
    return c & 1 and (c >> 112) & 15 != 14 and (c >> 1) & 7 == 6 and (c >> 5) & 1


def check_emb_after_result(cal):
    """MU-OPCAL-EMB assertion: every user's LOCAL EMB issues on or after the edge its own argmax result is written into
    tok_b[user] (emit issue edge + RES_BANK), and no other emit of the same user intervenes.  Derived from the image's
    actual token-start entries (not the constants), for every token-start unit of every user over the frame (cyclic).
    Raises ScheduleError; returns the number of token starts checked."""
    seg0 = cal["segs"][0]
    emits = [t for t, c in seg0 if _is_emit(c)]
    embs = [t for t, c in seg0 if _is_emb(c)]
    if len(emits) != 1 or len(embs) != 1:
        raise ScheduleError(f"token-start segment needs one AMAX emit and one LOCAL EMB (emits {emits}, embs {embs})")
    n = 0
    for u, seq in cal["schedule"].items():
        for name, t0, _ in seq:
            if name != "head":
                continue
            w, e = t0 + emits[0] + RES_BANK, t0 + embs[0]
            if e < w:
                raise ScheduleError(f"user {u}: LOCAL EMB at {e} precedes its argmax result in tok_b[{u}] (written on {w}: "
                                    f"emit {t0 + emits[0]} + RES_BANK {RES_BANK}) -- the EMB would send the previous token")
            n += 1
    return n


def image(segs):
    """PW / DW words + the segment descriptors (absolute entry index, count); = mu_tok_cases.image"""
    pw, dw = C.image(segs)
    desc = {s: ((dw[1 + s] >> 16) & 0xFFFF, dw[1 + s] & 0xFFFF) for s in range(4)}
    return pw, dw, desc


# ---------------------------------------------------------------------------------------------------- user words
def reloc(c, u):
    """the word qfd_dv_cmd_cal_mu (NU 4, UFOLD 1, DV strides) issues for user u; u = 0 -> the image word"""
    kind, dst = (c >> 1) & 7, (c >> 112) & 15
    if u == 0 or dst == 14:
        return c

    def put(w, lsb, wid, v):
        assert 0 <= v < (1 << wid), (lsb, wid, v)
        return (w & ~(((1 << wid) - 1) << lsb)) | (v << lsb)

    def get(w, lsb, wid):
        return (w >> lsb) & ((1 << wid) - 1)
    if kind == 4:
        for lsb in (4, 28, 54):
            c = put(c, lsb, 24, get(c, lsb, 24) + u * UVM)
    elif kind == 2:
        if (c >> 24) & 1:
            c = put(c, 26, 24, get(c, 26, 24) + u * UVM)
        c = put(c, 51, 2, u)
    elif kind == 1:
        c = put(c, 4, 9, get(c, 4, 9) + u * PIDX)
    elif kind == 0 and get(c, 4, 2) == 0:
        c = put(c, 23 + UTAG, 2, u)
    elif kind == 6:
        c = put(c, 8, 2, u)
    return c


# ---------------------------------------------------------------------------------------------------- placement units
def _cp(ent, t_ref, start=None):
    """command-plane windows of entries [(T, cmd)] relative to t_ref: cmd (go entries that leave), stn, done"""
    d = {}
    for t, c in ent:
        if c & 1:                                    # LOCAL (dst 14) entries also use the one issue register (i_col)
            d.setdefault("cp.cmd", []).append((t - t_ref, t - t_ref + 1))
        if c & 1 and (c >> 1) & 7 == 2 and (c >> 112) & 15 != 14:
            w = C.STN_LAT + C.RW * C.RW_GAP if (c >> 50) & 1 else 1
            d.setdefault("cp.stn", []).append((t - t_ref, t - t_ref + w))
    d["cp.done"] = [(ent[-1][0] - t_ref, ent[-1][0] - t_ref + 1)]
    if start is not None:
        d["cp.start"] = [(start, start + 1)]
    return d


def _merge(*ws):
    out = {}
    for w in ws:
        for r, iv in w.items():
            out.setdefault(r, []).extend(iv)
    return {r: sorted(v) for r, v in out.items()}


def _cut(w, a, b):
    """windows of a layer block that start inside [a, b), relative to a"""
    out = {}
    for r, iv in w.items():
        for x, y in iv:
            if a <= x < b:
                out.setdefault(r, []).append((x - a, y - a))
    return out


def token_units(p, segs, grp, filler, layers=36):
    """one token of one user as placement units [(name, block)], block = {windows, length, kind, ...}.
    latency user: whole layers (the face's stage starts; rigid layer segment at the layer start), head chunks, head.
    filler: op groups (a run may open on any group), head chunks, head."""
    head_cp = _cp(segs[2], 0, start=0)
    tok_cp = _merge(_cp(segs[0], 0, start=0), {"am.root": [(AM_EMIT_T, AM_EMIT_T + AM_ROOT_SPAN)]})
    lay_cp = _cp(segs[1], 0, start=0)
    names = [g for g, _ in op_groups(p)]
    out = []
    front = p.get("dv_l0_front", 0) if p.get("dv_l0_reserve") else 0
    if p.get("emb_wait") is not None and (p.get("dv_l0_front") or p.get("dv_l0_reserve")):
        raise ScheduleError("emb_wait and dv_l0_front / dv_l0_reserve both place the L0 front: choose one")
    kvr = p.get("kv_lp_rows")      # MU-KV-BOOT 10-19 (opt-in): the KV layer programme's own edges as resource kv.lp
    for i in range(layers):
        blk = M.layer_block(p, l0=(i == 0))
        extra = blk["length"] - p["layer_period"]
        wait = M.emb_wait_edges(p) if i == 0 else 0                  # opt-in (KV-CAL-C): L0 commands play after the wait
        kv0 = blk["windows"]["kvs"][0][0] if kvr else 0                # the KV stage begins kv0 before its kvs window
        if not filler:
            w = _merge(blk["windows"], _cp(segs[1], -wait, start=wait) if wait else lay_cp)
            if front and i == 0:
                w = l0_front_windows(w, front)
            if kvr:
                w = _merge(w, kv_lp_windows(kvr[i], 0, p.get("emb_wait") is not None, i == 0))
            out.append((f"L{i}", dict(windows=w, length=blk["length"], kind="layer", stage=i + 1,
                                      **({"kv_begin": 0} if kvr else {}), **({"play_ofs": wait} if wait else {}))))
            continue
        ops = blk["ops"]
        for gi, g in enumerate(names):
            gg = grp[g]
            lead = wait if gi == 0 else 0                            # the first group's unit holds the embedding wait
            a = ops[gg["ops"][0]][0] - lead
            b = blk["length"] if gi == len(names) - 1 else ops[gg["ops"][-1]][1]
            # the group's commands at their image offsets from the group's image start (an L0 qkv is longer: its
            # slack is after its commands, the next group opens later = a wait the leaf plays)
            gent = [e for e in segs[1][gg["first"]:gg["first"] + gg["cnt"]]]
            cp = _cp(gent, gg["a"] - lead, start=gg["T_prev"] - gg["a"] + lead)
            gw = _merge(_cut(blk["windows"], a, b), cp)
            if front and i == 0 and gi == 0:
                gw = l0_front_windows(gw, front)
            kb = {}
            if kvr and "kvs" in gw:                                     # rigid with this group's kvs window
                kb = dict(kv_begin=gw["kvs"][0][0] - kv0)                 # the KV stage begin, from the group start
                gw = _merge(gw, kv_lp_windows(kvr[i], kb["kv_begin"], p.get("emb_wait") is not None, i == 0))
            if p.get("emb_wait") is not None:                        # opt-in: the leaf ROM's prefetch spacing
                gw = _merge(gw, _leaf_gap(cp))
            out.append((f"L{i}.{g}", dict(windows=gw, length=b - a, kind="group",
                                          stage=i + 1, group=g, l0_extra=extra, **kb,
                                          **({"play_ofs": lead} if lead else {}),
                                          **({"l0_at": a} if (front or p.get("emb_wait") is not None) and i == 0 else {}))))
    lg = filler and p.get("emb_wait") is not None
    for n, b in M.head_blocks(p):
        if n == "head":
            out.append((n, dict(windows=_merge(b["windows"], tok_cp, _leaf_gap(tok_cp) if lg else {}),
                                length=b["length"], kind="token", stage=0)))
        else:
            out.append((n, dict(windows=_merge(b["windows"], head_cp, _leaf_gap(head_cp) if lg else {}),
                                length=b["length"], kind="chunk", stage=LAST_STAGE)))
    return out


def _leaf_gap(cp):
    """KV-CAL-C (emb_wait frames): every filler start the leaf may play holds the leaf ROM for LEAF_MIN_GAP edges (the
    as-built frames of record satisfy the spacing without it; with the matrix unit no longer over-booked, units of two
    fillers can otherwise start 1 edge apart)"""
    return {"cp.leaf": [(a, a + LEAF_MIN_GAP) for a, _ in cp["cp.start"]]}


def l0_front_windows(w, front):
    """opt-in (KV-CAL-B 12-03) "dv_l0_reserve": the L0 image plays rigid from the L0 front (playback "dv_l0_front"), so
    the L0 command-plane edges and the rmsnorm1 stream-unit window are reserved there (the other L0 windows already sit
    behind the front: the qkv window carries it)"""
    out = {r: [(a + front, b + front) if r.startswith("cp.") or (r == "su" and a < 15) else (a, b) for a, b in iv]
           for r, iv in w.items()}
    # PCC-RF4 12-25 (M.KV_CTL only): the L0 matrix window is booked over the whole front although its commands play after it
    # (KV-CAL-C note in mu_calendar); keep the part behind the front, so a filler can start where the controllers are free
    if M.KV_CTL and "me" in out:
        out["me"] = [(a + front, b) if a < front and b > a + front else (a, b) for a, b in out["me"]]
    return out


def kv_lp_windows(row, b, es=False, first=False):
    """MU-KV-BOOT 10-19: unit windows of one KV layer-programme stage that begins at b (stage_start, the 8 roots,
    stage_done = b + stage_end): qkd_static_kv_layer_programme_mu faults when two users' events share an edge"""
    offs = sorted({0, row["stage_end"]} | {row[k] for k in M.KV_LP_ROOTS[:8]})
    go = {row[k] for k in M.KV_GO_ROOTS}                 # launches: + META_HOLD_CORE (another user's go faults inside)
    return {**({M.KV_ES: [(b + row["writer_start"], b + row["expected_quiet"])]} if es else {}),
            "kv.lp": [(b + o, b + o + (M.KV_META_HOLD + 1 if o in go else 1)) for o in offs],
            # the attention programme's exclusive busy span [issue, run + 1784] on the KV programme's own frame
            "kv.att": [(b + row["attention_issue"], b + row["attention_run"] + M.KV_ATT_END + 1)],
            **({"kv.ctl": ([(b + M.KV_CTL["fetch"][0], b + M.KV_CTL["fetch"][1])] if first else []) +
                          [(b + row["ctrl_go"], b + row["ctrl_go"] + M.KV_CTL["busy"])]} if M.KV_CTL else {})}


# ---------------------------------------------------------------------------------------------------- frame compile
class CyclicRes(M.Reservations):
    """reservations of a periodic frame of H cycles.  Every window is kept at its residue mod H (plus one copy a frame
    either side) and looked up at its residue: a unit placed any number of frames later is the same unit.  (KV-BOOT
    12-03: copies of the raw start only covered [-H, 2H); a filler pushed past 2H saw an empty list, the whole-frame
    check then reported a collision for every start, or, with the same 3 copies, could miss one)"""
    def __init__(self, H):
        super().__init__()
        self.H = H

    def _norm(self, wins, t0):
        return {res: [((a + t0) % self.H, (a + t0) % self.H + (b - a)) for a, b in iv] for res, iv in wins.items()}

    def add(self, wins, t0, owner):
        n = self._norm(wins, t0)
        for k in (-1, 0, 1):
            super().add(n, k * self.H, owner)

    def remove(self, wins, t0, owner):
        n = self._norm(wins, t0)
        for k in (-1, 0, 1):
            for res, iv in n.items():
                lst = self.r[res]
                for a, b in iv:
                    lst.remove((a + k * self.H, b + k * self.H, owner))

    def collides(self, wins, t0, owner=None):
        return super().collides(self._norm(wins, t0), 0, owner)

    def earliest(self, wins, t, owner=None):
        t_in = t
        while True:
            c = self.collides(wins, t, owner)
            if c is None:
                return t
            res, A, B, h = c
            t += max(1, h[1] - A)
            if t - t_in > self.H:                  # a whole frame searched: no slot at any cycle; a time more
                return t_in + 2 * self.H           # than a frame later (never fits: the caller's frame test)


# ------------------------------------------------------------------------------------- filler initial context (0ka)
CTX_TAG = 0x4D43            # qfd_tt_ctlm_dv OPSEG: CTX[127:112]
CTX_DW = (5, 6)             # the calendar image words that carry CTX = {DW6, DW5} (reserved 0 at CTX_DW 0)


def ctx_words(ctx, mask=None, tag=CTX_TAG):
    """the boot context record of the OPSEG fillers (MU-QW-DIE 10-19, coordinator 0ka: loaded at boot through the image /
    host config plane into the ctlm per-user token / position bank, no bench-only preload).  ctx = {u: (tok, pos)} for
    fillers u = 1..NU-1; mask = the users the record loads (default: every user in ctx).  Returns (DW5, DW6):
    CTX[36(u-1) +: 36] = {tok 18, pos 18}, CTX[108 +: 3] = mask (bit u-1), CTX[111] = 0, CTX[127:112] = tag."""
    mask = set(ctx) if mask is None else set(mask)
    v = 0
    for u, (tok, pos) in ctx.items():
        if not 1 <= u < NU or not 0 <= tok < (1 << 18) or not 0 <= pos < (1 << 18):
            raise ScheduleError(f"context of user {u} out of range (filler 1..{NU - 1}, tok / pos 18 b)")
        v |= ((tok << 18) | pos) << (36 * (u - 1))
    if not mask <= set(ctx):
        raise ScheduleError(f"context mask {sorted(mask)} names a user without a record")
    v |= sum(1 << (u - 1) for u in mask) << 108
    v |= (tag & 0xFFFF) << 112
    return v & ((1 << 64) - 1), v >> 64


def with_ctx(dw, ctx, mask=None, tag=CTX_TAG):
    """the DW image with the context record in DW5 / DW6 (both must be 0 in the plain image)"""
    if any(dw[i] for i in CTX_DW):
        raise ScheduleError("DW5 / DW6 already used: the context record needs them")
    out = list(dw)
    out[CTX_DW[0]], out[CTX_DW[1]] = ctx_words(ctx, mask, tag)
    return out


def l0_q_wait(placed):
    """edges the L0 attention (q record) group of a placed filler token waits beyond rigid playback from its start"""
    (n0, t0, b0) = placed[0]
    n, t, b = next(x for x in placed if x[0].startswith("L0.") and "attention" in x[0].split(".", 1)[1])
    return (t - t0) - b["l0_at"]


def frame_clashes(sched, H):
    """independent whole-frame check: every resource's windows over all users, 3 frame copies; no two users share an
    edge, and one user's own units only on the mu_calendar.SELF_OK resources"""
    per = {}
    for u, seq in sched.items():
        for n, t0, b in seq:
            for res, iv in b["windows"].items():
                for a, bb in iv:
                    r0 = (a + t0) % H                          # the residue: t0 may lie frames beyond H
                    for kk in (-1, 0, 1):
                        per.setdefault(res, []).append((r0 + kk * H, r0 + bb - a + kk * H, u, n))
    clashes = []
    for res, lst in per.items():
        if res in M.SELF_OK:                  # kv.lp: one user's own events may share an edge (done + next start)
            pairs = M.other_user_overlaps({(a, b, u) for a, b, u, _ in lst})     # others not, nested ones included
            clashes += [(res, x + (None,), y + (None,)) for x, y in pairs]
        else:                                 # nothing may share: sorted neighbours disjoint <=> all pairs disjoint
            lst.sort()
            clashes += [(res, x, y) for x, y in zip(lst, lst[1:]) if y[0] < x[1]]
    return clashes


def compile_frame(F=16, p=None, layers=36, starts=None, filler_tokens=None):
    """periodic NU-user op-granular calendar over a frame of F latency-user tokens; ScheduleError on any collision.
    filler_tokens (KV-PROG17 10-20): at most this many whole tokens per filler a frame (None = as many as fit)"""
    p = M._need(dict(M.SOURCED, users=NU, occupancy="measured", head_chunks=8, **(p or {})))
    # the embedding request / host return / row fetch consume the NEW token: they start at the EMB edge (mu_calendar
    # head_blocks tok_ofs), so the token-start block is EMB_T longer than the pre-fix image's (single-user too)
    p.setdefault("head_tok_ofs", p.get("emb_t", EMB_T))
    P = p["layer_period"]
    segs, grp = segments(p)
    u0 = token_units(p, segs, grp, filler=False, layers=layers)
    uf = token_units(p, segs, grp, filler=True, layers=layers)
    T = sum(b["length"] for _, b in u0)
    if T != sum(b["length"] for _, b in uf) or T != M.single_user_period(p, layers):
        raise ScheduleError("placement units do not tile the single-user token")
    H = F * T
    R = CyclicRes(H)
    sched = {0: []}
    t = 0
    for _ in range(F):
        for n, b in u0:
            R.add(b["windows"], t, 0)
            sched[0].append((n, t, b))
            t += b["length"]
    Q = p.get("kv_phase_quantum", 0)                       # MU-KV-BOOT opt-in (mu_calendar.kv_frame_params)
    if Q and T % Q:
        raise ScheduleError(f"token period {T} not a multiple of the KV HBM-beat cycle {Q} (token_pad)")
    kvr = p.get("kv_lp_rows")
    # TOK-QK-MUFS 10-25: legality is periodic in the stage begin (cycle Q); per stage the legal residues, once.  A stage
    # with none cannot be placed at any cycle: refuse it (the old +1 step loop never ended -- the 833 compile ran 42 min)
    legal = {}
    if Q and kvr:
        for n, b in uf:
            if "kv_begin" in b and b["stage"] not in legal:
                r = M.kv_legal_residues(kvr[b["stage"] - 1])
                if not r:
                    raise ScheduleError(f"KV stage {b['stage']}: no phase-legal stage begin in the {Q}-edge beat cycle "
                                        f"(window {M.KV_PHASE['lo']}..{M.KV_PHASE['hi']} u, ticks {M.kv_phase_ticks()})")
                legal[b["stage"]] = r

    def next_legal(stage, c):
        """smallest c' >= c with c' mod Q a legal residue of the stage"""
        r, q = legal[stage], c % Q
        nxt = next((x for x in r if x >= q), None)
        return c + (nxt - q) if nxt is not None else c + (Q - q) + r[0]
    ntok = {0: F}
    for k in range(1, NU):
        t = starts[k - 1] if starts else round(k * P / NU)
        t_in = t
        t = R.earliest(uf[0][1]["windows"], t, k)
        if t - t_in > H:
            raise ScheduleError(f"user {k}: no slot for its first unit in the frame (F = {F})")
        s_k = t
        sched[k], ntok[k] = [], 0
        while filler_tokens is None or ntok[k] < filler_tokens:
            placed, tt = [], t
            for n, b in uf:
                tt = R.earliest(b["windows"], tt, k)
                while Q and "kv_begin" in b and not M.kv_launch_legal(kvr[b["stage"] - 1], tt + b["kv_begin"]):
                    if tt + b["length"] > s_k + H:                      # past the frame: the token cannot fit
                        break
                    tt = next_legal(b["stage"], tt + b["kv_begin"]) - b["kv_begin"]   # MU-KV-BOOT: every launch of
                    tt = R.earliest(b["windows"], tt, k)                # the KV stage on a legal HBM-beat phase
                if tt + b["length"] > s_k + H:
                    break
                R.add(b["windows"], tt, k)
                placed.append((n, tt, b))
                tt += b["length"]
            else:
                w = l0_q_wait(placed) if p.get("dv_l0_reserve") or p.get("emb_wait") is not None else 0
                if w:                       # opt-ins (KV-CAL-B / C): L0 up to the q group is rigid from the token start (the
                    for n, t0, b in placed:  # compute die cannot start it before the embedding of that KV stage lands)
                        R.remove(b["windows"], t0, k)
                    t = max(t + w, R.earliest(uf[0][1]["windows"], t + w, k))
                    if ntok[k] == 0:
                        s_k = t
                    if t - t_in > 2 * H:
                        break
                    continue
                sched[k] += placed
                ntok[k] += 1
                t = tt
                continue
            for n, t0, b in placed:                                    # roll back the partial token
                R.remove(b["windows"], t0, k)
            break
        if ntok[k] == 0:
            raise ScheduleError(f"user {k}: no whole token fits the frame (F = {F})")
    clashes = frame_clashes(sched, H)
    if clashes:
        raise ScheduleError(f"frame collision: {clashes[:3]}")
    ref = [(n, i * T + sum(b["length"] for _, b in u0[:j]))
           for i in range(F) for j, (n, b) in enumerate(u0)]
    if [(n, t0) for n, t0, _ in sched[0]] != ref:
        raise ScheduleError("latency user timeline differs from the single-user timeline")
    cal = dict(schema="opentallas.qwen.mu_opcal.v1", frame_tokens=F, layers=layers, H=H, T=T, inputs=p, segs=segs, grp=grp,
               schedule=sched, tokens_per_frame=ntok,
               users=[dict(user=u, tokens_per_frame=ntok[u], tok_s=ntok[u] * CLK / H,
                           first_start=sched[u][0][1]) for u in range(NU)])
    cal["aggregate_tok_s"] = sum(x["tok_s"] for x in cal["users"])
    check_root_merge(cal)
    if p.get("check_emb", True):
        cal["emb_checked"] = check_emb_after_result(cal)
    if p.get("emb_wait") is not None:
        cal["leaf_anchor"] = M.emb_wait_edges(p)          # the leaf's time 0 = the latency user's L0 stage start
        cal["emb_wait_checked"] = check_emb_wait(cal)
        leaf_list(cal)                                    # the frame must be playable by the leaf (gap, fields, ROM)
    elif p.get("dv_l0_front"):                            # opt-in (KV-CAL-B), KV-CAL2-H 12-03: the face starts the latency
        cal["leaf_anchor"] = int(p["dv_l0_front"])        # user's L0 at the front and the RTL leaf anchors its frame
        leaf_list(cal)                                    # counter on that h_start: ROM times are relative to it
    return cal


def check_emb_wait(cal):
    """KV-CAL-C (opt-in emb_wait): independent of the reservations, from the playback itself: (a) every command a user
    fires is on one of that user's reserved cp.cmd edges; (b) no user fires a command inside its own embedding wait;
    (c) the embedding path holds of different token starts are disjoint over the cyclic frame.  Raises ScheduleError;
    returns dict(fires, waits)."""
    H, W = cal["H"], M.emb_wait_edges(cal["inputs"])
    reserved, waits, holds = set(), {}, []
    for u, seq in cal["schedule"].items():
        for n, t0, b in seq:
            for a, _ in b["windows"].get("cp.cmd", []):
                reserved.add(((t0 + a) % H, u))
            for a, bb in b["windows"].get(M.EMB_ROW, []):
                waits.setdefault(u, []).append((t0 + a) % H)
                holds.append(((t0 + a) % H, bb - a, u))
    holds.sort()
    for (a, n, u), (b, _, v) in zip(holds, holds[1:] + [(holds[0][0] + H, 0, holds[0][2])]):
        if b < a + n:
            raise ScheduleError(f"two embedding fetches overlap: user {u} from {a} for {n}, user {v} from {b}")
    for u, seq in cal["schedule"].items():
        t_l0 = None
        for n, t0, b in seq:
            if "l0_at" in b and b.get("group", "").startswith("rmsnorm1"):
                t_l0 = t0
            elif "l0_at" in b and "attention" in b.get("group", "") and t0 - t_l0 != b["l0_at"]:
                raise ScheduleError(f"user {u}: layer-0 q group at {t0} is not rigid from the token start {t_l0} (the KV "
                                    "die lands the embedding and expects the q record at fixed edges of its stage 1)")
    fires = playback(cal)["fires"]
    for t, u, _ in fires:
        if (t % H, u) not in reserved:
            raise ScheduleError(f"user {u}: command at {t % H} is not on a reserved cp.cmd edge")
        if any((t - s) % H < W for s in waits.get(u, [])):
            raise ScheduleError(f"user {u}: command at {t % H} inside its own embedding wait")
    return dict(fires=len(fires), waits=len(holds))


def check_root_merge(cal):
    """coordinator item 2, compiler side: the argmax root merges ONE user's candidates at a time.  Every LM-head emit
    (token-start segment, T = AM_EMIT_T) opens [emit, emit + AM_ROOT_SPAN) at the root; two users' spans must not
    overlap (cyclically over the frame).  Raises ScheduleError (independent of the am.root reservation)."""
    H = cal["H"]
    sp = sorted(((t0 + AM_EMIT_T) % H, u) for u, seq in cal["schedule"].items() for n, t0, _ in seq if n == "head")
    for (a, u), (b, v) in zip(sp, sp[1:] + [(sp[0][0] + H, sp[0][1])]):
        if b < a + AM_ROOT_SPAN and u != v:
            raise ScheduleError(f"argmax root merge mixes users {u} and {v}: emits at {a} and {b} (span {AM_ROOT_SPAN})")
    return len(sp)


# ---------------------------------------------------------------------------------------------------- playback
def playback(cal):
    """segment starts and command fires of the frame (times in [0, H) mod H for fillers; user 0 from its unit starts):
    starts = [(S, user, stage, first_abs, cnt, src)] (src 'face' = the latency user's stage start, 'leaf' = a leaf
    entry, with flag FIRST on a filler's first run of the frame); fires = [(t, user, word)] (go entries leaving cmd)"""
    segs, grp, H = cal["segs"], cal["grp"], cal["H"]
    pw, dw, desc = image(segs)
    names = [g for g, _ in op_groups(cal["inputs"])]
    starts, fires = [], []
    # opt-in (KV-CAL-B 12-03) "dv_l0_front": the compute die's L0 begins this many edges after the token's L0 block (the
    # embedding window: the pair link calendar's layers[0].start; the face starts stage 1 there).  The L0 image is rigid
    # from that origin, for every user; the reservations are not moved (check with mu_qc_cal.check_unit_windows).
    front = cal["inputs"].get("dv_l0_front", 0)

    def play(S, u, seg_ent, T_prev):
        for t, c in seg_ent:
            if c & 1 and (c >> 112) & 15 != 14:
                fires.append((S + t - T_prev, u, reloc(c, u)))
    for u, seq in cal["schedule"].items():
        run = None                                           # an open filler run: [S, stage, gi_first, gi_last]
        first_unit = True

        def close():
            nonlocal run
            if run:
                S, stg, g0, g1, fl = run[:5]
                f = desc[1][0] + grp[names[g0]]["first"]
                e = desc[1][0] + grp[names[g1]]["first"] + grp[names[g1]]["cnt"]
                starts.append((S, u, stg, f, e - f, "leaf", fl))
                play(S, u, segs[1][f - desc[1][0]:e - desc[1][0]], grp[names[g0]]["T_prev"])
            run = None
        prev_end = None
        for n, t0, b in seq:
            if b["kind"] == "group":
                gi = names.index(b["group"])
                g = grp[b["group"]]
                late = front if b["stage"] == 1 and gi == 0 else 0
                anchor = t0 + late - g["a"]                       # image origin this group needs
                if run and run[1] == b["stage"] and gi == run[3] + 1 and t0 == prev_end and (not front or anchor == run[5]):
                    run[3] = gi                                  # no wait: the run keeps playing
                else:
                    close()
                    run = [t0 + g["T_prev"] - g["a"] + b.get("play_ofs", 0) + late, b["stage"], gi, gi, first_unit, anchor]
                    first_unit = False
                prev_end = t0 + b["length"]
                continue
            close()
            seg = {"layer": 1, "chunk": 2, "token": 0}[b["kind"]]
            f, cnt = desc[seg]
            src = "face" if u == 0 else "leaf"
            S = t0 + b.get("play_ofs", 0) + (front if b["kind"] == "layer" and b["stage"] == 1 else 0)   # opt-ins
            starts.append((S, u, b["stage"], f, cnt, src, first_unit and u != 0))
            first_unit = False
            play(S, u, segs[seg], 0)
            prev_end = t0 + b["length"]
        close()
    starts.sort()
    fires.sort()
    return dict(starts=starts, fires=fires, pw=pw, dw=dw, desc=desc)


def leaf_list(cal, pb=None):
    """the leaf ROM entries (filler starts), sorted by t_rom = (S - 1) mod H: the leaf consumes an entry on the edge its
    frame counter equals t_rom and presents the start (registered) on the next edge = S"""
    pb = pb or playback(cal)
    H, A = cal["H"], cal.get("leaf_anchor", 0)              # A: opt-in emb_wait, calendar time of the leaf's anchor
    L = sorted(((S - A - 1) % H, u, stg, f, cnt, fl) for S, u, stg, f, cnt, src, fl in pb["starts"] if src == "leaf")
    ts = [x[0] for x in L]
    if len(set(ts)) != len(ts):
        raise ScheduleError("two leaf starts on one edge")
    gaps = [b - a for a, b in zip(ts, ts[1:])] + ([ts[0] + H - ts[-1]] if ts else [])
    if ts and min(gaps) < LEAF_MIN_GAP:
        raise ScheduleError(f"leaf entries {min(gaps)} edges apart (< LEAF_MIN_GAP {LEAF_MIN_GAP}: ROM prefetch)")
    if any(f % 4 for _, _, _, f, _, _ in L):
        raise ScheduleError("a leaf range does not start on a 4-entry store row (qfd_dv_cmd_cal_mu fetch alignment)")
    if len(L) + 1 > ROM_WORDS:
        raise ScheduleError(f"{len(L)} leaf entries do not fit the {ROM_WORDS}-word ROM")
    if H >= (1 << TB):
        raise ScheduleError(f"frame {H} needs more than {TB} counter bits")
    if any(u == 0 or not 1 <= cnt < (1 << CB) or f + cnt >= (1 << FB) for _, u, _, f, cnt, _ in L):
        raise ScheduleError("leaf entry user 0 / empty / out-of-field range")
    return L


def rom_words(cal, L=None):
    """ROM word 0 = {magic 16 [71:56], H 22 [55:34], nent 12 [33:22], T 22 [21:0]}; entry word = {FIRST [71], 2'd0, cnt 10
    [68:59], first 10 [58:49], stage 6 [48:43], user 2 [42:41], t_rom 22 [40:19], 19'd0}"""
    L = L if L is not None else leaf_list(cal)
    w = [(LEAF_MAGIC << 56) | (cal["H"] << 34) | (len(L) << 22) | cal["T"]]
    for t, u, stg, f, cnt, fl in L:
        w.append((int(bool(fl)) << 71) | (cnt << 59) | (f << 49) | (stg << 43) | (u << 41) | (t << 19))
    return w


def via_map(words, rows=512, mux=8):
    """ot_rom_4096x72_m8 via mask rows (tools/mem_compiler/rom_gen.via_map): column b*mux + s = bit b of word r*mux+s"""
    out = [0] * rows
    for a, w in enumerate(words):
        r, s = divmod(a, mux)
        b = 0
        while w:
            if w & 1:
                out[r] |= 1 << (b * mux + s)
            w >>= 1
            b += 1
    return out


def viamap_hex(words):
    """the $readmemh text of ot_rom_4096x72_m8's via array (512 rows x 576 columns, one 144-digit row a line)"""
    return "".join(f"{r:0144x}\n" for r in via_map(words))


def face_stage_list(cal):
    """the latency user's stage starts of one token (the leaf's STG_SEQ alignment list): stages in order"""
    T = cal["T"]
    return [b["stage"] for n, t0, b in cal["schedule"][0] if t0 < T]


def dhobs_lists(cal):
    """MU-DQ-DHUSER 10-19 (COORD 0kg: no strap on qfd_tt_ctlm_dv.dh_user): the compiled lists of the die-level observer
    qfd_sys_face_mu_dhobs (= qfd_sys_face_mu_dhuser NU 4, OPSEG 0 on the face's seq_dh).  Under OPSEG the face's T calendar
    carries the latency user's stage starts only, so every one of its h_starts is user 0: USER_SEQ = 0 (all entries),
    STG_SEQ = face_stage_list (the alignment list the stage check runs against), RES_SEQ = the token block (stage 0: the
    previous token's argmax result is captured there).  -> dict(NS, USER_SEQ, STG_SEQ, RES_SEQ) as integers."""
    T = cal["T"]
    blocks = [(b["stage"], b["kind"]) for n, t0, b in cal["schedule"][0] if t0 < T]   # schedule[0] = user 0 only
    if not 1 <= len(blocks) <= 64:
        raise ScheduleError(f"{len(blocks)} face stage starts a token (the observer holds 1..64)")
    if blocks[0][0] != 1:
        raise ScheduleError("the token period does not begin with the L0 (stage 1) start (the observer's k anchors there)")
    stg = sum(s << (6 * k) for k, (s, _) in enumerate(blocks))
    res = sum(1 << k for k, (_, kind) in enumerate(blocks) if kind == "token")
    if bin(res).count("1") != 1:
        raise ScheduleError("expected exactly one token (RESULT) block a token period")
    return dict(NS=len(blocks), USER_SEQ=0, STG_SEQ=stg, RES_SEQ=res)


def receipt(cal, pb=None):
    pb = pb or playback(cal)
    L = leaf_list(cal, pb)
    per = {u: sum(1 for x in pb["starts"] if x[1] == u) for u in range(NU)}
    return dict(schema=cal["schema"], frame_tokens=cal["frame_tokens"], layers=cal["layers"], H=cal["H"], T=cal["T"],
                aggregate_tok_s=cal["aggregate_tok_s"], users=cal["users"], leaf_entries=len(L),
                starts_per_frame=per, fires_per_frame=len(pb["fires"]), op_groups=op_groups(cal["inputs"]),
                group_layout={g: {k: v for k, v in x.items() if k != "ops"} for g, x in cal["grp"].items()},
                descriptors={str(k): v for k, v in pb["desc"].items()},
                am_root=dict(span=AM_ROOT_SPAN, emits_per_frame=check_root_merge(cal)),
                emb=dict(EMB_T=EMB_T, AM_EMIT_T=AM_EMIT_T, RES_SSQ=RES_SSQ, RES_BANK=RES_BANK,
                         tok_slice0_edge=tok_slice0_edge(), head_tok_ofs=cal["inputs"].get("head_tok_ofs", 0),
                         token_starts_checked=check_emb_after_result(cal),
                         path="AMAX issue I -> W5 cmd_q +1 -> root merge + TOK to W5 tok_v +48 -> st +1 -> ctlm ss_q +1 "
                              "-> tok_b +1 = I + 52; EMB issue >= S + 8 + 52 (emb_token sampled on issue + 1)"),
                rules=dict(T0_MIN=T0_MIN, MIN_OP_CYC=MIN_OP_CYC, OP_ENTRY_OFS=OP_ENTRY_OFS, LEAF_MIN_GAP=LEAF_MIN_GAP))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--frames", type=int, nargs="+", default=[16])
    ap.add_argument("--layers", type=int, default=36)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    for F in a.frames:
        cal = compile_frame(F, layers=a.layers)
        r = receipt(cal)
        print(F, round(r["aggregate_tok_s"], 1), [(u["user"], u["tokens_per_frame"], round(u["tok_s"], 1))
                                                  for u in r["users"]], "leaf", r["leaf_entries"], r["starts_per_frame"])
        if a.out:
            a.out.mkdir(parents=True, exist_ok=True)
            (a.out / f"receipt_F{F}{'' if a.layers == 36 else f'_L{a.layers}'}.json").write_text(json.dumps(r, indent=1) + "\n")


if __name__ == "__main__":
    main()
