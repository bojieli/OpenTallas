#!/usr/bin/env python3
"""CAL-AUTO 10-23: ONE automated path from a bound die top to every schedule constant the compilers and RTL need.

    regen_constants.py --die {qwen_compute,qwen_kvsys,hbm,s81} --bound BIND_DIR [--out-json F] [--out-sv F]
                       [--peer BIND_DIR] [--expect EXPECT.json] [--src-root REPO] [--write-fixture DIR]
                       [--kv-image BOOT_IMAGE_DIR]

Why: every plan or bind change shifts lane latencies (QC: 1601 of 1858 crossing buses changed vs as-built) and each
token agent re-derived calendars and schedule constants by hand (tp8 MU calendar at LS 389, xdie seam / TXDP, KV
RESPONSE_LAT / QK_ISSUE_AGE / KVN_A0, HBM leaf-split shifts, treq vs cmd).  This tool reads ONLY the bind outputs
(BIND_DIR = tools/die_plan/bind.py --out: bus_groups.json[.gz] landing members with as-built / bound / LANDED stages,
bind_latency.json[.gz] per crossing bus, param_regen.json = the RTL parameters the bind's die hook applied) and
re-derives every constant with the generator's own law, per die, into one JSON (schema opentallas.die_plan.
regen_constants.v1) + one SV package (<die>_sched_pkg).

Depth convention: D = LANDED stages of a crossing member (bound lane stages + R8 / PV landing pads), the depth the
netlist actually has; a pin not on a crossing has depth 0.  Delta = D - as-built full-path stages of the same member.

Every constant carries: value, kind (rtl = leaf parameter the bind must carry, boot = boot image / cal word,
compiler = programme / calendar input), formula, inputs (the depths it used), and, for kind rtl, a cross-check
against param_regen.json: the bind applied value must EQUAL the regenerated one, else status MISMATCH (the RTL
and the compilers would disagree -> the bind gate fails).  --expect pins hand values of record (tests).

Laws (one place; sources cited per rule):
  QC  coll: tools/qwen_split/lane_groups.collective_calendar (BINDER2 coll_regen.py, TOKh tp8 LS 389) on
            TX_j/RX_j/RS_j landed depths; MU window calendar LS = the same LS.
      treq: per hop landed(treq_i) - landed(cmd_i) (BINDER3 treq_vs_cmd.py).
      seam: d2d_link_calendar STAGE_NAMES CS_* = as-built seam stage + Delta of the record_bundles bundle members
            (one Delta per bundle, else MISMATCH); TXDP C = producer_txd_c + PINREG_EXT.
  KV  kv_param_regen_check.py (KV-P5) laws on LANDED depths: RESPONSE_LAT = 8 + D(krq) + D(krs) (one value on every
      frame), QK_ISSUE_AGE = max(34, RL + 11), RRL = RL + 7, row_latency_for_calendar = RL + 2, AP_OFS_s = asb +
      Delta(ap_s) + Delta(f_aqm), FR_OFS asb (intra hub_C), TRUNK_D/FLAG_D pv_trunk_gen, KVN_A0 = asb +
      Delta(kvn_word_valid -> seq core) - Delta(att_rx_v -> kvs_attn) (KV-P6 18:09), vport RT/DQ/cfg_fia, d2d ages,
      hroot down/ret; seam KS_*/SK_* = landed d2d_kv <-> kvs_attn depths (KV-P6-BOOT KST); TXDP K.
      pc833: every PC master's u_pc controller CORE_CLOCK (bound RTL + its sources; 1 = common833 PATH-KV-PC833, ERROR on
      a legacy / mixed die), the 833 controller timing (HBM_RL, WDONE, tRCD.. tREFI/tREFIpb) evaluated from the RTL
      CORE_CLOCK formulas and checked against the PATH-KV-PC833 reprice table (kind compiler), and --kv-image: the
      compiled boot image's own controller profile (static.json ticks / OT_KV_CONTROLLER_CORE) must equal the die's.
  HBM leaf-split shifts (tools/hbm_static/leaf_split_latency.py, bound twins detected in the bound RTL) + bank-client
      round trips (tools/hbm_die_v16/d4g_bank_latency.py RULES: param = ref + RT - ref_rt, RT_b = BANK + PIN +
      D(rq->bank) + D(bank->rr)).
  S81 frame / BF calendar inputs: per lane-class landed delta (x_*_out -> column p1..p6, BF return, LP coll lanes) =
      the calendar's LANE_LANDING_CYCLES hooks (TOKi-PRICE price_s81_plan_lat.py).
A die without a bound top yet reports status PENDING per rule, never a guessed value.
"""
import argparse
import gzip
import hashlib
import json
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve()
REPO = HERE.parents[2]
sys.path.insert(0, str(HERE.parent))
SCHEMA = "opentallas.die_plan.regen_constants.v1"


# ------------------------------------------------------------------------------------------------------------ inputs
def _load(p):
    p = Path(p)
    for q in (p, Path(str(p) + ".gz")):
        if q.exists():
            op = gzip.open if q.suffix == ".gz" else open
            with op(q, "rt") as f:
                return json.load(f)
    return None


class Bound:
    """read-only view of a bind output dir.  Records every member it hands out (for --write-fixture)."""

    def __init__(self, d):
        self.dir = Path(d)
        bg = _load(self.dir / "bus_groups.json")
        if bg is None:
            raise SystemExit(f"{d}: no bus_groups.json[.gz] (not a bind output dir)")
        self.bg_meta = {k: v for k, v in bg.items() if k not in ("landing", "replica")}
        self.landing = bg["landing"]
        bl = _load(self.dir / "bind_latency.json") or {"buses": []}
        self.buses = bl["buses"]
        self.param_regen = _load(self.dir / "param_regen.json") or {}
        self.used_m, self.used_b = set(), set()
        # members flattened once
        self.M = []
        for gi, g in enumerate(self.landing):
            for mi, m in enumerate(g["members"]):
                self.M.append((gi, mi, g, m))

    # -- members
    def members(self, source=None, sink=None, port=None):
        """landing members: dict(source, sink, port, sink_part, src_part, asb, bound, landed, lane, bits)"""
        rs = re.compile(source) if source else None
        rk = re.compile(sink) if sink else None
        rp = re.compile(port) if port else None
        out = []
        for gi, mi, g, m in self.M:
            if rk and not rk.search(g["sink"]):
                continue
            if rs and not rs.search(m["source"]):
                continue
            if rp and not rp.search(m["sink_port"]):
                continue
            self.used_m.add((gi, mi))
            out.append(dict(source=m["source"], sink=g["sink"], port=m["sink_port"], sink_part=g.get("sink_part"),
                            src_part=g.get("src_part"), asb=m["asbuilt_stages"], bound=m["bound_stages"],
                            landed=m.get("landed_stages", m["bound_stages"]), lane=m.get("lane"),
                            bits=sum(b - a + 1 for a, b in m.get("sink_bits", [[0, 0]]))))
        return out

    def one(self, what, source=None, sink=None, port=None, key="landed", default=None):
        ms = self.members(source, sink, port)
        if not ms:
            if default is not None:
                return default, []
            raise RuleError(f"{what}: no crossing member source~{source} sink~{sink} port~{port}")
        v = sorted({m[key] for m in ms})
        if len(v) != 1:
            raise RuleError(f"{what}: members land at {v} {key} stages (one depth per leg required)")
        return v[0], ms

    def bus(self, leaf, src=None, dst=None):
        out = []
        for i, b in enumerate(self.buses):
            if re.search(leaf, " ".join(b["leaves"])) and (src is None or re.match(src, b["src"])) and \
                    (dst is None or re.match(dst, b["dst"])):
                self.used_b.add(i)
                out.append(b)
        return out

    # -- the hook-applied RTL parameters
    def applied(self):
        """{(inst, param): (asbuilt str, bound value)} from param_regen.json changed[]"""
        rows = list(self.param_regen.get("derived", [])) + list(self.param_regen.get("changed", []))
        return {(c["inst"], c["param"]): (c["asbuilt"], c["bound"]) for c in rows}

    def asbuilt_param(self, inst_re, param, default=None, module=None):
        """as-built value: param_regen.json changed[].asbuilt; a bind WITHOUT a param_regen hook still carries the
        as-built values in its RTL -> read them from BIND_DIR/rtl (module regex)."""
        vals = {a for (i, p), (a, b) in self.applied().items() if p == param and re.search(inst_re, i)}
        if not vals and module and not any(c["param"] == param for c in self.param_regen.get("changed", [])) and (self.dir / "rtl").is_dir():
            vals = {v["params"][param] for v in self.rtl_insts(module).values() if param in v["params"]}
        if len(vals) > 1:
            raise RuleError(f"as-built {param} differs across {inst_re}: {sorted(vals)}")
        return next(iter(vals)) if vals else default

    def rtl_insts(self, module_re):
        """{inst: {param: value}} for instances of modules matching module_re in BIND_DIR/rtl/*.sv"""
        out = {}
        pat = re.compile(r"\b(" + module_re + r")\s*#\s*\((.*?)\)\s*(\\?[\w\[\]\.$]+)\s*\(", re.S)
        for f in sorted((self.dir / "rtl").glob("*.sv")) + sorted((self.dir / "rtl").glob("*.v")):
            t = f.read_text(errors="replace")
            for m in pat.finditer(t):
                ps = dict(re.findall(r"\.(\w+)\s*\(([^()]*)\)", m.group(2)))
                out[m.group(3)] = dict(module=m.group(1), params=ps, file=f.name)
        return out

    def leaves(self):
        """DIE-HBM-92-LCHK F3: the as-built leaf map {as-built path: dict(module, params)} -- BIND_DIR/asbuilt.json (the
        Yosys netlist the bind read; same paths as bus_groups sinks / sources), else the bound RTL `// as-built <path>`
        leaf comments (module + #() overrides).  rtl_insts() keys by the bound instance name and needs "module #(", so a
        leaf bound without #() or under a type-local name was invisible (HBM bind_d: BANK_CLIENT_RT PENDING, verdict
        PASS).  None = neither source exists."""
        if hasattr(self, "_leaves"):
            return self._leaves
        import latency_consumers as LC
        y = _load(self.dir / "asbuilt.json")
        self._leaves = None
        if y and y.get("modules"):
            self._leaves = LC.yosys_leaves(y)
        elif (self.dir / "rtl").is_dir():
            self._leaves = {}
            pat = re.compile(r"//\s*as-built\s+(\S+)\s*\n\s*(\w+)\s*(#\s*\()?")
            for f in sorted((self.dir / "rtl").glob("*.sv")) + sorted((self.dir / "rtl").glob("*.v")):
                t = f.read_text(errors="replace")
                for m in pat.finditer(t):
                    ps = {}
                    if m.group(3):
                        body = _paren(t, m.end() - 1)[0]
                        ps = {k: LC._int(v) if LC._int(v) is not None else v
                              for k, v in re.findall(r"\.(\w+)\s*\(([^()]*)\)", body)}
                    self._leaves[m.group(1)] = dict(module=m.group(2), params=ps)
        return self._leaves

    def top_sha(self):
        h = hashlib.sha256()
        for f in sorted((self.dir / "rtl").glob("*")) if (self.dir / "rtl").is_dir() else []:
            if f.is_file():
                h.update(f.name.encode())
                h.update(f.read_bytes())
        return h.hexdigest()[:16] if (self.dir / "rtl").is_dir() else None

    def write_fixture(self, out):
        """the subset of the bind this run read (members + buses + param_regen) -> a small test fixture"""
        out = Path(out)
        out.mkdir(parents=True, exist_ok=True)
        groups = defaultdict(list)
        for gi, mi in sorted(self.used_m):
            groups[gi].append(self.landing[gi]["members"][mi])
        land = [dict({k: v for k, v in self.landing[gi].items() if k != "members"}, members=ms) for gi, ms in groups.items()]
        json.dump(dict(self.bg_meta, landing=land, replica=[], fixture_of=str(self.dir)),
                  gzip.open(out / "bus_groups.json.gz", "wt"), indent=0)
        json.dump(dict(buses=[self.buses[i] for i in sorted(self.used_b)], fixture_of=str(self.dir)),
                  gzip.open(out / "bind_latency.json.gz", "wt"), indent=0)
        if self.param_regen:
            json.dump(self.param_regen, open(out / "param_regen.json", "w"), indent=0)


class RuleError(Exception):
    pass


# ----------------------------------------------------------------------------------------------------- accumulator
def _sv_int(v):
    """an SV literal (N'hX / N'bX / N'dX / 'hX, '_' allowed) or a plain decimal -> int; None if neither"""
    m = re.fullmatch(r"\s*(\d*)'([sS]?)([hHbBdDoO])([0-9a-fA-F_]+)\s*", str(v))
    if m:
        return int(m.group(4).replace("_", ""), {"h": 16, "b": 2, "d": 10, "o": 8}[m.group(3).lower()])
    try:
        return int(str(v).strip())
    except ValueError:
        return None


