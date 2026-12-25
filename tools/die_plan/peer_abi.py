#!/usr/bin/env python3
"""peer_abi: cross-die interface ABI guard ([P-PEER-ABI], R3-PEERABI 11-27).

Every cross-die interface pair of the live plans must agree on the interface ABI of its two ends.  A die is built and signed
alone, so nothing else notices that one end changed (or never changed) its wrapper: KV sys_c once kept OBS1_COMPAT=0 while the live
QC C9 d2d master emits STATUS-v1 (qfd_d2d_static_ovl_sf7_obs1); the KV status receiver then faults on the first status frame
(rx_sf legacy validator: bad_extension = |d[511:156]).  Neither die's PRE/G0/bind sees it.

Pair table (declared by the rack connection tables results/arch/release_rack_1021/connections_*.csv, ABI by the bound RTL):

  QC-KV:status    QC u_d2d_rom (qfd_d2d_static_*) status TX codec  ->  KV u_d2d_kv (qkd_d2d_static_*) status RX accept set
                  tx 'v1' needs the RX to accept v1: OBS1_COMPAT=1 (or an *_obs1 receiver).  tx 'legacy' is accepted by all.
                  The status flows QC -> KV (rx_sf lives in the KV end), so the KV end is the one that changes.
  S81-HEAD:link   ot_pdie_serdes header (parameters + port widths), ot_s81_kp4_common / enc / dec contract text: the KP4
                  RS(544,514) codeword + 512-b beat + pma lane widths both dies' serdes link masters must share.
  QC-KV:lanelat   (P-PEER-LAT 11-27) the KV-side D2D latencies the QC die assumes.  The QC-KV link is a STATIC calendar
                  (ot_qwen_d2d_static_end*: no valid/ready/credit; a TX capture fires TXD[p] edges after its slot and any
                  tx_valid off that edge is end_fault 'stray'; an RX flit off its compiled rx_expect edge is new_fault), so
                  the only sizing is the compiled QC+KV PAIR IMAGE the QC die binds (qfd_sysface_cseq_single `include
                  d2d_cal_image_qc_pair.svh): D2D_TXDP_K (per KV TX port capture latency) and the KV half of its die stages
                  (KS_RXV,KS_RXP,KS_TXS,KS_TXK,KS_TXB,SK_TXV,SK_TXP).  The QC C RX image places every K arrival at
                  send + TXDP_K[p] - 1 + txl + phy, the WITNESS slots move with HOST_REC_RT, the CONTEXT slot assumes
                  RESULT reaches the KV HOST HOST_REC_RT edges after the d2d RX (d2d_link_calendar.context_slot).
                  The KV half is the LANDED depth of the d2d_kv <-> core legs (regen_constants kv_seam / kv_host_rec_rt /
                  kv_emb_rt laws): from the KV bind's bus_groups.json, or PREDICTED for a plan without a bind from the
                  candidate plan's latency.lanes cycles + a reference bind's as-built table (landing law: every member of
                  a (sink, source-partition, source-leaf) landing set lands at asb + max(bound - asb) of the set's
                  non-reset members).  A lane that is not itself a leg member still moves a leg when it shares the
                  leg's landing set and its bound - asb exceeds the set's max: reported per lane as headroom.
                  Per leg: KV == image MATCH; KV > image MISMATCH (exceeds the QC-held sizing: recompile the pair image
                  and rebind BOTH dies); KV < image SLACK (non-blocking: KV pads the leg, the KV bind's
                  regen_kv_2350.txdp check enforces equality).  RESULT->HOST is a budget (<= HOST_REC_RT).  An image
                  without the parameter, or a KV end without a landing table, is UNKNOWN (never PASS).

Descriptors are read from a die's BOUND RTL (kit_rtl.bind_out/rtl, else <tree>/physical/die_plan/<die>/bind_of_record/rtl) and
tree (rtl/dsrom_sys/s81_link).  A pair is MATCH, MISMATCH (blocks), or UNKNOWN (an end's files unreadable on this host:
recorded, never blocks, because the guard must not stop a cut over a host it cannot read).

    peer_abi.py census --kv TREE[:BIND_OUT] --qc TREE[:BIND_OUT] --s81 ... --head ... [--kv-plan P] [--kv-ref-bind B]
                       [--lanes L344,L347] [--json]
    peer_abi.py gate --die DIE --tree T [--bind-out B] [--plan P] [--kv-ref-bind B] --peer DIE=TREE[:BIND_OUT] ...
                                                                                       (exit 1 on MISMATCH)
"""
import argparse
import gzip
import hashlib
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SCHEMA_ID = "opentallas.peer_abi.v1"
DIE_ROLE = {"qwen_compute": "qc", "qwen_kvsys": "kv", "s81": "s81", "s81_head": "head"}
ROLE_DIE = {v: k for k, v in DIE_ROLE.items()}
LINK_DIR = "rtl/dsrom_sys/s81_link"
INST = {"qc": ("qfd_d2d_static", "u_d2d_rom"), "kv": ("qkd_d2d_static", "u_d2d_kv")}
# an instance that leaves OBS1_COMPAT out takes the default of the module declaration in the tree being judged (KV-SYSC 12-03:
# the KV masters default to 1 on main; older trees declare 0).  Unreadable declaration -> 0.
OBS1_COMPAT_DEFAULT = 0
D2D_DIR = "rtl/qwen_sys/d2d_static_20261015"


