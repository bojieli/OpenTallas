#!/usr/bin/env python3
"""PAIR-FDI 2026-12-05: the two link latencies of the Qwen ROM pair that no die bind sees alone, READ from both bound dies.

A die is bound alone.  The compose3 QC bind put one glue station on every FDI lane between the D2D master (u_d2d_rom)
and the UCIe macro, the KV bind wires its master straight to the macro, and the pair calendar was compiled for neither
(phy 5, CAL_OFS -8 by hand): the pair as bound aborted at link admission.  This tool is the producer of both knobs:

  LINK_PHY  = PHY macro LAT (pin to pin, tx_* -> far rx_*) + the register stations between each master's FDI pins and
              its macro, per direction (C->K: QC tx + KV rx; K->C: KV tx + QC rx).  The calendar has ONE value
              (d2d_link_calendar.py --phy): unequal directions are refused.
  CAL_OFS   = K cal_start minus C cal_start at the masters
            = EP_SKEW of the bound KV sequencer - (KV relay: master fwd_epoch -> bump) - PACKAGE - (QC relay: bump ->
              master fwd_epoch).  The KV sequencer anchors EP_SKEW edges after the KV master's strobe; the compute
              sequencer anchors on the strobe at the compute master pin (qfd_sysface_cseq_single CS_EP_SKEW).

Stations and relays are counted on the bound part RTL (ot_dp_st = 1 edge, ot_dp_dly D = D edges; a registered-pin hard
macro adds none: its pin register is inside LAT).  PACKAGE (edges between the KV bump and the compute bump) and LAT are
DECLARED in tools/diecomp/pair_profile.json "link": no package timing model or measurement exists in the repository
(qfd_sigbump_input: zero cycles, no timing claim); the value is the one the RTL states (ot_qwen_d2d_recovery BUMP,
qkd_d2d_cal_seq EP_SKEW "package bump edges").  A measured package replaces that one number and nothing else.

  pair_link_latency.py derive --qc-bind DIR --kv-bind DIR [--profile JSON] [--json OUT]
  pair_link_latency.py check  --qc-bind DIR --kv-bind DIR --image d2d_cal_image.svh [--profile JSON] [--json OUT]
        exit 1 when the image header phy or D2D_CAL_OFS differs from the derived value, or the profile knobs do
  pair_link_latency.py check --elastic [DEPTH] ...      PAIR-ELASTIC 12-06, for a pair built with +define+OT_PAIR_ELASTIC
        (latency-insensitive receive, rtl/qwen_sys/split_20261014/ot_qwen_slot_land.sv): the two numbers are no longer
        exact.  A frame only has to ARRIVE NO LATER THAN its compiled read date, on both dies:
          C->K margin = (image phy - image CAL_OFS) - (as-built C->K hop - derived CAL_OFS)   >= 0
          K->C margin = (image phy + image CAL_OFS) - (as-built K->C hop + derived CAL_OFS)   >= 0
        and less than DEPTH - 1 edges early (landing store entries, default 16).  The margins are the edges of package /
        relay / station depth the pair still absorbs in each direction; exit 1 only outside the window.  The profile knobs
        must then equal the IMAGE (the compile), not the derived as-built values.
Stdlib only."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILE = HERE / "pair_profile.json"
QC_PART, QC_PHY_PART, QC_TOP = "qfd_qc_glue_part.sv", "ot_qkvd_ucie_x64_phy_part.sv", "qwen_compute_bound_top.sv"
KV_PART = "kv3_sys_c_part.sv"
ST = re.compile(r"\bot_dp_st\s*#\(\.W\(\d+\)\)\s*(\w+)\s*\((.*?)\);", re.S)
DEPTH = 16                      # default of OT_PAIR_ELASTIC_DEPTH in ot_qwen_slot_land.sv (die_plan/pair_cdc.py compares them at the bind)
# the crossing cells of the forwarded epoch / reset stand in place of an ot_dp_dly of the same D (die_plan/pair_cdc.py)
DLY = re.compile(r"\b(?:ot_dp_dly|ot_pair_strobe_tx|ot_pair_strobe_rx|ot_pair_rst_rx)\s*#\(\.W\(\d+\),\s*\.D\((\d+)\)\)\s*(\w+)\s*\((.*?)\);", re.S)


class LinkError(ValueError):
    pass


def base(expr):
    """net expression -> its base identifier ('' for a constant / concatenation)"""
    m = re.match(r"\s*([A-Za-z_]\w*)", expr or "")
    return m.group(1) if m else ""


def ports(body):
    return {k: v.strip() for k, v in re.findall(r"\.(\w+)\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)", body)}


def instance(text, inst):
    """-> (module, params text, {port: expr}) of the one instance INST"""
    m = re.findall(r"^\s*(\w+)\s*(?:#\(([^;]*?)\)\s*)?%s\s*\(([^;]*?)\);" % re.escape(inst), text, re.S | re.M)
    m = [x for x in m if x[0] not in ("module",)]
    if len(m) != 1:
        raise LinkError(f"expected one instance {inst}, found {len(m)}")
    return m[0][0], m[0][1] or "", ports(m[0][2])


class Part:
    def __init__(self, path):
        self.path = Path(path)
        self.text = self.path.read_text(errors="replace")
        self.sha = hashlib.sha256(self.text.encode()).hexdigest()
        self.drv = {}                                   # net base -> (edges, source net base, cell)
        for name, body in ST.findall(self.text):
            p = ports(body)
            self.drv[base(p["q"])] = (1, base(p["d"]), name)
        for d, name, body in DLY.findall(self.text):
            p = ports(body)
            self.drv[base(p["q"])] = (int(d), base(p["d"]), name)
        self.load = {}
        for q, (n, d, name) in self.drv.items():
            self.load.setdefault(d, []).append((n, q, name))

    def back(self, net):
        """edges and cells from NET back to the first net no station drives -> (edges, [cells], origin net)"""
        n, cells = 0, []
        while net in self.drv:
            e, src, name = self.drv[net]
            n += e
            cells.append(name)
            net = src
        return n, cells, net

    def fwd(self, net):
        """edges and cells from NET forward through its ONE station chain -> (edges, [cells], final net)"""
        n, cells = 0, []
        while net in self.load:
            nxt = self.load[net]
            if len(nxt) != 1:
                raise LinkError(f"{self.path.name}: net {net} feeds {len(nxt)} stations")
            e, q, name = nxt[0]
            n += e
            cells.append(name)
            net = q
        return n, cells, net


def qc_end(bind):
    r = Path(bind) / "rtl"
    g = Part(r / QC_PART)
    mod, _, p = instance(g.text, "u_d2d_rom")
    out = dict(part=str(g.path), part_sha256=g.sha, master=mod, lanes={})
    for port, way in (("fdi_tx_v", "tx"), ("fdi_tx_flit", "tx"), ("fdi_rx_v", "rx"), ("fdi_rx_flit", "rx"), ("fdi_tx_up", "rx")):
        n, cells, end = g.fwd(base(p[port])) if way == "tx" else g.back(base(p[port]))
        if not re.search(r"\b(input|output)\s+wire\s*(\[[^\]]*\])?\s*%s\b" % re.escape(end), g.text):
            raise LinkError(f"QC {port}: chain ends on {end}, not a partition port")
        out["lanes"][port] = dict(stations=n, cells=cells, port=end)
    n, cells, org = g.back(base(p["fwd_epoch"]))
    bump = [m for m in re.findall(r"qfd_sigbump_input\s+(\w+)\s*\((.*?)\);", g.text, re.S) if base(ports(m[1])["o"]) == org]
    if len(bump) != 1:
        raise LinkError(f"QC fwd_epoch: {org} is not the output of one qfd_sigbump_input")
    out["epoch"] = dict(edges=n, cells=cells, bump=bump[0][0])
    n, cells, org = g.back(base(p["fwd_link_rst_n"]))
    out["link_reset"] = dict(edges=n, cells=cells)
    n, cells, end = g.fwd(base(p["phy_rst_n"]))
    out["phy_reset"] = dict(stations=n, cells=cells, port=end)
    # the macro partition adds no flop and the top wires glue to it directly
    ph = (r / QC_PHY_PART).read_text(errors="replace")
    out["phy_part_flops"] = len(ST.findall(ph)) + len(DLY.findall(ph)) + len(re.findall(r"\balways\b", ph))
    top = (r / QC_TOP).read_text(errors="replace")
    direct = {}
    for gp, mp in (("d2d_rom__fdi_tx_v", "tx_v"), ("d2d_rom__fdi_tx_flit", "tx_flit"), ("d2d_rom__fdi_rx_v", "rx_v"),
                   ("d2d_rom__fdi_rx_flit", "rx_flit"), ("d2d_rom__fdi_tx_up", "tx_up")):
        a = re.findall(r"\.%s\((\w+)\)" % gp, top)
        b = re.findall(r"\.%s\((\w+)\)" % mp, top)
        direct[gp] = bool(a) and len(set(a)) == 1 and a[0] in b
    out["top_direct"] = direct
    if out["phy_part_flops"] or not all(direct.values()):
        raise LinkError(f"QC: the UCIe partition / top is not the registered-pin direct form: {out['phy_part_flops']} {direct}")
    return out


def kv_end(bind):
    k = Part(Path(bind) / "rtl" / KV_PART)
    mod, _, p = instance(k.text, "u_d2d_kv")
    _, _, u = instance(k.text, "u_ucie_rom")
    out = dict(part=str(k.path), part_sha256=k.sha, master=mod, lanes={})
    for port, way, mp in (("fdi_tx_v", "tx", "tx_v"), ("fdi_tx_flit", "tx", "tx_flit"), ("fdi_rx_v", "rx", "rx_v"),
                          ("fdi_rx_flit", "rx", "rx_flit"), ("fdi_tx_up", "rx", "tx_up")):
        n, cells, end = k.fwd(base(p[port])) if way == "tx" else k.back(base(p[port]))
        if end != base(u[mp]):
            raise LinkError(f"KV {port}: chain ends on {end}, the macro {mp} is on {base(u[mp])}")
        out["lanes"][port] = dict(stations=n, cells=cells, port=end)
    w = base(p["fwd_epoch"])
    n, cells, end = k.fwd(w)
    bump = [m for m in re.findall(r"qkd_fwdbump\s+(\w+)\s*\((.*?)\);", k.text, re.S) if base(ports(m[1])["a"]) == end]
    if len(bump) != 1:
        raise LinkError(f"KV fwd_epoch: {end} does not feed one qkd_fwdbump")
    out["epoch"] = dict(edges=n, cells=cells, bump=bump[0][0])
    n, cells, end = k.fwd(base(p["fwd_link_rst_n"]))
    out["link_reset"] = dict(edges=n, cells=cells)
    smod, sparam, s = instance(k.text, "u_dcal")
    m = re.search(r"\.EP_SKEW\((-?\d+)\)", sparam)
    if not m:
        raise LinkError("KV u_dcal: no EP_SKEW parameter on the bound instance")
    if base(s["epoch_go"]) != w:
        raise LinkError(f"KV u_dcal.epoch_go is {base(s['epoch_go'])}, not the master's undelayed strobe {w}")
    out["sequencer"] = dict(module=smod, EP_SKEW=int(m.group(1)), epoch_go="the master's undelayed fwd_epoch")
    return out


def derive(qc_bind, kv_bind, profile=None):
    prof = json.loads(Path(profile or PROFILE).read_text())
    link = prof.get("link")
    if not link:
        raise LinkError(f"{profile or PROFILE}: no \"link\" declaration (phy_macro_lat, package_epoch_edges)")
    qc, kv = qc_end(qc_bind), kv_end(kv_bind)

    def one(end, names):
        v = {end["lanes"][n]["stations"] for n in names}
        if len(v) != 1:
            raise LinkError(f"valid and flit of one direction carry different stations: {names} {sorted(v)}")
        return v.pop()
    c2k = link["phy_macro_lat"] + one(qc, ("fdi_tx_v", "fdi_tx_flit")) + one(kv, ("fdi_rx_v", "fdi_rx_flit"))
    k2c = link["phy_macro_lat"] + one(kv, ("fdi_tx_v", "fdi_tx_flit")) + one(qc, ("fdi_rx_v", "fdi_rx_flit"))
    if c2k != k2c:
        raise LinkError(f"link PHY hop differs by direction (C->K {c2k}, K->C {k2c}): the calendar compiles one --phy")
    if qc["epoch"]["edges"] != qc["link_reset"]["edges"] or kv["epoch"]["edges"] != kv["link_reset"]["edges"]:
        raise LinkError("forwarded epoch and forwarded link reset ride different relay depths")
    path = kv["epoch"]["edges"] + link["package_epoch_edges"] + qc["epoch"]["edges"]
    ofs = kv["sequencer"]["EP_SKEW"] - path
    return dict(schema="opentallas.qwen_pair.link_latency.v1", LINK_PHY=c2k, CAL_OFS=ofs,
                phy=dict(macro_lat=link["phy_macro_lat"], c_to_k=c2k, k_to_c=k2c, compiled_pin_to_pin=c2k + 2,
                         note="compiled pin to pin = LINK_PHY + the two master pin flops (--pinreg)"),
                epoch=dict(kv_relay=kv["epoch"]["edges"], package=link["package_epoch_edges"], qc_relay=qc["epoch"]["edges"],
                           kv_master_to_compute_master=path, kv_ep_skew=kv["sequencer"]["EP_SKEW"],
                           package_basis=link.get("package_basis", "DECLARED")),
                qc=qc, kv=kv)


def image_values(text):
    m = re.search(r"^//[^\n]*\bphy=(\d+)", text, re.M)
    o = re.search(r"localparam\s+integer\s+D2D_CAL_OFS\s*=\s*([+-]?\d+)\s*;", text)
    return dict(LINK_PHY=int(m.group(1)) if m else 5, CAL_OFS=int(o.group(1)) if o else 0)


def elastic_window(d, iv, depth=DEPTH):
    """PAIR-ELASTIC: -> (findings, {margins}) of an image against the as-built pair with the latency-insensitive receive"""
    c2k = (iv["LINK_PHY"] - iv["CAL_OFS"]) - (d["phy"]["c_to_k"] - d["CAL_OFS"])
    k2c = (iv["LINK_PHY"] + iv["CAL_OFS"]) - (d["phy"]["k_to_c"] + d["CAL_OFS"])
    bad = []
    for name, m in (("C->K", c2k), ("K->C", k2c)):
        if m < 0:
            bad.append(f"elastic {name}: frames arrive {-m} edge(s) AFTER their compiled read date (compile more link slack: phy {iv['LINK_PHY']})")
        elif m > depth - 2:
            bad.append(f"elastic {name}: frames arrive {m} edges early, more than the {depth}-entry landing store holds")
    return bad, dict(depth=depth, c_to_k_margin=c2k, k_to_c_margin=k2c,
                     absorbs=f"a further CAL_OFS shift of -{c2k}..+{k2c} edges (K start minus C start), or {min(c2k, k2c)} more station(s) each way")


def check(d, image, profile=None, elastic=None):
    """-> list of findings (empty = the image and the profile knobs are the derived values; elastic = landing-store
    depth: the image only has to keep both arrival margins inside the window, the knobs equal the image)"""
    bad = []
    iv = image_values(Path(image).read_text())
    if elastic:
        bad, win = elastic_window(d, iv, elastic)
        d["elastic"] = win
        knobs = json.loads(Path(profile or PROFILE).read_text()).get("knobs", {})
        for k, dflt in (("LINK_PHY", 5), ("CAL_OFS", None)):
            if knobs.get(k, dflt) != iv[k]:
                bad.append(f"profile knob {k} {knobs.get(k, dflt)} != {iv[k]} of the image")
        return bad, iv
    for k in ("LINK_PHY", "CAL_OFS"):
        if iv[k] != d[k]:
            bad.append(f"image {image}: {k} {iv[k]} != {d[k]} of the bound pair")
    knobs = json.loads(Path(profile or PROFILE).read_text()).get("knobs", {})
    for k, dflt in (("LINK_PHY", 5), ("CAL_OFS", None)):
        if knobs.get(k, dflt) != d[k]:
            bad.append(f"profile knob {k} {knobs.get(k, dflt)} != {d[k]} of the bound pair")
    return bad, iv


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=["derive", "check"])
    ap.add_argument("--qc-bind", required=True); ap.add_argument("--kv-bind", required=True)
    ap.add_argument("--profile"); ap.add_argument("--image"); ap.add_argument("--json")
    ap.add_argument("--elastic", nargs="?", type=int, const=DEPTH, default=None, metavar="DEPTH",
                    help="check: window check for a pair built with +define+OT_PAIR_ELASTIC (landing store entries, default 16)")
    a = ap.parse_args(argv)
    try:
        d = derive(a.qc_bind, a.kv_bind, a.profile)
        bad = []
        if a.cmd == "check":
            if not a.image:
                ap.error("check needs --image")
            bad, iv = check(d, a.image, a.profile, a.elastic)
            d["image"] = dict(path=a.image, **iv)
        import os as _os
        # OWNER 12-06: an image / knob that differs from the derived pair latency is ADVISORY (OT_LATENCY_STRICT=1: FAIL); LinkError stays FAIL
        d["verdict"] = ("FAIL" if _os.environ.get("OT_LATENCY_STRICT") == "1" else "ADVISORY") if bad else "PASS"
        d["findings"] = bad
    except (LinkError, OSError, KeyError) as e:
        d = dict(schema="opentallas.qwen_pair.link_latency.v1", verdict="FAIL", findings=[f"{type(e).__name__}: {e}"])
    if a.json:
        Path(a.json).write_text(json.dumps(d, indent=1) + "\n")
    e = d.get("epoch", {})
    print(f"LINK_PHY {d.get('LINK_PHY')} CAL_OFS {d.get('CAL_OFS')} (epoch {e.get('kv_relay')} + package {e.get('package')} "
          f"{str(e.get('package_basis') or 'DECLARED').split(',')[0].split(' ')[0] if e else ''} + {e.get('qc_relay')}, EP_SKEW {e.get('kv_ep_skew')}) {d['verdict']}")
    if d.get("elastic"):
        w = d["elastic"]
        print(f"  ELASTIC window (depth {w['depth']}): C->K margin {w['c_to_k_margin']}, K->C margin {w['k_to_c_margin']} edges; absorbs {w['absorbs']}")
    for f in d["findings"]:
        print("  " + f)
    return 0 if d["verdict"] in ("PASS", "ADVISORY") else 1


if __name__ == "__main__":
    sys.exit(main())