def _same_value(a, b):
    """bind-applied vs regenerated: equal as text, or as numbers (param_regen.json records 32'h03030471 as 50529393)"""
    if str(a) == str(b):
        return True
    x, y = _sv_int(a), _sv_int(b)
    return x is not None and x == y


class Out:
    def __init__(self, die, B):
        self.die, self.B = die, B
        self.c = {}           # name -> record
        self.notes = []

    def add(self, name, value, kind, formula, inputs=None, inst=None, param=None, group=None, note=None, status="OK"):
        r = dict(value=value, kind=kind, formula=formula, status=status)
        if inputs is not None:
            r["inputs"] = inputs
        if group:
            r["group"] = group
        if note:
            r["note"] = note
        if inst is not None:
            r["rtl"] = dict(inst=inst, param=param or name)
        self.c[name] = r
        return r

    def pending(self, name, kind, why, group=None):
        self.c[name] = dict(value=None, kind=kind, status="PENDING", formula=why, group=group)

    def error(self, name, kind, err, group=None):
        self.c[name] = dict(value=None, kind=kind, status="ERROR", formula=str(err), group=group)

    def rule(self, group, fn, *a):
        try:
            fn(self, *a)
        except RuleError as e:
            self.error(f"{group}.__rule__", "rule", e, group=group)

    def crosscheck(self):
        """kind rtl constants vs the bind-applied parameters (param_regen.json): must be equal."""
        ap = self.B.applied() if self.B else {}
        hook_vals = defaultdict(set)
        for (i, p), (a, b) in ap.items():
            hook_vals[p].add((i, str(b)))
        for n, r in self.c.items():
            rt = r.get("rtl")
            if not rt or r["status"] not in ("OK", "WARN"):
                continue
            exp = r.get("sv_literal", r["value"])
            got = [(i, b) for (i, b) in hook_vals.get(rt["param"], set()) if re.search(rt["inst"], i)]
            if not got:
                r["bind_applied"] = "not in param_regen.json (as-built value kept by the bind, or no hook)"
                continue
            bad = sorted({b for i, b in got if not _same_value(b, exp)})
            r["bind_applied"] = sorted({b for _, b in got})
            if bad:
                r["status"] = "MISMATCH"
                r["mismatch"] = f"bind applied {bad} on {len([1 for i, b in got if not _same_value(b, exp)])} inst, regen {exp}"

    def rtl_check(self, table):
        """the bound RTL itself (BIND_DIR/rtl) must carry the regenerated values: table = [(constant, module_re, param
        [, instance_re])]; every instance of the module (matching instance_re) must hold the constant's value (as
        integers), else MISMATCH.  A constant that is split per PV pair (FLAG_D_pvw_*) is checked by those rows only."""
        if not self.B or not (self.B.dir / "rtl").is_dir():
            return
        for name, mod, param, *inst_re in table:
            if f"{name}_pvw_0" in self.c:
                continue                                         # the law number; the per-pair rows carry the RTL value
            r = self.c.get(name)
            if not r or r["status"] not in ("OK", "WARN") or r["value"] is None:
                continue
            want = _int(r["sv_literal"]) if "sv_literal" in r else r["value"]   # TXDP / AP_OFS literals -> int
            if isinstance(want, list):
                continue
            insts = {i: v for i, v in self.B.rtl_insts(mod).items()
                     if param in v["params"] and (not inst_re or re.search(inst_re[0], i))}
            got = {}
            for i, v in insts.items():
                try:
                    got[f"{v['file']}:{i}"] = _int(v["params"][param])
                except ValueError:
                    got[f"{v['file']}:{i}"] = v["params"][param]
            bad = {k: v for k, v in got.items() if v != want}
            r["rtl_bound"] = dict(module=mod, param=param, instances=len(got), values=sorted({str(v) for v in got.values()}))
            if not got:
                r["rtl_bound"]["note"] = "no instance carries the parameter in BIND_DIR/rtl (RTL default / hard leaf)"
            elif bad:
                r["status"] = "MISMATCH"
                r["mismatch"] = (r.get("mismatch", "") + f" bound RTL {param}={sorted({str(v) for v in bad.values()})} on "
                                 f"{len(bad)}/{len(got)} {mod} instances, regen {want}").strip()

    def verdict(self):
        st = defaultdict(int)
        for r in self.c.values():
            st[r["status"]] += 1
        return dict(st)


def _int(s):
    s = str(s).strip().strip('"')
    m = re.fullmatch(r"(\d+)'s?([bhd])([0-9a-fA-F_xz]+)", s)
    if m:
        return int(m.group(3).replace("_", ""), dict(b=2, h=16, d=10)[m.group(2)])
    return int(s)


def _s16(x):
    x &= 0xFFFF
    return x - 0x10000 if x & 0x8000 else x


# ======================================================================================================== QC (qwen_compute)
COLL = "io_collective.u_io"
SERDES = ["io_serdes", "io_serdes_1", "io_serdes_2"]
PEER = {0: 2, 1: 1, 2: 0}
QC_ANCHOR = dict(PS=339, RU=0,
                 # as-built compute seam (MU release pair, d2d_cal_image_production.sh default; record_bundles seam_stages)
                 seam=dict(CS_TXS=2, CS_RXV=2, CS_RXP=2, CS_X3S=3, SC_TX=2, SC_X3=2))
QC_SEAM_BUNDLES = {   # stage -> [(src leaf, src port, sink leaf, sink port)]  (record_bundles.BUNDLES compute side)
    "CS_TXS": [("d2d_rom", "native_tx_slot", "native59", "tx_slot"), ("d2d_rom", "native_tx_slot_kind", "native59", "tx_slot_kind"),
               ("d2d_rom", "native_tx_slot_beat", "native59", "tx_slot_beat")],
    "CS_RXV": [("d2d_rom", "native_rx_v", "native59", "native_rx_v"), ("d2d_rom", "native_rx_slot", "native59", "rx_slot"),
               ("d2d_rom", "native_rx_slot_kind", "native59", "rx_slot_kind"),
               ("d2d_rom", "native_rx_slot_beat", "native59", "rx_slot_beat")],
    "CS_RXP": [("d2d_rom", "rx_payload", "native59", "native_rx_payload")],
    "CS_X3S": [("d2d_rom", "kv_x3_slot", "native59", "kv_x3_slot")],
    "SC_TX": [("native59", "native_tx_v", "d2d_rom", "native_tx_v"), ("native59", "native_tx_payload", "d2d_rom", "native_tx_payload")],
    "SC_X3": [("native59", "x3", "d2d_rom", "x3"), ("native59", "x3_identity", "d2d_rom", "x3_identity"),
              ("native59", "x3_generation", "d2d_rom", "x3_generation")],
}
# d2d_link_calendar.py constants (producer law)
N59_TX, N59_X3 = 2, 2
PINREG_EXT = {"C": [2, 2, 0, 2], "K": [2, 2, 2, 2]}
KV_CODEC_LANDED = 2        # qkd_kvs_attn .LAND(1) (layer_compile.kv_codec_edges, HKV-DIE 10-19)


def _txdp_word(v):
    return sum(x << (8 * p) for p, x in enumerate(v))


def _lg(src_root):
    sys.path.insert(0, str(Path(src_root) / "tools" / "qwen_split"))
    import lane_groups as LG
    return LG


def qc_coll(o, src_root):
    B = o.B
    face = lambda j: f"{re.escape(COLL)}\\.g_face\\[{2 + j}\\]\\.u_face$"
    TX = [B.one(f"TX{j}", sink=f"^{SERDES[j]}$", port=r"^(tx_flit|tx_v)$")[0] for j in range(3)]
    RX = [B.one(f"RX{j}", sink=face(j), port=r"^(phy_rx|phy_rx_valid|phy_up)$")[0] for j in range(3)]
    RS = []
    for j in range(3):
        t = B.one(f"RS{j} core->face", sink=face(j), port=r"^(tx_data|tx_valid)$")[0]
        r = B.one(f"RS{j} face->core", sink=re.escape(COLL) + r"\.u_collective$", port=rf"^sr{j}_(rec|valid)$")[0]
        if t != r:
            raise RuleError(f"RS{j}: core->face {t} vs face->core {r} (the face calendar takes one R per port)")
        RS.append(t)
    ru = [B.one("RU0", sink=re.escape(COLL) + r"\.g_face\[0\]\.u_face$", port=r"^(tx_data|tx_valid)$", default=0)[0],
          B.one("RU1", sink=re.escape(COLL) + r"\.g_face\[1\]\.u_face$", port=r"^(tx_data|tx_valid)$", default=0)[0]]
    if set(ru) != {QC_ANCHOR["RU"]}:
        raise RuleError(f"UCIe relay depths {ru} != as-built RU {QC_ANCHOR['RU']} (LU has no lane knob)")
    LX = [TX[PEER[j]] + RX[j] for j in range(3)]
    LG = _lg(src_root)
    cal = LG.collective_calendar(LX, dict(RU=QC_ANCHOR["RU"], RS0=RS[0], RS1=RS[1], RS2=RS[2], PS=QC_ANCHOR["PS"]),
                                 root=Path(src_root))
    LS = cal["LS"]
    inp = dict(TX=TX, RX=RX, RS=RS, LX=LX, PS=cal["PS"], KC=cal["KC"], KW=cal["KW"])
    g = "coll"
    o.add("COLL_LS", LS, "rtl", cal["rule"], inp, inst=re.escape(COLL) + r"\.(u_collective|g_face\[[234]\]\.u_face)$",
          param="LS", group=g)
    o.c["COLL_LS"]["rtl"]["also"] = "face L"
    o.add("MU_CAL_LS", LS, "compiler", "tp8 MU window calendar period = COLL_LS (TOKh 14:17: regenerated at LS 389)",
          dict(COLL_LS=LS), group=g)
    for j in range(3):
        f = re.escape(COLL) + rf"\.g_face\[{2 + j}\]\.u_face$"
        o.add(f"COLL_F{2 + j}_PHY", cal["PS"] + LX[j], "rtl", "PS + LX_j", dict(PS=cal["PS"], LX=LX[j]), inst=f, param="PHY", group=g)
        o.add(f"COLL_F{2 + j}_L", LS, "rtl", "L = LS", None, inst=f, param="L", group=g)
        o.add(f"COLL_F{2 + j}_R", RS[j], "rtl", "R = RS_j (core<->face relay depth)", None, inst=f, param="R", group=g)
        o.add(f"COLL_F{2 + j}_PEER_R", RS[PEER[j]], "rtl", "PEER_R = RS_peer(j)", None, inst=f, param="PEER_R", group=g)
    o.add("COLL_BENCH_ARGS", f"--relays {QC_ANCHOR['RU']} {RS[0]} {RS[1]} {RS[2]} --lanes {TX[0]} {TX[1]} {TX[2]} "
          f"{RX[0]} {RX[1]} {RX[2]} --lx {LX[0]} {LX[1]} {LX[2]}", "compiler", "tp8/tp8_mu bench arguments", None, group=g)
    # slice <-> collective command / stream legs (compiler: per-layer coll issue / drain timing)
    legs = {}
    for name, src, sink, port in (("cmd", r"u_fdn\.cc_o$", re.escape(COLL) + r"\.u_collective$", r"^cmd_"),
                                  ("in", r"u_fdn\.ch_dn_o$", re.escape(COLL) + r"\.u_collective$", r"^in_"),
                                  ("out", re.escape(COLL) + r"\.u_collective\.out_", r"u_fdn$", r"^ch_dn_i$")):
        ms = B.members(src, sink, port)
        if ms:
            legs[name] = dict(landed=sorted({m["landed"] for m in ms}), asbuilt=sorted({m["asb"] for m in ms}),
                              delta=sorted({m["landed"] - m["asb"] for m in ms}))
    o.add("COLL_SLICE_LEGS", legs, "compiler", "landed depth of the slice<->collective cmd / in / out legs (per-bit as-built "
          "offsets kept by R8 when delta is one value)", group=g,
          status="OK" if all(len(v["delta"]) == 1 for v in legs.values()) else "WARN")