# ----------------------------------------------------------------------------------------------- parsing
def _match_paren(text, i):
    """index of the ')' that closes the '(' at text[i]"""
    depth = 0
    for j in range(i, len(text)):
        c = text[j]
        if c == "(":
            depth += 1
        elif c == ")":
            depth -= 1
            if depth == 0:
                return j
    return -1


def _named_params(body):
    """'.A(1), .B(32'h3)' -> {'A': '1', 'B': "32'h3"} (top-level named parameters only)"""
    out, i = {}, 0
    while True:
        m = re.compile(r"\.\s*([A-Za-z_]\w*)\s*\(").search(body, i)
        if not m:
            return out
        j = _match_paren(body, m.end() - 1)
        if j < 0:
            return out
        out[m.group(1)] = " ".join(body[m.end():j].split())
        i = j + 1


def find_instances(text, module_prefix, inst_name):
    """-> [{module, inst, params}] for every `module_prefix*  #( .. ) inst_name (` in text"""
    res = []
    for m in re.finditer(r"\b(%s\w*)\s*#\s*\(" % re.escape(module_prefix), text):
        j = _match_paren(text, m.end() - 1)
        if j < 0:
            continue
        t = re.match(r"\s*(\\?[\w.\[\]\\$]+)\s*\(", text[j + 1:])
        if t and t.group(1) == inst_name:
            res.append({"module": m.group(1), "inst": inst_name, "params": _named_params(text[m.end():j])})
    # a parameterless instance `module inst (` is the all-defaults instance
    for m in re.finditer(r"\b(%s\w*)\s+(%s)\s*\(" % (re.escape(module_prefix), re.escape(inst_name)), text):
        res.append({"module": m.group(1), "inst": inst_name, "params": {}})
    return res


def _int(v, default=None):
    if v is None:
        return default
    m = re.fullmatch(r"(?:\d+'[sS]?[dD])?(\d+)", v.strip())
    if m:
        return int(m.group(1))
    m = re.fullmatch(r"\d+'[hH]([0-9a-fA-F_]+)", v.strip())
    return int(m.group(1).replace("_", ""), 16) if m else None


def _rtl_dirs(tree, bind_out, die):
    ds = []
    if bind_out:
        ds.append(Path(bind_out) / "rtl")
    if tree:
        ds.append(Path(tree) / "physical" / "die_plan" / die / "bind_of_record" / "rtl")
    return [d for d in ds if d.is_dir()]


def _d2d_instance(role, tree, bind_out):
    prefix, inst = INST[role]
    dirs = _rtl_dirs(tree, bind_out, ROLE_DIE[role])
    if not dirs:
        return None, "no bound rtl dir (bind_out/rtl or bind_of_record/rtl) readable"
    for d in dirs:
        for f in sorted(d.glob("*.sv")):
            try:
                text = f.read_text(errors="replace")
            except OSError:
                continue
            if inst not in text:
                continue
            found = find_instances(text, prefix, inst)
            if found:
                return dict(found[0], file=f.name, rtl_dir=str(d)), ""
    return None, f"no {prefix}* instance {inst} in {[str(d) for d in dirs]}"


def module_default(tree, module, param):
    """integer default of `param` in the `module` declaration under the tree's d2d sources, else None"""
    for f in sorted(Path(tree or "/nonexistent", D2D_DIR).glob("*.sv")):
        m = re.search(r"\bmodule\s+%s\b" % re.escape(module), f.read_text(errors="replace"))
        if not m:
            continue
        head = f.read_text(errors="replace")[m.end():]
        head = re.sub(r"//[^\n]*", "", head)
        head = head[:head.find(");")]
        d = re.search(r"\b%s\s*=\s*(\d+)\b" % re.escape(param), head)
        return int(d.group(1)) if d else None
    return None


# ----------------------------------------------------------------------------------------------- descriptors
def describe_status_end(role, tree, bind_out):
    """QC: status TX codec of u_d2d_rom.  KV: status RX accept set of u_d2d_kv."""
    inst, why = _d2d_instance(role, tree, bind_out)
    if inst is None:
        return {"role": role, "known": False, "why": why}
    mod, params = inst["module"], inst["params"]
    d = {"role": role, "known": True, "module": mod, "file": inst["file"], "params": params}
    if role == "qc":
        d["status_tx"] = "v1" if mod.endswith("_obs1") else "legacy"
    else:
        c = _int(params.get("OBS1_COMPAT"))
        if c is None and "OBS1_COMPAT" not in params:
            c = module_default(tree, mod, "OBS1_COMPAT")
        c = OBS1_COMPAT_DEFAULT if c is None else c
        d["OBS1_COMPAT"] = c
        d["status_rx_accepts"] = ["legacy", "v1"] if (c or mod.endswith("_obs1")) else ["legacy"]
    return d