def qc_treq(o):
    B = o.B
    hops = defaultdict(lambda: defaultdict(set))
    for m in B.members(sink=r"u_fdn$|u_stm$", port=r"^(treq_i|cmd_i)$"):
        hops[(m["source"].rpartition(".")[0], m["sink"])][m["port"]].add(m["landed"])
    rows, offs = [], set()
    for (s, d), v in sorted(hops.items()):
        if "treq_i" not in v or "cmd_i" not in v:
            continue
        off = max(v["treq_i"]) - max(v["cmd_i"])
        offs.add(off)
        rows.append(dict(src=s, sink=d, treq=sorted(v["treq_i"]), cmd=sorted(v["cmd_i"]), offset=off))
    if not rows:
        o.pending("TREQ_CMD_OFFSET", "compiler", "no treq_i/cmd_i hop on this bind (pre QC-P5-TIE top)", group="treq")
        return
    o.add("TREQ_CMD_OFFSET", sorted(offs)[0] if len(offs) == 1 else sorted(offs), "compiler",
          "per slice hop landed(treq_i) - landed(cmd_i) at u_fdn (treq_vs_cmd.py); one value -> scalar", dict(hops=len(rows)),
          group="treq", status="OK" if len(offs) == 1 else "WARN", note=None if len(offs) == 1 else "per-hop table in TREQ_HOPS")
    o.add("TREQ_HOPS", rows, "compiler", "per hop table", group="treq")


def qc_embed(o):
    # QC-TRANSPORT-FIX 11-08: embedding read tag ring (tools/qwen_split/embed_transport_params.py, the bind's value law).
    # EMB_RT_CODE / EMB_RT_SCALE are RTL parameters of native59; the compiler needs the same EMB_RT_CODE as the added
    # dr_o age (the embedding landing t0 and ROPE ARM of stage 0).
    B = o.B
    legs = {}
    for name, src, sink, port in (("code_re", r"native59\.emb_code_re$", r"embed_prov$", r"^embed_code_re$"),
                                  ("code_q", r"embed_prov\.embed_code_q$", r"native59$", r"^emb_code_q$"),
                                  ("scale_re", r"native59\.emb_scale_re$", r"embed_prov$", r"^embed_scale_re$"),
                                  ("scale_q", r"embed_prov\.embed_scale_q$", r"native59$", r"^emb_scale_q$")):
        ms = B.members(src, sink, port)
        if not ms:
            o.pending("EMB_RT", "compiler", f"no {name} member on this bind", group="embed")
            return
        legs[name] = sorted({m["landed"] for m in ms})
        if len(legs[name]) != 1:
            raise RuleError(f"embed {name}: members land at {legs[name]} (one depth per port required)")
    rc = legs["code_re"][0] + legs["code_q"][0]
    rs = legs["scale_re"][0] + legs["scale_q"][0]
    o.add("EMB_RT_CODE", rc, "compiler", "landed embed_code_re + landed embed_code_q (RTL parameter of native59, bind hook embed_transport_params)",
          dict(re=legs["code_re"][0], q=legs["code_q"][0]), group="embed")
    o.add("EMB_RT_SCALE", rs, "compiler", "landed embed_scale_re + landed embed_scale_q (RTL parameter of native59)",
          dict(re=legs["scale_re"][0], q=legs["scale_q"][0]), group="embed")
    o.add("EMB_DRO_ADDED_EDGES", rc, "compiler", "group-1 dr words leave native59 EMB_RT_CODE edges later than the zero-transport ring (+ the stage-0 embedding landing t0 / ROPE ARM)",
          dict(EMB_RT_CODE=rc), group="embed")


def qc_xfill(o):
    """QC-TOK 10-24 (xt1 on bound_r8: FAULT heads, x leaf q_bad = an x element read before it was written): the x-slice
    arm / go (hr: u_fdn.hr_q -> u_tap.hr_q) and the x fill stream (u_fdn.sw_q -> u_stm.sw_i, then u_stm.xt_* -> u_tap)
    are different crossings, so the bound top changes their relative latency; the static schedule (xt1 bench lead =
    cycles from the hr x-prefill arm to the first fill beat on st_up_i) must add the difference.
    XT1_FILL_LEAD_OFFSET = (landed - as-built) of the hr leg - that of the fill legs, per slice; one value -> scalar."""
    B = o.B
    rows, offs = [], set()
    for hr in B.members(sink=r"\.u_tap$", port=r"^hr_q$"):
        sl = hr["sink"].rpartition(".u_tap")[0]
        sw = B.members(sink=re.escape(sl) + r"\.u_stm$", port=r"^sw_i$")
        xt = B.members(sink=re.escape(sl) + r"\.u_tap$", port=r"^xt_(a|d|vcopies)$")
        if not sw or not xt:
            continue
        d_hr = hr["landed"] - hr["asb"]
        d_sw = {m["landed"] - m["asb"] for m in sw}
        d_xt = {m["landed"] - m["asb"] for m in xt}
        if len(d_sw) != 1 or len(d_xt) != 1:
            o.error("XT1_FILL_LEAD_OFFSET", "compiler", f"{sl}: fill legs land at several offsets sw {sorted(d_sw)} xt "
                    f"{sorted(d_xt)}", group="xfill")
            return
        off = d_hr - next(iter(d_sw)) - next(iter(d_xt))
        offs.add(off)
        rows.append(dict(slice=sl, hr=d_hr, sw=next(iter(d_sw)), xt=next(iter(d_xt)), offset=off))
    if not rows:
        o.pending("XT1_FILL_LEAD_OFFSET", "compiler", "no u_fdn->u_tap hr crossing with u_stm fill legs on this bind",
                  group="xfill")
        return
    o.add("XT1_FILL_LEAD_OFFSET", sorted(offs)[0] if len(offs) == 1 else sorted(offs), "compiler",
          "(landed - as-built)(u_tap.hr_q) - (landed - as-built)(u_stm.sw_i) - (landed - as-built)(u_tap.xt_*), per slice: "
          "added to the x fill lead (hr arm -> first st_up_i beat; xt1 bench --lead 8 + offset)", dict(slices=len(rows)),
          group="xfill", status="OK" if len(offs) == 1 else "WARN",
          note=None if len(offs) == 1 else "per-slice table in XT1_FILL_SLICES")
    o.add("XT1_FILL_SLICES", rows, "compiler", "per slice legs of XT1_FILL_LEAD_OFFSET", group="xfill")


def seam_half(o, bundles, anchor, prefix):
    B = o.B
    st, inp = {}, {}
    for s, mem in bundles.items():
        ds = set()
        lv = []
        for sl, sp, dl, dp in mem:
            ms = B.members(source=rf"^{sl}\.{sp}$", sink=rf"^{dl}$", port=rf"^{dp}$")
            if not ms:
                raise RuleError(f"seam {s}: member {sl}.{sp} -> {dl}.{dp} is not a crossing on this bind")
            for m in ms:
                ds.add(m["landed"] - m["asb"])
                lv.append(m["landed"])
        if len(ds) != 1:
            raise RuleError(f"seam {s}: bundle members shift by {sorted(ds)} (one bundle = one age; R8 must keep it)")
        st[s] = anchor[s] + ds.pop()
        inp[s] = dict(landed=sorted(set(lv)), anchor=anchor[s])
    return st, inp


def qc_seam(o):
    st, inp = seam_half(o, QC_SEAM_BUNDLES, QC_ANCHOR["seam"], "C")
    names = ("CS_TXS", "CS_RXV", "CS_RXP", "CS_X3S", "SC_TX", "SC_X3")
    o.add("XDIE_SEAM_C", ",".join(str(st[n]) for n in names), "compiler",
          "d2d_link_calendar --die-stages compute half CS_TXS,CS_RXV,CS_RXP,CS_X3S,SC_TX,SC_X3 = as-built seam + Delta(bundle)",
          inp, group="xdie")
    c = [st["CS_TXS"] + N59_TX + st["SC_TX"], 1, 1, st["CS_X3S"] + N59_X3 + 1 + st["SC_X3"]]
    c = [x + p for x, p in zip(c, PINREG_EXT["C"])]
    profile = (o.B.param_regen.get('record') or {}).get('qwen_head_prepare_profile')
    if profile is not None:
        sys.path.insert(0, str(HERE.parents[1]/'qwen_split'))
        import head_record_timing as HT
        try:
            actual = HT.emitted(o.B.dir)
        except (OSError, ValueError, KeyError) as e:
            raise RuleError('actual emitted P1 profile: ' + str(e))
        if actual != profile.get('record_timing'):
            raise RuleError('actual emitted P1 timing differs from bound coherent profile')
        c[1] = actual['port1_txd']
    r = o.add("D2D_TXDP_C", c, "rtl", "producer_txd_c + PINREG_EXT (d2d_link_calendar.py); byte p = port p",
              dict(st), inst=r"(^|\.)d2d_rom$|u_d2d", param="TXDP", group="xdie")
    r["sv_literal"] = f"32'h{_txdp_word(c):08x}"
    return st


# ============================================================================================================ KV
KV_STACKS = ("WS", "WN", "ES", "EN")
# As-built leaf values (rtl6 / kv_bound_rtl6), used only where a law is written as as-built + Delta (FR_OFS, KVN_A0, seam).
# RESPONSE_LAT 80 / QK_ISSUE_AGE 91 are the KV-ECTL4 10-18 PADDED as-built values (kv_static_ages K_RT_BUDGET 80 = every
# frame's K round trip padded to one budget, + QK_WRITE_BEFORE_READ 11), NOT anchors of the 833-ps bind: the ECTL laws
# are absolute (RL = 8 + D(krq) + D(krs), QK = max(34, RL + 11), core-clock cycles, no period term) and a bound top that
# still carries 80 / 91 / KVN_A0 32 is a bind whose param_regen hook did not apply the KV rules (b19 / b23: agebounds
# hook only) -> MISMATCH, never an accepted value.  Recorded for reference only (no rule reads them).
KV_ANCHOR = dict(FR_OFS=-7, KVN_A0=32, RESPONSE_LAT=80, QK_ISSUE_AGE=91,
                 seam=dict(KS_RXV=11, KS_RXP=11, KS_TXS=9, KS_TXK=9, KS_TXB=9, SK_TXV=9, SK_TXP=9))
KV_SEAM = {"KS_RXV": ("d2d_kv", r"att_rx_v", "kvs_attn", r"d2d__srx"),
           "KS_RXP": ("d2d_kv", r"rx_payload", "kvs_attn", r"d2d__rx_payload"),
           "KS_TXS": ("d2d_kv", r"att_tx_slot", "kvs_attn", r"d2d__att_tx_slot"),
           "KS_TXK": ("d2d_kv", r"att_tx_kind", "kvs_attn", r"d2d__att_tx_kind"),
           "KS_TXB": ("d2d_kv", r"att_tx_beat", "kvs_attn", r"d2d__att_tx_beat"),
           "SK_TXV": ("kvs_attn", r"attn__tx_valid", "d2d_kv", r"att_tx_v"),
           "SK_TXP": ("kvs_attn", r"attn__tx_payload", "d2d_kv", r"att_tx_payload")}
LANDING_SEG, VPORT_RT_SEG, VPORT_RL_BASE, QK_WBR, QK_KIT = 8, 9, 4, 11, 34
FIA_MAX = 511 if os.environ.get('OT_KV_BOOT_WIDE', '0') == '1' else 255   # P3: 9 bit pair FIRST_INPUT_AGE under OT_KV_BOOT_WIDE
VPORT_RT_MAX = int(os.environ.get('OT_KV_VPORT_RT', '95'))   # = tools/qwen_kv_die/kv_bootage.BOUNDS['VPORT_RT'] (qkd_pv16_vport_b RT bound; DIE-KV-12, was 31)
VPORT_DQ_MAX = int(os.environ.get('OT_KV_VPORT_DQ', '15'))   # = kv_bootage.BOUNDS['VPORT_DQ'] (qkd_pv16_vport_b DQ bound; the bound port's own parameters: vport_limits.py)


def kv_ectl(o):
    B = o.B
    req, rsp = defaultdict(set), defaultdict(set)
    for m in B.members(source=r"(^|\.)ectl_\w+\.req_", port=r"^kreq$"):
        req[m["source"].rpartition(".")[0]].add(m["landed"])
    for m in B.members(sink=r"(^|\.)ectl_\w+$", port=r"^rsp_"):
        rsp[m["sink"]].add(m["landed"])
    if not req:
        raise RuleError("no ectl krq crossing on this bind")
    rts = {}
    for f in sorted(req):
        q, s = req[f], rsp.get(f, set())
        if len(q) != 1 or len(s) != 1:
            raise RuleError(f"ECTL {f}: krq {sorted(q)} krs {sorted(s)} (one landed depth per leg)")
        rts[f] = LANDING_SEG + q.pop() + s.pop()
    rl = max(rts.values())
    uni = len(set(rts.values())) == 1
    g = "ectl"
    o.add("RESPONSE_LAT", rl, "rtl", "8 (landing seg) + D(krq) + D(krs); one value on every ECTL frame (type parameter)",
          dict(frames=len(rts), round_trips=sorted(set(rts.values()))), inst=r"(^|\.)ectl_\w+$", group=g,
          status="OK" if uni else "WARN", note=None if uni else "frames below the max need krq pads (rl - rt) x width")
    qk = max(QK_KIT, rl + QK_WBR)
    o.add("QK_ISSUE_AGE", qk, "rtl", "max(34, RESPONSE_LAT + 11) (static_qk_calendar write-before-read; 34 = attn calendar "
          "QK_CONSUME floor, KV owner choice KV-P6 18:09)", dict(RESPONSE_LAT=rl), inst=r"(^|\.)ectl_\w+$", group=g)
    o.add("ROW_RETURN_LAT", rl + 7, "rtl-derived", "RESPONSE_LAT + 7 (localparam inside qkd_ectl3_kiss_st)", group=g)
    o.add("QK_ROW_LATENCY", rl + 2, "compiler", "row_latency_for_calendar = RESPONSE_LAT + 2 (KV-P6-BOOT qk_row_latency)", group=g)
    o.add("QK_D_QK", qk - QK_KIT, "compiler", "kv_qkh_safe32.calendar_d_qk: D_QK = QK_ISSUE_AGE - 34 (+ data edges); must be "
          ">= 0", group=g, status="OK" if qk >= QK_KIT else "ERROR")