def _module_header(text, module):
    m = re.search(r"\bmodule\s+%s\b" % re.escape(module), text)
    if not m:
        return None
    i = m.end()
    # header = parameter list + port list up to the first ');'
    j = text.find(");", i)
    return " ".join(re.sub(r"//[^\n]*", "", text[m.start():j + 2]).split()) if j > 0 else None


def describe_link(role, tree):
    """S81 / HEAD serdes + KP4 wire contract from the tree's s81_link sources"""
    d = Path(tree or "/nonexistent") / LINK_DIR
    if not (d / "ot_pdie_serdes.sv").is_file():
        return {"role": role, "known": False, "why": f"{d}/ot_pdie_serdes.sv not readable"}
    out = {"role": role, "known": True, "link_dir": str(d)}
    for f, mods in (("ot_pdie_serdes.sv", ["ot_pdie_serdes"]), ("ot_s81_kp4_enc.sv", ["ot_s81_kp4_enc"]),
                    ("ot_s81_kp4_dec.sv", ["ot_s81_kp4_dec"])):
        p = d / f
        text = p.read_text(errors="replace") if p.is_file() else ""
        for mod in mods:
            h = _module_header(text, mod)
            out["hdr_" + mod] = hashlib.sha256(h.encode()).hexdigest()[:12] if h else None
            if mod == "ot_pdie_serdes":
                out["serdes_header"] = h
    p = d / "ot_s81_kp4_common.sv"
    out["kp4_common"] = hashlib.sha256(p.read_bytes()).hexdigest()[:12] if p.is_file() else None
    return out


# ----------------------------------------------------------------------------------------------- lane latency (P-PEER-LAT)
D2D_SRC_DIR = "rtl/qwen_sys/d2d_static_20261015"
PAIR_IMAGE = "d2d_cal_image_qc_pair.svh"            # the pair image both dies bind (KV r8 pair_image_txdp.json record)
CSEQ_GLOB = "qfd_sysface_cseq*.sv"                  # the QC calendar producer that `include`s it (rtl/qwen_split)
SEAM_NAMES = ("KS_RXV", "KS_RXP", "KS_TXS", "KS_TXK", "KS_TXB", "SK_TXV", "SK_TXP")
SEAM_ANCHOR = dict(KS_RXV=11, KS_RXP=11, KS_TXS=9, KS_TXK=9, KS_TXB=9, SK_TXV=9, SK_TXP=9)   # regen_constants KV_ANCHOR seam
KV_CODEC_LANDED = 2                                 # regen_constants KV_CODEC_LANDED (qkd_kvs_attn .LAND(1))
PINREG_K = (2, 2, 2, 2)                             # regen_constants PINREG_EXT["K"]
RST_PORT = re.compile(r"(^|_)rst_n$")               # reset pins are not aligned by the landing pads
# leg -> segments; a segment selects landing members (regen_constants B.members source / sink / port regexes) and sums
# into the leg; seam legs are anchor + (landed - asb); same_port: sink port == source port (the HOST record port itself)
LEGS = {
    "KS_RXV": [dict(source=r"^d2d_kv\.att_rx_v$", sink=r"^kvs_attn$", port=r"^d2d__srx$")],
    "KS_RXP": [dict(source=r"^d2d_kv\.rx_payload$", sink=r"^kvs_attn$", port=r"^d2d__rx_payload$")],
    "KS_TXS": [dict(source=r"^d2d_kv\.att_tx_slot$", sink=r"^kvs_attn$", port=r"^d2d__att_tx_slot$")],
    "KS_TXK": [dict(source=r"^d2d_kv\.att_tx_kind$", sink=r"^kvs_attn$", port=r"^d2d__att_tx_kind$")],
    "KS_TXB": [dict(source=r"^d2d_kv\.att_tx_beat$", sink=r"^kvs_attn$", port=r"^d2d__att_tx_beat$")],
    "SK_TXV": [dict(source=r"^kvs_attn\.attn__tx_valid$", sink=r"^d2d_kv$", port=r"^att_tx_v$")],
    "SK_TXP": [dict(source=r"^kvs_attn\.attn__tx_payload$", sink=r"^d2d_kv$", port=r"^att_tx_payload$")],
    "HOST_REC_RT": [dict(source=r"^d2d_kv\.record_(send_kind|witness_slot)$", same_port=True),
                    dict(sink=r"^d2d_kv$", port=r"^record_tx(_observed_v)?$")],
    "EMB_RT": [dict(source=r"^d2d_kv\.emb_tx_slot$", sink=r"^kvs_emb$"),
               dict(sink=r"^d2d_kv$", port=r"^emb_tx_(v|payload)$")],
    "RESULT_AT_HOST": [dict(source=r"^d2d_kv\.engine_result_\w+$", sink=r"^host$")],
}
BUDGET_LEGS = ("RESULT_AT_HOST",)
LEG_LAW = {
    "HOST_REC_RT": "landed d2d_kv.record_send_kind/witness_slot -> HOST + HOST.record_tx(_observed_v) -> d2d_kv; "
                   "image: TXDP_K[1] - 2 - PR 2 (QC WITNESS slots move with it)",
    "EMB_RT": "landed d2d_kv.emb_tx_slot -> kvs_emb + kvs_emb.rowtx__emb_tx_v/payload -> d2d_kv; image: TXDP_K[2] - 1 - PR 2",
    "RESULT_AT_HOST": "landed d2d_kv.engine_result_* -> HOST <= image host_stages (= HOST_REC_RT): the QC CONTEXT slot "
                      "assumes RESULT(n) at the KV HOST by then (d2d_link_calendar.context_slot)",
}