def kv_ahub(o):
    B = o.B
    if B.members(source=r"native_composite_.*astk_.*__ap$", sink=r"^ahub$"):
        return kv_ahub_composed(o)
    asb = B.asbuilt_param(r"^ahub$", "AP_OFS", module=r"qkd_ahub_static_dw\w*")
    if asb is None:
        raise RuleError("as-built AP_OFS not in param_regen.json (bind without the KV hook)")
    v = _int(asb)
    ap_asb = {st: _s16(v >> (16 * k)) for k, st in enumerate(KV_STACKS)}
    lag = {}
    for st in KV_STACKS:
        side = "w" if st[0] == "W" else "e"
        d, ms = B.one(f"f_aqm_{side}", source=rf"seq__u_core\.f_aqm_{side}$", key="landed")
        a = {m["asb"] for m in ms}
        lag[st] = d - max(a)
    ap = {}
    for k, st in enumerate(KV_STACKS):
        d, ms = B.one(f"ap {st}", source=rf"astk_{st}__u_strip_u_strip_u_ctl\.ap$", sink=r"^ahub$")
        ap[st] = ap_asb[st] + d - ms[0]["asb"] + lag[st]
    lit = "64'h" + "".join(f"{ap[s] & 0xffff:04x}" for s in reversed(KV_STACKS))
    r = o.add("AP_OFS", [ap[s] for s in KV_STACKS], "rtl", "AP_OFS_s = asb_s + Delta D(ap_s) + Delta D(f_aqm) (stack order "
              "WS WN ES EN = [15:0]..[63:48])", dict(asbuilt=ap_asb, lag=lag), inst=r"^ahub$", group="ahub")
    r["sv_literal"] = lit
    intra = [b["lane"] for b in B.bus(r"kvs_attn\.(ahs|pvfst|pvst)|pvfin\.|ahub\.fr") if b["src"] != b["dst"]]
    o.add("FR_OFS", KV_ANCHOR["FR_OFS"], "rtl", "as-built: every FR_OFS term is intra hub_C (no lane)", inst=r"^ahub$",
          group="ahub", status="OK" if not intra else "ERROR", note=f"crossings on FR_OFS paths: {intra}" if intra else None)
    am = {}
    for k, st in enumerate(KV_STACKS):
        ms = B.members(source=rf"^ahub\.am{k}$", sink=rf"astk_{st}__u_strip_u_strip_u_ctl")
        am[st] = (ms[0]["landed"] - ms[0]["asb"] - lag[st]) if ms else None
    o.add("AM_LAG_DELTA", am, "compiler", "compiler EXP_START per stack: Delta D(am_s) - Delta L_s (kv_static_programme)",
          group="ahub")


def kv_ahub_composed(o):
    """Use endpoint ports after native ASTK composition; private source paths are no longer ABI."""
    B = o.B
    asb = B.asbuilt_param(r"^ahub$", "AP_OFS")
    fr0 = B.asbuilt_param(r"^ahub$", "FR_OFS")
    if asb is None:
        raise RuleError("composed AHUB as-built AP_OFS missing")
    # FR_OFS can be unchanged, and therefore absent from changed[]. Read the emitted leaf in that case.
    if fr0 is None:
        fr0 = B.asbuilt_param(r"^ahub$", "FR_OFS", module=r"qkd_ahub_static_dw\w*")
    if fr0 is None:
        raise RuleError("composed AHUB FR_OFS missing from both hook changes and emitted RTL")
    v = _int(asb)
    ap0 = [_s16(v >> (16 * k)) for k in range(4)]
    def delta(what, **kw):
        ms = B.members(**kw)
        ds = {m["landed"] - m["asb"] for m in ms}
        if len(ds) > 1:
            raise RuleError(f"{what}: nonuniform landed delta {sorted(ds)}")
        return next(iter(ds)) if ds else 0
    dap = []
    for k in range(4):
        ms = B.members(sink=r"^ahub$", port=rf"^ap{k}$")
        if not ms:
            raise RuleError(f"AHUB ap{k}: missing composed crossing")
        dap.append(delta(f"AHUB ap{k}", sink=r"^ahub$", port=rf"^ap{k}$"))
    dhs = delta("AHUB hs", sink=r"^ahub$", port=r"^hs_\w+$")
    dpf = delta("AHUB pvfst", source=r"(^|\.)kvs_attn\.pvfst$", sink=r"^pvfin$")
    daf = delta("AHUB ahfr", source=r"^ahub\.fr_\w+$", sink=r"^pvfin$")
    dlead = delta("AHUB PV_LEAD", source=r"(^|\.)kvs_attn\.pvst$", sink=r"pvw_[01](?:__u_RH_r0)?$")
    ap = [a + d - dhs for a, d in zip(ap0, dap)]
    fr = _int(fr0) + dpf - dlead - daf - dhs
    r = o.add("AP_OFS", ap, "rtl", "AP_OFS_asb + Delta(ap) - Delta(ks_ahs), composed endpoint ports",
              dict(asbuilt=ap0, ap_delta=dap, hs_delta=dhs), inst=r"^ahub$", group="ahub")
    r["sv_literal"] = "64'h" + "".join(f"{x & 0xffff:04x}" for x in reversed(ap))
    o.add("FR_OFS", fr, "rtl", "FR_OFS_asb + Delta(pvfst) - Delta(PV_LEAD) - Delta(ahfr) - Delta(ks_ahs)",
          dict(asbuilt=_int(fr0), pvfst=dpf, pvlead=dlead, ahfr=daf, hs=dhs),
          inst=r"^ahub$", group="ahub")
    am, lag = {}, {}
    for side in ("w", "e"):
        ms = B.members(source=rf"seq__u_core\.f_aqm_{side}$")
        ds = {m["landed"] - m["asb"] for m in ms}
        if len(ds) > 1:
            raise RuleError(f"AHUB f_aqm_{side}: nonuniform command delta {sorted(ds)}")
        lag[side] = next(iter(ds)) if ds else None
    for k, st in enumerate(KV_STACKS):
        ms = B.members(source=rf"^ahub\.am{k}$", sink=rf".*astk_{st}.*")
        dl = lag["w" if st[0] == "W" else "e"]
        am[st] = (ms[0]["landed"] - ms[0]["asb"] - dl) if ms and dl is not None else None
    o.add("AM_LAG_DELTA", am, "compiler", "Delta(am) - Delta(seq f_aqm) on the composed ASTK boundary",
          dict(command_lag=lag), group="ahub")


def kv_pv_trunk(o):
    B = o.B
    TD = B.asbuilt_param(r"pvw_\d__u_ctl$", "TRUNK_D", module=r"ot_qwen_tp8_pv_wide_ctl_tbf\w*")
    FD = B.asbuilt_param(r"pvw_\d__u_ctl$", "FLAG_D", module=r"ot_qwen_tp8_pv_wide_ctl_tbf\w*")
    if TD is None or FD is None:
        raise RuleError("as-built TRUNK_D/FLAG_D not in param_regen.json")
    TD, FD = int(TD), int(FD)
    regen, per = {}, {}
    for side, pvw in (("S", "pvw_0"), ("N", "pvw_1")):
        cmd, flg = defaultdict(set), defaultdict(set)
        for m in B.members(source=pvw + r"__u_ctl\.cmd$", port=r"^join_go$"):
            cmd[int(re.search(r"_s(\d+)_j", m["sink"]).group(1))].add((m["asb"], m["landed"]))
        for m in B.members(source=pvw + r"__u_s\d+_j\.(y_valid|fault)$", port=r"^col_(valid|fault)$"):
            flg[int(re.search(r"_s(\d+)_j", m["source"]).group(1))].add((m["asb"], m["landed"]))
        if not cmd:
            raise RuleError(f"{pvw}: no cmd -> join_go crossing")
        cols = {}
        for s in sorted(cmd):
            if len(cmd[s]) != 1 or len(flg.get(s, ())) != 1:
                raise RuleError(f"{pvw} column {s}: cmd {sorted(cmd[s])} flag {sorted(flg.get(s, ()))} (one depth each)")
            (ca, cb), = cmd[s]
            (fa, fb), = flg[s]
            cols[s] = dict(cmd_asb=ca, cmd=cb, flag_asb=fa, flag=fb, dcmd=cb - ca)
        dc = {v["dcmd"] for v in cols.values()}
        tot = {s: v["cmd"] + v["flag"] for s, v in cols.items()}
        c0 = cols[min(cols)]
        trunk = TD + max(dc)
        flag = max(tot.values()) - (c0["cmd_asb"] + c0["flag_asb"] - FD - TD) - trunk
        # KV-HG 12-26: FLAG_D is the law number (check slot of column 0); the ctl tile samples all flags TRUNK_D + FLAG_D
        # after the start, so ITS parameter is law + k0 of its own column 0 = max(cmd + flag) - TRUNK_D
        regen[side] = dict(TRUNK_D=trunk, FLAG_D=flag, FLAG_D_tile=max(tot.values()) - trunk, cmd_delta_uniform=len(dc) == 1,
                           flag_uniform=len(set(tot.values())) == 1)
        per[side] = cols
    same = regen["S"]["TRUNK_D"] == regen["N"]["TRUNK_D"] and regen["S"]["FLAG_D"] == regen["N"]["FLAG_D"]
    aligned = all(r["cmd_delta_uniform"] and r["flag_uniform"] for r in regen.values())
    st = "OK" if same and aligned else "WARN"
    note = None if aligned else ("column command Deltas / D+R not uniform on the landed depths: TRUNK_D/FLAG_D alone do not "
                                 "keep the pv_trunk_gen invariant -> PV pads (KV-P6-PV entry table) must equalise first")
    pvt = (B.param_regen.get("record") or {}).get("pv_table")
    law = dict(TRUNK_D=regen["S"]["TRUNK_D"], FLAG_D=regen["S"]["FLAG_D"])
    if pvt:
        # a PV pad table (KV-P6-PV model: V-D-H launch shift, entry pads) owns TRUNK_D/FLAG_D; the KV-P5 pv_trunk law on
        # the landed depths is the independent check.  Disagreement = table and lanes are not from one bind -> WARN.
        app = (B.param_regen.get("record") or {}).get("applied", {})
        for k in ("TRUNK_D", "FLAG_D"):
            v = app.get(k)
            agree = v == law[k]
            o.add(k, v, "rtl", f"PV pad table {pvt.get('file')} ({pvt.get('source', '')[:80]}); check: KV-P5 pv_trunk law on "
                  f"landed depths = {law[k]}", dict(asbuilt=TD if k == "TRUNK_D" else FD, law=law, sides=regen),
                  inst=r"pvw_\d__u_ctl$", group="pv", status="OK" if agree and st == "OK" else "WARN",
                  note=None if agree else f"law {law[k]} != table {v}: confirm the PV table belongs to this bind (KV owner)")
        return
    o.add("TRUNK_D", law["TRUNK_D"], "rtl", "TRUNK_D_asb + max_s Delta(cmd_s) (pv_trunk_gen)",
          dict(asbuilt=TD, sides=regen), inst=r"pvw_\d__u_ctl$", group="pv", status=st, note=note)
    o.add("FLAG_D", law["FLAG_D"], "rtl", "max_s(D_s + R_s) - TRUNK_D - (D+R - TRUNK_D - FLAG_D)_asb",
          dict(asbuilt=FD), group="pv", status=st, note=note)
    for side, pvw in (("S", "pvw_0"), ("N", "pvw_1")):
        o.add(f"FLAG_D_{pvw}", regen[side]["FLAG_D_tile"], "rtl", "max_s(D_s + R_s) - TRUNK_D (law FLAG_D + k0 of column 0)",
              inst=pvw + r"__u_ctl$", param="FLAG_D", group="pv", status=st, note=note)