def _txdp_ports(v):
    w = _int(v) if isinstance(v, str) else v
    return None if w is None else [(w >> (8 * p)) & 0xFF for p in range(4)]


def _find_pair_image(tree, bind_out):
    """-> (path, how): the svh the QC calendar producer includes, else the tree's committed pair image"""
    roots = [Path(bind_out) / "rtl"] if bind_out else []
    if tree:
        roots += [Path(tree) / "rtl" / "qwen_split", Path(tree) / D2D_SRC_DIR]
    names = []
    for r in roots:
        if not r.is_dir():
            continue
        for f in sorted(r.glob(CSEQ_GLOB)):
            try:
                names += re.findall(r'`include\s+"([^"]*d2d_cal_image[^"]*\.svh)"', f.read_text(errors="replace"))
            except OSError:
                pass
    for n in [Path(n).name for n in names] + [PAIR_IMAGE]:
        for r in ([Path(bind_out) / "rtl"] if bind_out else []) + ([Path(tree) / D2D_SRC_DIR] if tree else []):
            if (r / n).is_file():
                return r / n, ("included by the QC calendar producer" if names and n == Path(names[0]).name
                               else "committed pair image (no producer include found)")
    return None, f"no {PAIR_IMAGE} (or producer-included d2d_cal_image*.svh) under {[str(r) for r in roots]}"


def parse_pair_image(text):
    """D2D_TXDP_K / D2D_TXDP_C / CAL_OFS + the die stages comment -> image legs (None where the image lacks the term)"""
    out = {}
    for end in ("K", "C"):
        m = re.search(r"localparam\s+\[31:0\]\s+D2D_TXDP_%s\s*=\s*(32'h[0-9a-fA-F_]+)" % end, text)
        out["TXDP_" + end] = _txdp_ports(m.group(1)) if m else None
    m = re.search(r"D2D_CAL_OFS\s*=\s*(-?\d+)", text)
    out["CAL_OFS"] = int(m.group(1)) if m else None
    st = {}
    m = re.search(r"die stages \{([^}]*)\}", text)
    if m:
        st = {k: int(v) for k, v in re.findall(r"'(\w+)'\s*:\s*(-?\d+)", m.group(1))}
    out["die_stages"] = st or None
    legs = {n: st.get(n) for n in SEAM_NAMES}
    k = out["TXDP_K"]
    legs["HOST_REC_RT"] = k[1] - 2 - PINREG_K[1] if k else None
    legs["EMB_RT"] = k[2] - 1 - PINREG_K[2] if k else None
    legs["RESULT_AT_HOST"] = legs["HOST_REC_RT"]
    out["legs"] = legs
    if k and st.get("KS_TXS") is not None and st.get("SK_TXP") is not None:
        out["k0_consistent"] = k[0] == st["KS_TXS"] + KV_CODEC_LANDED + st["SK_TXP"] + PINREG_K[0]
    return out


def describe_lanelat_qc(tree, bind_out):
    p, how = _find_pair_image(tree, bind_out)
    if p is None:
        return {"known": False, "why": how}
    d = parse_pair_image(p.read_text(errors="replace"))
    if d["TXDP_K"] is None:
        return {"known": False, "why": f"{p}: no D2D_TXDP_K localparam"}
    d.update(known=True, image=str(p), image_sha=hashlib.sha256(p.read_bytes()).hexdigest()[:12], how=how)
    return d


def _read_json(p):
    p = Path(p)
    if p.suffix == ".gz":
        with gzip.open(p, "rt") as f:
            return json.load(f)
    return json.loads(p.read_text())


def _bus_groups_file(d):
    for f in ("bus_groups.json", "bus_groups.json.gz"):
        if d and (Path(d) / f).is_file():
            return Path(d) / f
    return None