def kv_vport(o):
    B = o.B
    rows = {}
    # The consumer sees authoritative R8 landing pads as well as plan relays.
    # A raw bus depth misses a uniform valid/tag landing stage on pc_v1.
    for request in B.members(source=r"^vport_\w+\.vq[01]_valid$", sink=r"^slg_", port=r"^vreq$"):
        vp = request["source"].rsplit(".", 1)[0]
        group = request["sink"]
        returns = B.members(source=re.escape(group) + r"\.rsp$", sink="^" + re.escape(vp) + "$",
                            port=r"^in[01]_valid$")
        for response in returns:
            rows.setdefault(vp, []).append(VPORT_RT_SEG + request["landed"] + response["landed"])
    if not rows:  # Historical fixtures/packed interfaces carry complete buses only.
        for a in B.bus(r"vport_\w+\.vq"):
            vp = re.search(r"(vport_\w+?)\.vq", " ".join(a["leaves"])).group(1)
            for c in B.bus(r"slg_\w+\.rsp", dst="pv"):
                if c["src"] == a["dst"] and c["dst"] == a["src"]:
                    rows.setdefault(vp, []).append(VPORT_RT_SEG + a["bound_stages"] + c["bound_stages"])
    W = {m["sink"]: m["landed"] for m in B.members(r"pvw_\d__u_ctl\.req_t", sink=r"^vport_", port="pr_t")}
    if not rows:
        o.pending("VPORT_RT", "boot", "no vport vq/rsp crossing on this bind", group="vport")
        return
    out = {vp: dict(RT=max(r), W=W.get(vp)) for vp, r in sorted(rows.items())}
    if any(v["W"] is None for v in out.values()):
        o.pending("VPORT_DQ", "boot", "W request lane (pvw ctl req_t -> vport pr_t) not found for every vport", group="vport")
        o.add("VPORT_RT", {k: v["RT"] for k, v in out.items()}, "boot", "9 + max_g(D(vq_g) + D(rs_g))", group="vport")
        return
    rl = max(v["RT"] + v["W"] for v in out.values())
    dq = {k: rl - (v["RT"] + v["W"]) for k, v in out.items()}
    o.add("VPORT_RT", {k: v["RT"] for k, v in out.items()}, "boot", f"9 + max_g(D(vq_g) + D(rs_g)) (<= {VPORT_RT_MAX})", group="vport",
          status="OK" if all(v["RT"] <= VPORT_RT_MAX for v in out.values()) else "ERROR")
    o.add("VPORT_DQ", dq, "boot", f"max_q(W_q + RT_q) - (W_p + RT_p) (<= {VPORT_DQ_MAX}, else W-lane pads)", group="vport",
          status="OK" if max(dq.values()) <= VPORT_DQ_MAX else "WARN",
          note=None if max(dq.values()) <= VPORT_DQ_MAX else f"DQ > {VPORT_DQ_MAX} on {[k for k, v in dq.items() if v > VPORT_DQ_MAX]}: W request pads")
    fia = VPORT_RL_BASE + rl + 1
    o.add("CFG_FIA", fia, "boot", "4 + max_p(W_p + RT_p) + 1 (KV-P5 rule; <= 255 = PV FIRST_INPUT_AGE capacity, PATH-KV 10-25 "
          "21:21)", group="vport", status="WARN" if fia <= FIA_MAX else "ERROR",
          note=("" if fia <= FIA_MAX else f"FIA {fia} > {FIA_MAX} (PV age field): shorten the V round trip. ") + "KV-P6-BOOT: the boot generator RL = 4 + WP + O + DQ + RT (adds O) and the PV entry-pad table sets cfg_fia; "
               "the compiled boot image (KV_BOOT recipe) is authoritative for cfg_fia / DQ")


def kv_prog(o):
    B = o.B
    a0 = B.asbuilt_param(r"seq__u_core$", "KVN_A0", KV_ANCHOR["KVN_A0"], module=r"qkd_seq_core_static_s\w*")
    kvn, mk = B.one("kvn -> seq core", source=r"^d2d_kv\.kvn_word_valid$", sink=r"^seq__u_core$")
    rx, mr = B.one("att_rx -> kvs_attn", source=r"^d2d_kv\.att_rx_v$", sink=r"^kvs_attn$")
    dk, dr = kvn - mk[0]["asb"], rx - mr[0]["asb"]
    v = int(a0) + dk - dr
    o.add("KVN_A0", v, "rtl", "KVN_A0_asb + Delta(d2d kvn_word_valid -> seq core) - Delta(d2d att_rx_v -> kvs_attn) "
          "(KV-P6 18:09: age a starts at the attention programme request, triggered by att_rx)",
          dict(asbuilt=int(a0), kvn=[mk[0]["asb"], kvn], att_rx=[mr[0]["asb"], rx]), inst=r"seq__u_core$", group="prog",
          status="OK" if 0 <= v and v + 4 < 256 else "ERROR")
    ages = {}
    for name, src, sink in (("programme_start", r"^dcal\.tok_start$", r"^kvs_ctl$"),
                            ("d2d_to_attention_rx", r"^d2d_kv\.att_rx_v$", r"^kvs_attn$"),
                            ("d2d_to_writer", r"^d2d_kv\.kvn_word_valid$", r"^kvs_ctl$"),
                            ("d2d_to_seq_kvn", r"^d2d_kv\.kvn_word_valid$", r"^seq__u_core$")):
        ms = B.members(src, sink)
        ages[name] = sorted({m["landed"] for m in ms}) if ms else None
    tx = B.members(r"^kvs_attn\.attn__tx_valid$", r"^d2d_kv$")
    ages["attention_tx"] = sorted({m["landed"] for m in tx}) if tx else None
    o.add("D2D_AGES", ages, "boot", "landed depth d2d_kv/dcal -> kvs_ctl / kvs_attn / seq core, attn tx -> d2d_kv "
          "(kv_boot_v36.py DIE_TABLE inputs)", group="prog")
    dr_ = {}
    for st in KV_STACKS:
        d = B.members(rf"kvs_ctl\.o_hroot_{st}$", sink=r"kvs_hroot")
        r = B.members(rf"kvs_hroot_{st}\.o_ctl$", sink=r"^kvs_ctl$")
        dr_[st] = [d[0]["landed"] if d else None, r[0]["landed"] if r else None]
    o.add("HROOT_DOWN_RET", dr_, "boot", "kvs_ctl.o_hroot_s -> hroot / hroot.o_ctl -> kvs_ctl landed (emb_fill / writer_die)",
          group="prog")


def kv_host_rec_rt(B):
    """TOK-KV-4 10-29: the KV HOST record port (qkd_host_record_port[_mu], 2 edges send_kind -> tx_observed_v) answers a
    d2d_kv port-1 TX slot through the bind: out = record_send_kind / record_witness_slot, back = record_tx_observed_v /
    record_tx.  Its capture age at the end is TXD K[1] = 2 + out + back + PR 2 (b5 vehicle: 2 + 86 + 67 + 2 = 157, the
    measured slot -> record edge; the bound 4 aborted the first token epoch, new_fault bit 7).  Each bundle must land on
    one age (the slot and its record are captured together)."""
    legs, inp = {}, {}
    for leg, kw in (("out", dict(source=r"^d2d_kv\.record_(send_kind|witness_slot)$")),
                    ("back", dict(sink=r"^d2d_kv$", port=r"^record_tx(_observed_v)?$"))):
        ms = B.members(**kw)
        if leg == "out":
            ms = [m for m in ms if m["port"] == m["source"].split(".", 1)[1]]
        ds = sorted({m["landed"] for m in ms})
        if len(ds) > 1:
            raise RuleError(f"HOST record {leg} bundle lands unequal {ds}: the slot and its record must share one age")
        legs[leg] = ds[0] if ds else 0
        inp[leg] = ds
    return legs["out"] + legs["back"], inp


def kv_emb_rt(B):
    """KV-FN-7 10-31 (KV abort kv 41597, new_fault bit 7 at the first embedding row header): the KV end captures the
    embedding row (port 2, qkd_kvs_emb / qkd_embedding_row_tx: emb_tx_v = emb_tx_slot one edge later) TXD K[2] edges
    after its port-2 slot.  K[2] = 1 + PR 2 assumes kvs_emb next to the end; with kvs_emb across the bind the slot and
    its row come back the landed relay later (vehWc: slot 83 out + row 62 back = 145; measured kvfn6-P: first port-2
    slot 41592, row valid 41740 = 148 = 1 + 145 + PR 2).  This is
    d2d_link_calendar --emb-stages (TXD K[2] += it, K port-2 slots placed that much earlier; capture / write / compute
    arrival unchanged).  Each bundle must land on one age."""
    legs, inp = {}, {}
    for leg, kw in (("out", dict(source=r"^d2d_kv\.emb_tx_slot$", sink=r"^kvs_emb$")),
                    ("back", dict(sink=r"^d2d_kv$", port=r"^emb_tx_(v|payload)$"))):
        ms = B.members(**kw)
        ds = sorted({m["landed"] for m in ms})
        if len(ds) > 1:
            raise RuleError(f"embedding row {leg} bundle lands unequal {ds}: the slot and its row must share one age")
        legs[leg] = ds[0] if ds else 0
        inp[leg] = sorted({m["landed"] for m in ms})
    return legs["out"] + legs["back"], inp


def kv_seam(o):
    B = o.B
    st, inp = {}, {}
    for s, (sl, sp, dl, dp) in KV_SEAM.items():
        ms = B.members(source=rf"^{sl}\.{sp}$", sink=rf"^{dl}$", port=rf"^{dp}$")
        if not ms:
            raise RuleError(f"seam {s}: {sl}.{sp} -> {dl}.{dp} not a crossing")
        ds = {m["landed"] - m["asb"] for m in ms}
        if len(ds) != 1:
            raise RuleError(f"seam {s}: members shift by {sorted(ds)}")
        st[s] = KV_ANCHOR["seam"][s] + ds.pop()
        inp[s] = sorted({m["landed"] for m in ms})
    names = ("KS_RXV", "KS_RXP", "KS_TXS", "KS_TXK", "KS_TXB", "SK_TXV", "SK_TXP")
    o.add("XDIE_SEAM_K", ",".join(str(st[n]) for n in names), "compiler",
          "d2d_link_calendar --die-stages KV half (KV-P6-BOOT KST) = as-built seam + Delta", inp, group="xdie")
    hrt, hin = kv_host_rec_rt(B)
    o.add("D2D_HOST_REC_RT", hrt, "compiler", "HOST record relay = landed D(d2d_kv.record_send_kind/witness_slot -> HOST) + "
          "D(HOST.record_tx_observed_v/record_tx -> d2d_kv) (0 = not a crossing); d2d_link_calendar --host-stages "
          "(d2d_cal_image_production.sh D2D_HOST_STAGES, kst.py --host-rt): TXD K[1] + compute WITNESS placements", hin,
          group="xdie")
    ert, ein = kv_emb_rt(B)
    o.add("D2D_EMB_RT", ert, "compiler", "embedding row relay = landed D(d2d_kv.emb_tx_slot -> kvs_emb) + "
          "D(kvs_emb.rowtx__emb_tx_v/payload -> d2d_kv) (0 = next to the end); d2d_link_calendar --emb-stages "
          "(d2d_cal_image_production.sh D2D_EMB_STAGES, kst.py --emb-rt): TXD K[2] + K port-2 slots earlier", ein,
          group="xdie")
    k = [st["KS_TXS"] + KV_CODEC_LANDED + st["SK_TXP"], 2 + hrt, 1 + ert, 1]
    k = [x + p for x, p in zip(k, PINREG_EXT["K"])]
    r = o.add("D2D_TXDP_K", k, "rtl", "[KS_TXS + KV_CODEC(2) + SK_TXP, 2 + HOST_REC_RT, 1 + EMB_RT, 1] + PINREG_EXT "
              "(d2d_link_calendar producer_txd + --host-stages + --emb-stages); the compute die must bind the same pair "
              "image", dict(st, HOST_REC_RT=hrt, EMB_RT=ert), inst=r"d2d_kv$|u_d2d", param="TXDP", group="xdie")
    r["sv_literal"] = f"32'h{_txdp_word(k):08x}"
    asb = KV_ANCHOR["seam"]["KS_TXS"] + KV_CODEC_LANDED + KV_ANCHOR["seam"]["SK_TXP"] + PINREG_EXT["K"][0]
    o.add("D2D_KV_TX_LAT", k[0], "compiler", "shared QC<->KV pair image KV TX latency = TXDP K[0] = KS_TXS + KV_CODEC + "
          "SK_TXP + PR pin flops, from the KV bound top; BOTH dies bind the same pair image (QC emits it with --peer)",
          dict(KS_TXS=st["KS_TXS"], SK_TXP=st["SK_TXP"], asbuilt=asb), group="xdie",
          note=None if k[0] == asb else f"moved {asb} -> {k[0]} vs as-built: re-bind the pair image on both dies")