def plan_lane_cycles(plan):
    """plan_of_record JSON (path or dict) -> {lane: latency.lanes cycles}"""
    p = _read_json(plan) if not isinstance(plan, dict) else plan
    lanes = ((p.get("latency") or {}).get("lanes")) or {}
    return {k: int(v["cycles"]) for k, v in lanes.items() if isinstance(v, dict) and "cycles" in v}


def landing_members(bg, cycles=None):
    """bus_groups.json -> flat landing members.  cycles {lane: bound} re-predicts bound / landed by the landing law
    (validated 142/142 d2d members on the D 1126152300 and core7b 1127141138 binds): per (sink, src_part, source leaf)
    landing set, landed = max(bound, asb + max over the set's non-reset members of (bound - asb))."""
    out = []
    for g in bg.get("landing", []):
        ms = [dict(m) for m in g.get("members", [])]
        if cycles is not None:
            for m in ms:
                if m.get("lane") in cycles:
                    m["bound_stages"] = cycles[m["lane"]]
            sets = defaultdict(list)
            for m in ms:
                sets[m["source"].split(".")[0]].append(m)
            for mm in sets.values():
                cand = [m for m in mm if not RST_PORT.search(m["sink_port"])] or mm
                t = max(m["bound_stages"] - m["asbuilt_stages"] for m in cand)
                for m in mm:
                    m["landed_stages"] = max(m["bound_stages"], m["asbuilt_stages"] + t)
        for m in ms:
            out.append(dict(source=m["source"], sink=g["sink"], src_part=g.get("src_part"), port=m["sink_port"],
                            asb=m["asbuilt_stages"], bound=m["bound_stages"],
                            landed=m.get("landed_stages", m["bound_stages"]), lane=m.get("lane"),
                            set=(g["sink"], g.get("src_part"), m["source"].split(".")[0])))
    return out


def _select(members, seg):
    rs, rk, rp = (re.compile(seg[k]) if seg.get(k) else None for k in ("source", "sink", "port"))
    out = []
    for m in members:
        if (rs and not rs.search(m["source"])) or (rk and not rk.search(m["sink"])) or (rp and not rp.search(m["port"])):
            continue
        if seg.get("same_port") and m["port"] != m["source"].split(".", 1)[1]:
            continue
        out.append(m)
    return out


def kv_legs(members):
    """landing members -> {leg: {value, ages, lanes, sets, why}} by the regen_constants laws (one age per bundle)"""
    legs = {}
    for leg, segs in LEGS.items():
        val, ages, lanes, sets, why = 0, [], set(), set(), None
        for seg in segs:
            ms = _select(members, seg)
            if not ms:
                val, why = None, f"no landing member for {seg}"
                break
            lanes |= {m["lane"] for m in ms}
            sets |= {m["set"] for m in ms}
            if leg in SEAM_NAMES:
                a = sorted({SEAM_ANCHOR[leg] + m["landed"] - m["asb"] for m in ms})
            else:
                a = sorted({m["landed"] for m in ms})
            ages.append(a)
            if len(a) > 1 and leg not in BUDGET_LEGS:
                why = f"bundle lands unequal {a}: the slot and its record must share one age"
            val += max(a)
        legs[leg] = dict(value=val, ages=ages, lanes=sorted(lanes, key=_lane_key), sets=sorted(sets, key=str), why=why)
    return legs


def _lane_key(x):
    m = re.fullmatch(r"L(\d+)", str(x))
    return (0, int(m.group(1))) if m else (1, str(x))


def describe_lanelat_kv(tree, bind_out, plan=None, ref_bind=None):
    """KV d2d leg latencies: the bind's own landing table (mode 'bound'), else the candidate plan's lane cycles through a
    reference bind's as-built table (mode 'predicted'), else unknown."""
    own = _bus_groups_file(bind_out) or (_bus_groups_file(Path(tree) / "physical/die_plan/qwen_kvsys/bind_of_record")
                                         if tree else None)
    cycles = None
    if own is not None:
        mode, src = "bound", own
    elif plan and ref_bind and _bus_groups_file(ref_bind):
        mode, src = "predicted", _bus_groups_file(ref_bind)
        try:
            cycles = plan_lane_cycles(plan)
        except (OSError, ValueError) as e:
            return {"known": False, "why": f"plan {plan} unreadable: {e}"}
        if not cycles:
            return {"known": False, "why": f"plan {plan} has no latency.lanes cycles"}
    else:
        return {"known": False, "why": "no bus_groups.json landing table (bind_out / bind_of_record) and no --plan + "
                                       "--kv-ref-bind to predict one"}
    try:
        members = landing_members(_read_json(src), cycles)
    except (OSError, ValueError, KeyError) as e:
        return {"known": False, "why": f"{src}: {type(e).__name__}: {e}"}
    legs = kv_legs(members)
    v = {n: legs[n]["value"] for n in legs}
    txdp = None
    if all(v.get(n) is not None for n in ("KS_TXS", "SK_TXP", "HOST_REC_RT", "EMB_RT")):
        txdp = [v["KS_TXS"] + KV_CODEC_LANDED + v["SK_TXP"], 2 + v["HOST_REC_RT"], 1 + v["EMB_RT"], 1]
        txdp = [x + p for x, p in zip(txdp, PINREG_K)]
    inst, _ = _d2d_instance("kv", tree, bind_out)
    bound_txdp = _txdp_ports(inst["params"].get("TXDP")) if inst and inst["params"].get("TXDP") else None
    d2d = [m for m in members if m["source"].startswith("d2d_kv.") or m["sink"] == "d2d_kv"]
    return {"known": True, "mode": mode, "landing_table": str(src), "plan": str(plan) if plan else None,
            "legs": legs, "TXDP_K_derived": txdp, "TXDP_K_bound": bound_txdp, "_members": d2d}