# ------------------------------------------------------------------------------------- KV 833-ps PC controller profile
# The KV die's one clock-period change: the PC controller master (PATH-KV-PC833 10-25 18:43, kvspc_core_clock.py,
# Codex common833 f14f42039b): CORE_CLOCK=1 at the actual u_pc of qkd_static_kv_pc_path_fan_nc_b(_head_p) inside every
# PC master qkd_kvs_pc* => the controller runs on the 833-ps die clock (one tree, 625/625 phase ticks) with the timing
# below; CORE_CLOCK=0 = the legacy 1024-ps controller (625/768).  The boot compiler selects its profile with
# OT_KV_CONTROLLER_CORE (kv_static_programme CORE_U/HBM_U, run_mu833.sh), so a die that binds a legacy (or mixed) PC
# master under an 833-compiled image, or the reverse, schedules HBM returns at the wrong edges -> ERROR.
KV_PC_MASTER = r"qkd_kvs_pc\w*"
KV_PC_CHAIN = (r"qkd_static_kv_pc_path_fan_nc_b(?:_head_p)?", r"qkd_static_kv_pc_path_emb_nc_b", r"qkd_static_kv_pc_path_nc",
               r"qkd_ctrl_pc_host_static_nc", r"qkd_ctrl_pc_sched_nc", r"ot_qkd_static_ctrl_pc_emb", r"ot_qkd_static_kv_timing")
KV_PC_SRC_DIRS = ("rtl/qwen_sys/kv_plan_leaves_1023", "rtl/qwen_sys/static_embedding_20261014", "rtl/qwen_sys/static_kv_20261014")
# RTL formulas (CORE_CLOCK ? 833 : 1024 cycles) the profile table is evaluated from, (file, parameter regex)
KV_PC_TIMING_RTL = (("rtl/qwen_sys/static_kv_20261014/ot_qkd_static_kv_timing.sv", r"T_\w+"),
                    ("rtl/qwen_sys/static_kv_20261014/qkd_static_kv_return_calendar.sv", r"HBM_RL"),
                    ("rtl/qwen_sys/static_kv_20261014/qkd_static_kv_pc_path_nc.sv", r"WDONE"))
# PATH-KV-PC833 reprice of record (KV-TOK 2026-10-25 18:43; ceil(t_1024 * 1024 / 833), refresh deadlines even-floor).
# The RTL-evaluated table must equal it, else the RTL moved under the compiler / token schedule -> ERROR.
KV_PC_REPRICE = {
    1: dict(T_RCD=24, T_RP=20, T_RAS=35, T_RTP=8, T_CCDL=4, T_RRDS=4, T_RRDL=5, T_FAW=19, T_RFC=421, T_RFCPB=241,
            T_REFI=4680, T_REFIPB=144, T_RREFD=10, T_RTW=13, T_WTR=18, T_WRR=35, T_RCDW=13, HBM_RL=29, WDONE=19),
    0: dict(T_RCD=19, T_RP=16, T_RAS=28, T_RTP=6, T_CCDL=3, T_RRDS=3, T_RRDL=4, T_FAW=15, T_RFC=342, T_RFCPB=196,
            T_REFI=3808, T_REFIPB=118, T_RREFD=8, T_RTW=10, T_WTR=14, T_WRR=28, T_RCDW=10, HBM_RL=23, WDONE=17)}
KV_PC_PROFILE = {1: dict(name="common833", controller_ps=833, phase_ticks=[625, 625]),
                 0: dict(name="legacy1024", controller_ps=1024, phase_ticks=[625, 768])}


def _nocomment(t):
    return re.sub(r"//[^\n]*", "", re.sub(r"/\*.*?\*/", "", t, flags=re.S))


def _paren(t, i):
    """t[i] == '(' -> (inner text, index after the matching ')')"""
    d = 0
    for j in range(i, len(t)):
        d += {"(": 1, ")": -1}.get(t[j], 0)
        if d == 0:
            return t[i + 1:j], j + 1
    raise RuleError("unbalanced parentheses in SV source")


class SvIndex:
    """module name -> (file, header, body) over tiers of SV files (first tier with a definition wins; two definitions
    in one tier = ambiguous unless one file is named after the module)."""

    def __init__(self, tiers):
        self.tiers = [[Path(f) for f in t] for t in tiers]
        self._txt = {}

    def text(self, f):
        if f not in self._txt:
            self._txt[f] = _nocomment(f.read_text(errors="replace"))
        return self._txt[f]

    def module(self, name):
        pat = re.compile(rf"(?m)^\s*module\s+{name}\b")
        for tier in self.tiers:
            hits = [(f, m) for f in tier for m in [pat.search(self.text(f))] if m]
            if not hits:
                continue
            if len(hits) > 1:
                named = [h for h in hits if h[0].stem == name]
                if len(named) != 1:
                    raise RuleError(f"module {name} defined in {sorted(str(f) for f, _ in hits)} (ambiguous source)")
                hits = named
            f, m = hits[0]
            t = self.text(f)
            end = t.find("endmodule", m.end())
            src = t[m.end():end if end > 0 else len(t)]
            k = re.match(r"\s*#\s*\(", src)
            header, body = ("", src)
            if k:
                header, e = _paren(src, k.end() - 1)
                body = src[e:]
            return dict(file=f, header=header, body=body)
        return None


def _hdr_default(header, p):
    m = re.search(rf"\b{p}\s*=\s*(\d+)", header)
    return int(m.group(1)) if m else None


def _insts(body, mod_re):
    """[(module, instance, {param: expr})] of instances of mod_re in a module body"""
    out = []
    for m in re.finditer(rf"(?<![\w.$])({mod_re})\b\s*", body):
        i, ps = m.end(), {}
        if body[i:i + 1] == "#":
            k = body.index("(", i)
            plist, i = _paren(body, k)
            ps = {a: b.strip() for a, b in re.findall(r"\.(\w+)\s*\(((?:[^()]|\([^()]*\))*)\)", plist)}
        n = re.match(r"\s*(\\?[\w\[\]\.$]+)\s*\(", body[i:])
        if n:
            out.append((m.group(1), n.group(1), ps))
    return out


def _pc_walk(idx, master):
    """effective CORE_CLOCK of a PC master's controller: follow KV_PC_CHAIN from the master's u_pc down to the timing core;
    each level takes the instance's .CORE_CLOCK (literal, or the forwarded parent value) or else the child's default."""
    d = idx.module(master)
    if d is None:
        raise RuleError(f"PC master {master}: source not found (BIND_DIR/rtl, asbuilt_sources.json, {KV_PC_SRC_DIRS})")
    env, cur, trail, n_upc = _hdr_default(d["header"], "CORE_CLOCK"), master, [], None
    for k, nxt in enumerate(KV_PC_CHAIN):
        ins = _insts(d["body"], nxt)
        if not ins:
            if k < 2:
                raise RuleError(f"{cur}: no {nxt} instance (PC controller chain broken at level {k})")
            trail.append(dict(module=cur, stop=f"no {nxt} instance"))
            break
        if k == 0:
            n_upc = len(ins)
        got = set()
        for mod, inst, ps in ins:
            e = ps.get("CORE_CLOCK")
            if e is None:
                v = None
            elif re.fullmatch(r"\d+", e):
                v = int(e)
            elif e == "CORE_CLOCK":
                if env is None:
                    raise RuleError(f"{cur}.{inst}: forwards CORE_CLOCK but {cur} does not declare it")
                v = env
            else:
                raise RuleError(f"{cur}.{inst}: CORE_CLOCK({e}) not a literal / forward")
            got.add((mod, v, e))
        if len(got) != 1:
            raise RuleError(f"{cur}: {nxt} instances differ {sorted(got, key=str)}")
        mod, v, e = got.pop()
        cd = idx.module(mod)
        if cd is None:
            trail.append(dict(module=cur, child=mod, set=e, CORE_CLOCK=v, stop="child source not found"))
            env = v
            break
        cdef = _hdr_default(cd["header"], "CORE_CLOCK")
        if v is not None and cdef is None and "CORE_CLOCK" not in cd["header"]:
            raise RuleError(f"{cur}: sets CORE_CLOCK on {mod}, which does not declare it")
        env = v if v is not None else cdef
        trail.append(dict(module=cur, child=mod, set=e, CORE_CLOCK=env, child_declares=cdef is not None or v is not None))
        d, cur = cd, mod
    return env, trail, n_upc


def _pc_timing_table(src_root):
    """{profile: {param: cycles}} evaluated from the RTL formulas (KV_PC_TIMING_RTL) + the source files"""
    tab, files = {0: {}, 1: {}}, {}
    for rel, pre in KV_PC_TIMING_RTL:
        f = Path(src_root) / rel
        if not f.exists():
            raise RuleError(f"{rel}: not in --src-root {src_root} (PC timing formulas)")
        t = _nocomment(f.read_text())
        files[rel] = hashlib.sha256(f.read_bytes()).hexdigest()[:16]
        n = 0
        for m in re.finditer(rf"(?<![\w])\.?({pre})\s*[=(]\s*CORE_CLOCK\s*\?\s*(.+?)\s*:\s*(\d+)\s*[,)\n]", t):
            expr = m.group(2)
            if not re.fullmatch(r"[\d\s()+\-*/]+", expr):
                raise RuleError(f"{rel} {m.group(1)}: formula {expr!r} not integer arithmetic")
            v1, v0 = eval(expr.replace("/", "//")), int(m.group(3))      # noqa: S307 (digits and operators only)
            for p, v in ((1, v1), (0, v0)):
                if tab[p].get(m.group(1), v) != v:
                    raise RuleError(f"{rel} {m.group(1)}: two formulas ({tab[p][m.group(1)]} vs {v})")
                tab[p][m.group(1)] = v
            n += 1
        if not n:
            raise RuleError(f"{rel}: no CORE_CLOCK ? : formula for {pre}")
    return tab, files


def _pc_sources(B, src_root):
    """SV file tiers for master / chain lookup: BIND_DIR/rtl, the bind's asbuilt_sources.json files mapped into
    --src-root (repo-relative tail rtl/... or physical/...), then KV_PC_SRC_DIRS under --src-root"""
    t0 = sorted((B.dir / "rtl").glob("*.sv")) + sorted((B.dir / "rtl").glob("*.v"))
    t1, unmapped = [], []
    s = _load(B.dir / "asbuilt_sources.json") or {}
    for p in list(s.get("full") or []) + list(s.get("lib") or []):
        parts = Path(p).parts
        q = next((Path(src_root).joinpath(*parts[i:]) for i, x in enumerate(parts) if x in ("rtl", "physical")
                  and Path(src_root).joinpath(*parts[i:]).exists()), None)
        if q is None and (B.dir / Path(p).name).exists():
            q = B.dir / Path(p).name
        (t1.append(q) if q else unmapped.append(p))
    t2 = [f for d in KV_PC_SRC_DIRS for f in sorted((Path(src_root) / d).glob("*.sv"))]
    return [t0, t1, t2], unmapped


def _image_profile(d):
    """the controller profile a compiled KV boot image records: static.json phase ticks, compile.env / RECIPE flags"""
    d, rec = Path(d), {}
    sj = _load(d / "static.json")
    if sj and sj.get("ticks"):
        t = list(sj["ticks"])
        rec["static.json ticks"] = 1 if t == [625, 625] else 0 if t == [625, 768] else f"unknown {t}"
    for n in ("compile.env", "RECIPE", "README.md", "README.txt"):
        f = d / n
        if f.exists():
            t = f.read_text(errors="replace")
            m = re.search(r"OT_KV_CONTROLLER_CORE=[\"']?(\d)", t)
            if m:
                rec[f"{n} OT_KV_CONTROLLER_CORE"] = int(m.group(1))
            elif n == "RECIPE" and "run_mu833.sh" in t:
                rec["RECIPE run_mu833.sh (exports OT_KV_CONTROLLER_CORE=1)"] = 1
    return rec


def kv_pc833(o, src_root, kv_image=None):
    B, g = o.B, "pc833"
    tab, tfiles = _pc_timing_table(src_root)
    # 1. the bound die's PC masters
    prof, inputs = None, {}
    if B is None or not (B.dir / "rtl").is_dir():
        o.pending("PC_CORE_CLOCK", "rtl", "bound RTL not in BIND_DIR (bus_groups-only copy): the PC masters' CORE_CLOCK "
                  "cannot be read; run on the bind output dir with rtl/ + asbuilt_sources.json", group=g)
    else:
        tiers, unmapped = _pc_sources(B, src_root)
        idx = SvIndex(tiers)
        parts, top = {}, defaultdict(int)
        for f in tiers[0]:
            t = idx.text(f)
            mods = re.findall(r"(?m)^\s*module\s+(\w+)", t)
            for m in re.finditer(rf"(?m)^\s*({KV_PC_MASTER})\s+(?:#\s*\([^;]*?\)\s*)?(\w+)\s*\(", t):
                parts.setdefault(mods[0] if mods else f.stem, defaultdict(int))[m.group(1)] += 1
        for f in tiers[0]:
            t = idx.text(f)
            for p in parts:
                top[p] += len(re.findall(rf"(?m)^\s*{p}\s+(?:#\s*\(|\\?[A-Za-z_])", t))
        if not parts:
            raise RuleError(f"no PC master instance ({KV_PC_MASTER}) in BIND_DIR/rtl")
        masters = sorted({m for v in parts.values() for m in v})
        per, die_pcs = {}, defaultdict(int)
        for m in masters:
            v, trail, n_upc = _pc_walk(idx, m)
            src = idx.module(m)["file"]
            try:
                src = str(Path(src).resolve().relative_to(Path(src_root).resolve()))
            except ValueError:
                src = str(Path(src).relative_to(B.dir)) if str(src).startswith(str(B.dir)) else str(src)
            n_die = sum(top[p] * c[m] for p, c in parts.items() if m in c)
            die_pcs[v] += n_die
            per[m] = dict(CORE_CLOCK=v, profile=KV_PC_PROFILE.get(v, {}).get("name", f"CORE_CLOCK={v}"), file=src,
                          u_pc=n_upc, die_instances=n_die, chain=[f"{t_['module']}->{t_.get('child', t_.get('stop'))}"
                                                                  f"[{t_.get('set')}]={t_.get('CORE_CLOCK')}" for t_ in trail])
        vals = {p["CORE_CLOCK"] for p in per.values()}
        prof = vals.pop() if len(vals) == 1 else None
        inputs = dict(masters=per, partitions={p: dict(instances=top[p], masters=dict(c)) for p, c in sorted(parts.items())},
                      die_pcs={str(k): v for k, v in die_pcs.items()}, unmapped_sources=len(unmapped))
        legacy = sorted(m for m, p in per.items() if p["CORE_CLOCK"] != 1)
        o.add("PC_CORE_CLOCK", {m: p["CORE_CLOCK"] for m, p in per.items()}, "rtl",
              "effective CORE_CLOCK of every PC master's u_pc controller chain (qkd_kvs_pc* -> u_pc fan_nc_b(_head_p) -> u_pce "
              "-> u_path -> u_ctrl -> u_sched -> u_ctl -> timing core); the 833-ps KV die needs 1 on every PC "
              "(kvspc_core_clock.py)", inputs, group=g, status="OK" if not legacy else "ERROR",
              note=None if not legacy else (f"{'MIXED' if prof is None else 'LEGACY'} PC controller: {legacy} run the "
                                            f"CORE_CLOCK=0 1024-ps timing on {sum(per[m]['die_instances'] for m in legacy)} "
                                            f"PCs of the bound die (die PCs by CORE_CLOCK {inputs['die_pcs']})"))
        o.add("PC_CONTROLLER_PROFILE", KV_PC_PROFILE[prof]["name"] if prof in KV_PC_PROFILE else "mixed", "rtl",
              "one controller profile on the die: common833 (CORE_CLOCK=1) / legacy1024 (0)", group=g,
              status="OK" if prof == 1 else "ERROR")
    # 2. the controller constants the boot compiler / token schedule must use (kind compiler), from the RTL formulas
    use = prof if prof in (0, 1) else 1
    bad = {p: {k: (tab[p].get(k), v) for k, v in KV_PC_REPRICE[p].items() if tab[p].get(k) != v} for p in (0, 1)}
    for k in sorted(KV_PC_REPRICE[use]):
        o.add(f"PC_{k}", tab[use].get(k), "compiler", f"RTL CORE_CLOCK={use} formula ({', '.join(tfiles)}) = PATH-KV-PC833 "
              f"reprice {KV_PC_REPRICE[use][k]}", group=g, status="OK" if tab[use].get(k) == KV_PC_REPRICE[use][k] else "ERROR",
              note=None if prof in (0, 1) else "die profile not uniform: 833 values shown")
    o.add("PC_PHASE_TICKS", KV_PC_PROFILE[use]["phase_ticks"], "compiler", "kv_static_programme CORE_U/HBM_U (625/625 = "
          "OT_KV_CONTROLLER_CORE=1 one clock tree; 625/768 legacy)", dict(controller_ps=KV_PC_PROFILE[use]["controller_ps"],
                                                                            rtl_sha=tfiles), group=g)
    if bad[0] or bad[1]:
        o.error("PC_TIMING_TABLE", "compiler", f"RTL formulas != PATH-KV-PC833 reprice table: {bad}", group=g)
    # 3. the boot image's own record of its controller profile
    if kv_image:
        rec = _image_profile(kv_image)
        iv = set(rec.values())
        if not rec:
            o.add("PC_IMAGE_PROFILE", None, "boot", "image records no controller profile (static.json ticks / compile.env / "
                  "RECIPE)", dict(image=str(kv_image)), group=g, status="WARN")
        else:
            ip = iv.pop() if len(iv) == 1 else None
            ok = ip in (0, 1) and ip == prof
            o.add("PC_IMAGE_PROFILE", KV_PC_PROFILE[ip]["name"] if ip in KV_PC_PROFILE else f"inconsistent {rec}", "boot",
                  "compiled boot image controller profile must equal the bound die's (an 833 image on a legacy PC master, "
                  "or the reverse, lands HBM returns at the wrong edges)", dict(image=str(kv_image), records=rec,
                                                                               bound=inputs.get("die_pcs")), group=g,
                  status="OK" if ok else ("PENDING" if B is None or not (B.dir / "rtl").is_dir() else "ERROR"),
                  note=None if ok else f"image {rec} vs bound die profile "
                                       f"{KV_PC_PROFILE[prof]['name'] if prof in KV_PC_PROFILE else 'mixed / unread'}")


# ============================================================================================================ HBM
def hbm_rules(o, src_root, hbm_tools):
    B = o.B
    # leaf-split shifts: fixed per bound twin (leaf property, benched lock-step)
    ls = None
    for cand in [hbm_tools, Path(src_root) / "tools" / "hbm_static", REPO / "tools" / "hbm_static"]:
        if cand and (Path(cand) / "leaf_split_latency.py").exists():
            sys.path.insert(0, str(cand))
            import leaf_split_latency as ls
            break
    if ls is None:
        o.pending("LEAF_SPLIT_SHIFTS", "compiler", "tools/hbm_static/leaf_split_latency.py not found (claude/hbm-p6-cmp-1023)",
                  group="leaf_split")
    else:
        twins = {"sfu": r"ot_hgi_sfu_core_split3_sp2", "su": r"ot_hbm_su_static_pgslice_lg_s\b",
                 "hc": r"ot_hbm_hc_root_static_s|tail_unit_static_s", "coll": r"ot_hgi_coll_reduce_static_pr|coll_q2_hard_v8g_s",
                 "tkm": r"ot_hgi_coll_tkm_static_p"}
        text = ""
        if B and (B.dir / "rtl").is_dir():
            text = " ".join(f.read_text(errors="replace") for f in (B.dir / "rtl").glob("*.sv"))
        bound = {u: bool(re.search(p, text)) for u, p in twins.items()} if text else None
        sh = {}
        for k, (e, where, src) in ls.SHIFTS.items():
            u = k.split("_")[0]
            on = bound.get(u) if bound is not None else None
            sh[k] = dict(edges=e if on else 0, edges_if_bound=e, twin_bound=on, where=where)
        o.add("LEAF_SPLIT_SHIFTS", sh, "compiler", "leaf_split_latency.SHIFTS for the twins bound in this top (0 when the "
              "pinned unit is bound); compilers: OT_HBM_LEAF_SPLIT=1 iff any twin_bound", group="leaf_split",
              status="OK" if bound is not None else "PENDING")
        o.add("OT_HBM_LEAF_SPLIT", int(any(v["twin_bound"] for v in sh.values())) if bound is not None else None,
              "compiler", "1 iff the bound top instantiates a leaf-split twin", group="leaf_split",
              status="OK" if bound is not None else "PENDING")
    if B is None:
        o.pending("BANK_CLIENT_RT", "rtl", "no HBM bound top yet (BINDER4 d4g bind running)", group="l12")
        return
    # bank-client round trips (d4g_bank_latency RULES, l12 budget law) on landed depths
    sys.path.insert(0, str(Path(src_root) / "tools" / "hbm_die_v16"))
    try:
        import d4g_bank_latency as BL
    except ImportError as e:
        o.pending("BANK_CLIENT_RT", "rtl", f"d4g_bank_latency not importable: {e}", group="l12")
        return
    # DIE-HBM-92-LCHK F3 (fail closed): clients and banks come from the as-built leaf map (paths = bus_groups names),
    # never from "module #(" in the bound RTL; a die whose as-built holds a RULES module is never PENDING.
    import latency_consumers as LC
    leaves = B.leaves()
    if leaves is None:
        txt = " ".join(f.read_text(errors="replace") for f in (B.dir / "rtl").glob("*.sv")) if (B.dir / "rtl").is_dir() else ""
        hit = sorted(m for m in BL.RULES if re.search(rf"\b{re.escape(m)}\b", txt))
        if hit:
            o.error("BANK_CLIENT_RT", "rtl", f"bound RTL names d4g RULES modules {hit[:6]} but the bind dir has no as-built "
                    "leaf map (asbuilt.json / '// as-built' comments): the round trips cannot be checked", group="l12")
        else:
            o.pending("BANK_CLIENT_RT", "rtl", "no as-built leaf map and no RULES module in the bound RTL", group="l12")
        return
    banks = {p: v for p, v in leaves.items() if v["module"] in BL.BANK_PIN}
    clients = {p: v for p, v in leaves.items() if v["module"] in BL.RULES}
    ap = B.applied()
    res, bad, unres = {}, [], []
    for inst, c in sorted(clients.items()):
        # RULES rows: (request port, kind, param, RTL default, ref value, ref round trip, why)
        for port, kind, param, dflt, ref, ref_rt, why in BL.RULES[c["module"]]:
            back = (re.sub(r"wq(\d*)$", r"(w_done|wq_done)\1", port) + "|" + port + "_done") if kind == "wr" else \
                re.sub(r"([rp])q(\d*)$", lambda x: ("rr" if x.group(1) == "r" else "pr") + x.group(2), port)
            reqs = B.members(source=rf"^{re.escape(inst)}\.{port}\d*$")
            if not reqs:
                continue                        # request leg inside one partition: the as-built value holds
            hook = (inst, param) in ap
            have = ap[(inst, param)][1] if hook else c["params"].get(param, dflt)
            other = sorted({m["sink"] for m in reqs if m["sink"] not in banks})
            if other and not hook:
                unres.append(f"{inst}.{param} ({c['module']}) request {port} lands on non-bank leaf {other[:3]}")
                continue
            rts = {}
            for m in reqs:
                bk = banks.get(m["sink"])
                if not bk:
                    continue
                rr = B.members(source=rf"^{re.escape(m['sink'])}\.", sink=rf"^{re.escape(inst)}$", port=rf"^({back})$")
                pin = BL.BANK_PIN.get(bk["module"], 0)
                rts[m["sink"]] = (BL.BANK_WR if kind == "wr" else BL.BANK_RD) + pin + m["landed"] + \
                    (max(x["landed"] for x in rr) if rr else 0)
            if not rts:
                continue
            want = ref + max(rts.values()) - ref_rt
            row = dict(value=want, bound=have, hook=hook, per_bank={b: ref + v - ref_rt for b, v in rts.items()},
                       equal=len(set(rts.values())) == 1, module=c["module"])
            if (c["module"], param) not in BL.VECTOR_OK and LC._int(have) != want:
                row["mismatch"] = f"bound {param}={have}, l12 law {want}"
                bad.append(f"{inst}.{param} bound {have} != {want}")
            res[f"{inst}.{param}"] = row
    if unres:
        o.error("BANK_CLIENT_UNRESOLVED", "rtl", f"{len(unres)} RULES client legs cross to a non-bank leaf and no param_regen "
                f"hook regenerated them (the l12 law cannot derive them here; tools/die_plan/latency_consumers.py): "
                + "; ".join(unres[:8]), group="l12")
    r = o.add("BANK_CLIENT_RT", res, "rtl", "param = ref + RT - ref_rt; RT_b = BANK + PIN + D(rq->bank) + D(bank->rr) "
              "(d4g_bank_latency.py l12 law; SCALAR = max over banks + pads, VECTOR = per bank); bound value = the hook's "
              "or the as-built leaf's", group="l12", status="MISMATCH" if bad else "OK",
              note=None if clients else "no d4g RULES client in the as-built leaf map")
    if bad:
        r["mismatch"] = f"{len(bad)} bound values differ from the l12 law: " + "; ".join(bad[:10])