def lane_view(kv, legs_state, lanes=None):
    """per lane: the legs it carries (member) or shares a landing set with (aligned, + headroom = edges it may still grow
    before it moves the set's age past what the other lanes set; < 0 = it is pushing the leg), and its state; lanes None = every lane carrying a d2d_kv member"""
    members = kv["_members"]
    by_lane = defaultdict(list)
    for m in members:
        by_lane[m["lane"]].append(m)
    def t_others(key, lane):      # landing-set age set by the OTHER lanes (headroom < 0: this lane pushes the set)
        v = [m["bound"] - m["asb"] for m in members if m["set"] == key and m["lane"] != lane and not RST_PORT.search(m["port"])]
        return max(v) if v else None
    rank = {"MISMATCH": 4, "UNKNOWN": 3, "SLACK": 2, "MATCH": 1, "LOCAL": 0}
    out = {}
    for lane in (lanes or sorted(by_lane, key=_lane_key)):
        ms = by_lane.get(lane, [])
        if not ms:
            out[lane] = {"state": "UNKNOWN", "why": "no d2d_kv landing member rides this lane in the landing table"}
            continue
        member, aligned, head = [], [], []
        for leg, L in kv["legs"].items():
            if lane in L["lanes"]:
                member.append(leg)
            elif any(m["set"] in set(map(tuple, L["sets"])) for m in ms):
                aligned.append(leg)
                head += [t_others(m["set"], lane) - (m["bound"] - m["asb"]) for m in ms
                         if m["set"] in set(map(tuple, L["sets"])) and not RST_PORT.search(m["port"])
                         and t_others(m["set"], lane) is not None]
        legs = member + aligned
        st = max((legs_state.get(x, "UNKNOWN") for x in legs), key=lambda s: rank[s], default="LOCAL")
        out[lane] = {"state": st, "bound": sorted({m["bound"] for m in ms}), "landed": sorted({m["landed"] for m in ms}),
                     "member_of": member, "aligned_with": aligned, "headroom": min(head) if head else None,
                     "sinks": sorted({f"{m['sink']}.{m['port']}" for m in ms})[:6]}
    return out