# ============================================================================================================ S81
def s81_rules(o):
    B = o.B
    if B is None:
        for k in ("FRAME_CAL_LANE_DELTA", "BF_RETURN_DELTA"):
            o.pending(k, "compiler", "no S81 bound top yet (BINDER4-S81 bind on plan v4.6/v4.7 running)", group="frame")
        return
    cls, bf, unpl = defaultdict(dict), {}, []
    for b in B.buses:
        if not b.get("lane"):
            unpl.append(f"{b['src']}->{b['dst']} {b['bus_out']}->{b['bus_in']}")
            continue
        c = re.match(r"[A-Za-z]+", b["lane"]).group(0)
        row = dict(asbuilt=b["asbuilt_stages"], bound=b["bound_stages"], delta=b["bound_stages"] - b["asbuilt_stages"][1],
                   src=b["src"], dst=b["dst"])
        cls[c][b["lane"]] = row
        if re.search(r"(^|[._])bf|bf_ret|\.ret", " ".join(b["leaves"])):
            bf[b["lane"]] = row
    o.add("FRAME_CAL_LANE_DELTA", {c: dict(sorted(v.items())) for c, v in sorted(cls.items())}, "compiler",
          "per crossing lane (class = alphabetic plan lane prefix: x, xo, rt, fi, up, dn, attn, coll, ...): bound stages and delta vs the as-built max = the frame calendar's "
          "LANE_LANDING_CYCLES / per-crossing die-lane term (TOKi-PRICE price_s81_plan_lat.py hooks)", group="frame",
          note=f"{len(unpl)} buses ride no plan lane: {unpl[:5]}" if unpl else None, status="OK" if not unpl else "WARN")
    o.add("BF_RETURN_DELTA", bf, "compiler", "BF return lanes (leaves bf*/ret) bound vs as-built (frame_schedule.py BF "
          "return edges; anchor = S81-P8 measured LP calendar)", group="frame", status="OK" if bf else "PENDING")


# constants the bound RTL must carry (module regex, parameter): checked on BIND_DIR/rtl by Out.rtl_check
RTL_CHECK = {
    "qwen_compute": [("COLL_LS", r"qfd_io_collective_static\w*", "LS")],
    "qwen_kvsys": [("RESPONSE_LAT", r"qkd_ectl3_kiss_st\w*", "RESPONSE_LAT"), ("QK_ISSUE_AGE", r"qkd_ectl3_kiss_st\w*", "QK_ISSUE_AGE"),
                   ("AP_OFS", r"qkd_ahub_static_dw\w*", "AP_OFS"), ("FR_OFS", r"qkd_ahub_static_dw\w*", "FR_OFS"),
                   ("KVN_A0", r"qkd_seq_core_static_s\w*", "KVN_A0"), ("TRUNK_D", r"ot_qwen_tp8_pv_wide_ctl_tbf\w*", "TRUNK_D"),
                   ("FLAG_D", r"ot_qwen_tp8_pv_wide_ctl_tbf\w*", "FLAG_D"),
                   ("FLAG_D_pvw_0", r"ot_qwen_tp8_pv_wide_ctl_tbf\w*", "FLAG_D", r"pvw_0__u_ctl$"),
                   ("FLAG_D_pvw_1", r"ot_qwen_tp8_pv_wide_ctl_tbf\w*", "FLAG_D", r"pvw_1__u_ctl$"),
                   ("D2D_TXDP_K", r"qkd_d2d_static\w*", "TXDP")],
}


# ============================================================================================================ emit
def _sv_name(n):
    return re.sub(r"\W", "_", n).upper()


def sv_package(die, doc):
    pk = f"{die}_sched_pkg"
    L = [f"// GENERATED by tools/die_plan/regen_constants.py --die {die} --bound {doc['bound']} (do not edit)",
         f"// bound top sha {doc.get('bound_sha')}; verdict {doc['verdict']}",
         f"package {pk};"]
    for n, r in doc["constants"].items():
        v = r.get("sv_literal", r["value"])
        if r["status"] in ("PENDING", "ERROR") or v is None:
            L.append(f"  // {n}: {r['status']} {str(r['formula'])[:100]}")
            continue
        if isinstance(v, bool):
            v = int(v)
        if isinstance(v, int):
            L.append(f"  localparam int {_sv_name(n)} = {v};")
        elif isinstance(v, str) and re.fullmatch(r"\d+'[bhd][0-9a-fA-F_]+", v):
            w = int(v.split("'")[0])
            L.append(f"  localparam logic [{w - 1}:0] {_sv_name(n)} = {v};")
        elif isinstance(v, str) and re.fullmatch(r"\d+(,\d+)+", v):
            L.append(f"  localparam int {_sv_name(n)} [{v.count(',') + 1}] = '{{{v.replace(',', ', ')}}};")
        elif isinstance(v, list) and v and all(isinstance(x, int) for x in v):
            L.append(f"  localparam int {_sv_name(n)} [{len(v)}] = '{{{', '.join(str(x) for x in v)}}};")
        else:
            L.append(f"  // {n}: table (see JSON)")
    L.append(f"endpackage : {pk}")
    return "\n".join(L) + "\n"


def run(die, bound, src_root=REPO, hbm_tools=None, peer=None, kv_image=None):
    B = Bound(bound) if bound else None
    o = Out(die, B)
    if die == "qwen_compute":
        o.rule("coll", qc_coll, src_root)
        o.rule("treq", qc_treq)
        o.rule("xfill", qc_xfill)
        o.rule("embed", qc_embed)
        o.rule("xdie", qc_seam)
    elif die == "qwen_kvsys":
        o.rule("ectl", kv_ectl)
        o.rule("ahub", kv_ahub)
        o.rule("pv", kv_pv_trunk)
        o.rule("vport", kv_vport)
        o.rule("prog", kv_prog)
        o.rule("xdie", kv_seam)
        o.rule("pc833", kv_pc833, src_root, kv_image)
    elif die == "hbm":
        o.rule("hbm", hbm_rules, src_root, hbm_tools)
    elif die == "s81":
        o.rule("s81", s81_rules)
    else:
        raise SystemExit(f"unknown die {die}")
    if peer:      # pair seam: the full --die-stages string for the d2d calendar image
        po = run({"qwen_compute": "qwen_kvsys", "qwen_kvsys": "qwen_compute"}[die], peer, src_root)
        po.pop("_bound_obj", None)
        mine = o.c
        theirs = po["constants"]
        cs = (mine if die == "qwen_compute" else theirs).get("XDIE_SEAM_C", {}).get("value")
        ks = (theirs if die == "qwen_compute" else mine).get("XDIE_SEAM_K", {}).get("value")
        if die == "qwen_compute" and theirs.get("D2D_KV_TX_LAT", {}).get("status") == "OK":
            t = theirs["D2D_KV_TX_LAT"]
            o.add("D2D_KV_TX_LAT", t["value"], "compiler", "from the KV peer bound top (--peer): " + t["formula"],
                  dict(t["inputs"], peer=str(peer)), group="xdie", note=t.get("note"))
            k = theirs["D2D_TXDP_K"]
            r = o.add("D2D_TXDP_K", k["value"], "compiler", "pair image KV TXDP from the KV peer bound top", dict(peer=str(peer)),
                      group="xdie")
            r["sv_literal"] = k.get("sv_literal")
        if cs and ks:
            o.add("XDIE_DIE_STAGES", f"{cs}/{ks}", "compiler", "D2D_DIE_STAGES for tools/qwen_split/d2d_cal_image_production.sh "
                  "(pair calendar image; both dies bind its TXDP)", dict(peer=str(peer)), group="xdie")
    if B:
        o.crosscheck()
        o.rtl_check(RTL_CHECK.get(die, []))
    rec = {}
    if B and die == "qwen_kvsys" and o.c.get("XDIE_SEAM_K", {}).get("value"):
        bg = next((str(B.dir / f) for f in ("bus_groups.json", "bus_groups.json.gz") if (B.dir / f).exists()), None)
        rec["kv_boot_image"] = (f"S=<scratch>/boot BG={bg} KST={o.c['XDIE_SEAM_K']['value']} "
                                "bash physical/die_plan/qwen_kvsys/boot_v36/run.sh   # KV-P6-BOOT generator (claude/kv-p6-boot-1023)")
    ds = o.c.get("XDIE_DIE_STAGES", {}).get("value")
    if ds:
        rec["xdie_pair_image"] = (f"D2D_DIE_STAGES={ds} D2D_MU=1 D2D_EMB_WINDOW=595 D2D_ATTN_TX_SHIFT=1 D2D_STATUS_DELAY=213 "
                                  "bash tools/qwen_split/d2d_cal_image_production.sh <out>   # both dies bind its TXDP")
    if die == "qwen_compute" and o.c.get("COLL_BENCH_ARGS", {}).get("value"):
        rec["tp8_bench"] = f"tp8 / tp8_mu link benches: {o.c['COLL_BENCH_ARGS']['value']} (LS {o.c['COLL_LS']['value']})"
    doc = dict(schema=SCHEMA, die=die, bound=str(bound) if bound else None, bound_sha=B.top_sha() if B else None,
               generator="tools/die_plan/regen_constants.py", bind_hook=B.param_regen.get("file") if B else None,
               verdict=o.verdict(), constants=o.c, recipes=rec)
    doc["_bound_obj"] = B
    return doc


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--die", required=True, choices=["qwen_compute", "qwen_kvsys", "hbm", "s81"])
    ap.add_argument("--bound", help="bind output dir (tools/die_plan/bind.py --out); omit = no bound top yet (PENDING)")
    ap.add_argument("--peer", help="the other die's bind dir (Qwen compute <-> KV) -> XDIE_DIE_STAGES")
    ap.add_argument("--out-json", type=Path)
    ap.add_argument("--out-sv", type=Path)
    ap.add_argument("--expect", type=Path, help="JSON {name: value} hand values of record; any difference -> exit 1")
    ap.add_argument("--src-root", type=Path, default=REPO, help="repo tree with tools/qwen_split + rtl (coll RTL defaults)")
    ap.add_argument("--hbm-tools", type=Path, help="dir with leaf_split_latency.py (default: <src-root>/tools/hbm_static)")
    ap.add_argument("--kv-image", type=Path, help="qwen_kvsys: compiled KV boot image dir (static.json / compile.env / "
                    "RECIPE) whose controller profile must equal the bound die's PC masters (pc833 PC_IMAGE_PROFILE)")
    ap.add_argument("--write-fixture", type=Path, help="write the members this run read as a small test fixture")
    a = ap.parse_args(argv)
    doc = run(a.die, a.bound, a.src_root, a.hbm_tools, a.peer, a.kv_image)
    B = doc.pop("_bound_obj")
    rc = 0
    if a.expect:
        exp = json.loads(a.expect.read_text())
        diffs = {k: dict(expect=v, got=doc["constants"].get(k, {}).get("value")) for k, v in exp.items()
                 if not k.startswith("_") and doc["constants"].get(k, {}).get("value") != v}
        doc["expect"] = dict(file=str(a.expect), diffs=diffs, pass_=not diffs)
        rc |= bool(diffs)
    if a.write_fixture and B:
        B.write_fixture(a.write_fixture)
    js = json.dumps(doc, indent=1, default=str) + "\n"
    if a.out_json:
        a.out_json.parent.mkdir(parents=True, exist_ok=True)
        a.out_json.write_text(js)
    if a.out_sv:
        a.out_sv.parent.mkdir(parents=True, exist_ok=True)
        a.out_sv.write_text(sv_package(a.die, doc))
    for n, r in doc["constants"].items():
        v = r.get("sv_literal", r["value"])
        s = json.dumps(v, default=str)
        print(f"[{r['status']:8s}] {r.get('group') or '':10s} {n:22s} {s[:100]}" +
              (f"  !! {r['mismatch']}" if r.get("mismatch") else "") + (f"  ({r['formula'][:120]})" if r["status"] in ("ERROR", "PENDING") else ""))
    bad = {k: v for k, v in doc["verdict"].items() if k in ("ERROR", "MISMATCH")}
    print(f"REGEN_CONSTANTS {a.die} {'FAIL' if bad or rc else 'PASS'} {doc['verdict']}" +
          (f" expect_diffs={doc['expect']['diffs']}" if a.expect and doc['expect']['diffs'] else ""))
    return 1 if (bad or rc) else 0


if __name__ == "__main__":
    sys.exit(main())