def check_lanelat(qc, kv, lanes=None):
    """QC pair image legs vs KV landed legs -> (row, per-leg rows, per-lane rows)"""
    if not (qc and kv):
        return {"pair": "QC-KV:lanelat", "state": "UNKNOWN", "detail": "an end was not supplied", "fix_side": ""}
    if not (qc.get("known") and kv.get("known")):
        return {"pair": "QC-KV:lanelat", "state": "UNKNOWN", "fix_side": "",
                "detail": "; ".join(f"{n}: {d.get('why')}" for n, d in (("qc", qc), ("kv", kv)) if not d.get("known"))}
    legs, bad, unk, slack = [], [], [], []
    for leg in LEGS:
        img, L = qc["legs"].get(leg), kv["legs"][leg]
        k = L["value"]
        if img is None:
            st, why = "UNKNOWN", "the QC-held pair image carries no value for this leg"
        elif k is None:
            st, why = "UNKNOWN", L["why"] or "no KV landing member"
        elif L["why"] and leg not in BUDGET_LEGS:
            st, why = "MISMATCH", L["why"]
        elif leg in BUDGET_LEGS:
            st, why = ("MATCH", f"{k} <= {img} (slack {img - k})") if k <= img else \
                ("MISMATCH", f"{k} > image budget {img}: RESULT reaches the KV HOST after the QC CONTEXT slot assumes")
        elif k == img:
            st, why = "MATCH", "equal"
        elif k > img:
            st, why = "MISMATCH", (f"KV {k} > QC-held image {img} (+{k - img}): the KV capture misses its compiled "
                                   "edge (new_fault bit 7 / end_fault stray); recompile the pair image and rebind BOTH dies")
        else:
            st, why = "SLACK", f"KV {k} < image {img} (-{img - k}): pad the KV leg (regen_kv_2350.txdp enforces equality)"
        legs.append(dict(leg=leg, kv=k, image=img, state=st, why=why, lanes=L["lanes"], law=LEG_LAW.get(leg, "seam: "
                         "anchor + landed - as-built of the d2d_kv <-> kvs_attn bundle (QC image die stages, K half)")))
        (bad if st == "MISMATCH" else unk if st == "UNKNOWN" else slack if st == "SLACK" else []).append(leg)
    ib, kb = qc.get("TXDP_K"), kv.get("TXDP_K_bound")
    if kb is not None:
        st = "MATCH" if kb == ib else "MISMATCH"
        legs.append(dict(leg="TXDP_K_bound", kv=kb, image=ib, state=st, lanes=[],
                         why="KV u_d2d_kv TXDP parameter vs the QC-held image D2D_TXDP_K (both dies must bind one image)"))
        if st == "MISMATCH":
            bad.append("TXDP_K_bound")
    state = "MISMATCH" if bad else "UNKNOWN" if unk else "MATCH"
    lv = lane_view(kv, {r["leg"]: r["state"] for r in legs}, lanes)
    detail = (f"KV {kv['mode']} legs vs QC image {Path(qc['image']).name}@{qc['image_sha']}: "
              + ", ".join(f"{r['leg']}={r['kv']}/{r['image']}:{r['state']}" for r in legs if r["leg"] != "TXDP_K_bound")
              + (f"; TXDP_K bound {kb} image {ib}" if kb is not None else ""))
    return {"pair": "QC-KV:lanelat", "state": state, "detail": detail,
            "fix_side": ("BOTH (KV legs " + ",".join(bad) + " exceed the QC-held pair image: recompile "
                         "d2d_cal_image_qc_pair.svh from the KV bind and rebind QC + KV)") if bad else "",
            "legs": legs, "lanes": lv, "slack_legs": slack}


# ----------------------------------------------------------------------------------------------- pairs
LINK_KEYS =("hdr_ot_pdie_serdes", "hdr_ot_s81_kp4_enc", "hdr_ot_s81_kp4_dec", "kp4_common")


def check_pairs(desc, lanes=None):
    """desc = {role: descriptor}; lanes = lane ids for the lanelat per-lane view (None = every d2d lane).  -> [{pair, state, detail, fix_side}] ; state MATCH | MISMATCH | UNKNOWN"""
    rows = []
    qc, kv = desc.get("qc"), desc.get("kv")
    if not (qc and kv):
        rows.append({"pair": "QC-KV:status", "state": "UNKNOWN", "detail": "an end was not supplied", "fix_side": ""})
    elif not (qc.get("known") and kv.get("known")):
        rows.append({"pair": "QC-KV:status", "state": "UNKNOWN",
                     "detail": "; ".join(f"{d['role']}: {d.get('why')}" for d in (qc, kv) if not d.get("known")), "fix_side": ""})
    else:
        tx, acc = qc["status_tx"], kv["status_rx_accepts"]
        ok = tx in acc
        rows.append({"pair": "QC-KV:status", "state": "MATCH" if ok else "MISMATCH",
                     "detail": f"QC {qc['module']} status_tx={tx}; KV {kv['module']} OBS1_COMPAT={kv['OBS1_COMPAT']} accepts={acc}"
                               + ("" if ok else f" -> KV receiver faults on the first {tx} status frame"),
                     "fix_side": "" if ok else "KV (set OBS1_COMPAT=1 on u_d2d_kv; QC is the live STATUS-v1 producer)"})
    h, s = desc.get("head"), desc.get("s81")
    if not (h and s):
        rows.append({"pair": "S81-HEAD:link", "state": "UNKNOWN", "detail": "an end was not supplied", "fix_side": ""})
    elif not (h.get("known") and s.get("known")):
        rows.append({"pair": "S81-HEAD:link", "state": "UNKNOWN",
                     "detail": "; ".join(f"{d['role']}: {d.get('why')}" for d in (h, s) if not d.get("known")), "fix_side": ""})
    else:
        bad = [k for k in LINK_KEYS if h.get(k) != s.get(k)]
        rows.append({"pair": "S81-HEAD:link", "state": "MISMATCH" if bad else "MATCH",
                     "detail": ("differs: " + ", ".join(f"{k} head={h.get(k)} s81={s.get(k)}" for k in bad)) if bad
                     else "serdes header, KP4 enc/dec headers and kp4_common identical",
                     "fix_side": "the older-main die (re-cut from current main)" if bad else ""})
    rows.append(check_lanelat((qc or {}).get("lanelat") if qc else None, (kv or {}).get("lanelat") if kv else None,
                              lanes=lanes))
    return rows


def describe(role, tree, bind_out=None, plan=None, ref_bind=None):
    """status / link descriptor; QC and KV also carry the lanelat end (plan / ref_bind used by the KV end only)"""
    if role not in ("qc", "kv"):
        return describe_link(role, tree)
    d = describe_status_end(role, tree, bind_out)
    try:
        d["lanelat"] = (describe_lanelat_qc(tree, bind_out) if role == "qc"
                        else describe_lanelat_kv(tree, bind_out, plan, ref_bind))
    except Exception as e:           # an unreadable end is UNKNOWN, never a crash and never a pass
        d["lanelat"] = {"known": False, "why": f"lanelat descriptor failed: {type(e).__name__}: {e}"[:400]}
    return d


def _public(desc):
    """descriptors without the bulky landing members"""
    out = {}
    for r, d in desc.items():
        d = dict(d)
        if isinstance(d.get("lanelat"), dict):
            d["lanelat"] = {k: v for k, v in d["lanelat"].items() if not k.startswith("_")}
        out[r] = d
    return out


def verdict(rows):
    return "FAIL" if any(r["state"] == "MISMATCH" for r in rows) else "PASS"


def gate(die, tree, bind_out, peers, plan=None, kv_ref_bind=None, lanes=None):
    """candidate die + peer live trees {die_name: (tree, bind_out)} -> check record for publish_gate.  plan = the candidate
    plan (KV: predicts the lanelat legs through kv_ref_bind when the candidate bind has no landing table)."""
    role = DIE_ROLE.get(die)
    if role is None:
        return {"verdict": "PASS", "n": 0, "pairs": [], "why": f"die {die} has no peer ABI pair"}
    desc = {role: describe(role, tree, bind_out, plan, kv_ref_bind)}
    for pd, (pt, pb) in (peers or {}).items():
        pr = DIE_ROLE.get(pd)
        if pr and pr != role:
            desc[pr] = describe(pr, pt, pb, None, kv_ref_bind)
    mine = {"qc": ("QC-KV:status", "QC-KV:lanelat"), "kv": ("QC-KV:status", "QC-KV:lanelat"),
            "s81": ("S81-HEAD:link",), "head": ("S81-HEAD:link",)}[role]
    rows = [r for r in check_pairs(desc, lanes) if r["pair"] in mine]
    return {"verdict": verdict(rows), "n": len(rows), "pairs": rows, "descriptors": _public(desc)}


# ----------------------------------------------------------------------------------------------- cli
def _split(v):
    t, _, b = v.partition(":")
    return t, (b or None)


def _print_rows(rows):
    for r in rows:
        print(f"{r['pair']:16s} {r['state']:9s} {r['detail']}" + (f"  FIX: {r['fix_side']}" if r["fix_side"] else ""))
        for g in r.get("legs", []):
            print(f"    leg  {g['leg']:15s} kv={g['kv']} image={g['image']} {g['state']:8s} {g['why']}")
        for ln, v in (r.get("lanes") or {}).items():
            print(f"    lane {ln:7s} {v['state']:8s} bound={v.get('bound')} landed={v.get('landed')} member={v.get('member_of')} "
                  f"aligned={v.get('aligned_with')} headroom={v.get('headroom')} {v.get('why', '')}")


def main(argv=None):
    P = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = P.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("census")
    for r in ("kv", "qc", "s81", "head"):
        c.add_argument("--" + r, metavar="TREE[:BIND_OUT]")
    c.add_argument("--kv-plan", help="KV candidate plan_of_record (lanelat predicted mode)")
    c.add_argument("--json", action="store_true")
    g = sub.add_parser("gate")
    g.add_argument("--die", required=True)
    g.add_argument("--tree", required=True)
    g.add_argument("--bind-out")
    g.add_argument("--plan")
    g.add_argument("--peer", action="append", default=[], metavar="DIE=TREE[:BIND_OUT]")
    for x in (c, g):
        x.add_argument("--kv-ref-bind", help="bind out whose bus_groups.json as-built table predicts a KV plan without one")
        x.add_argument("--lanes", help="comma lane ids for the lanelat per-lane view (default: every d2d lane)")
    a = P.parse_args(argv)
    lanes = [x for x in (a.lanes or "").split(",") if x] or None
    if a.cmd == "census":
        desc = {}
        for r in ("kv", "qc", "s81", "head"):
            if getattr(a, r):
                t, b = _split(getattr(a, r))
                desc[r] = describe(r, t, b, a.kv_plan if r == "kv" else None, a.kv_ref_bind)
        rows = check_pairs(desc, lanes)
        if a.json:
            print(json.dumps({"schema": SCHEMA_ID, "pairs": rows, "descriptors": _public(desc)}, indent=1, default=list))
        else:
            _print_rows(rows)
        return 1 if verdict(rows) == "FAIL" else 0
    peers = {}
    for p in a.peer:
        d, _, v = p.partition("=")
        peers[d] = _split(v)
    rec = gate(a.die, a.tree, a.bind_out, peers, a.plan, a.kv_ref_bind, lanes)
    print(json.dumps(rec, indent=1, default=list))
    return 0 if rec["verdict"] == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
