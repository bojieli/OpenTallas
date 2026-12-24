"""Compose real clock-landing pins, storage bands and active monitor cohorts.

Returns a new plan and an emission sidecar. No canonical file is edited. The
reverse monitor follows the current reset wavefront and uses only actual child
inputs; split types have exact uniform hardware. Actual mapped placement,
clock export, ring-window STA and the source-bound token gate still qualify it.
"""
import copy
import hashlib
import itertools
import json
import math
import sys
from collections import Counter
from collections import defaultdict
from pathlib import Path

import clock_landings as CL
import cbc_rules as CBC
from clock_landings import STATUS_FACE_CYCLES  # same-region status face flop (DIE-S81-29): +1 boot status cycle
import reset_tree as RT
import schema as S


def _face(t, xy):
    w, h = t["outline_um"]; x, y = xy
    return min(((x,"W"),(w-x,"E"),(y,"S"),(h-y,"N")))[1]


def _scalar(t, name, direction, xy, kind, *, shift=0):
    face = _face(t, xy)
    ext = t["outline_um"][1 if face in "EW" else 0]
    at = xy[1 if face in "EW" else 0] + shift
    at = max(.432, min(ext-.432, round((at-.216)/.432)*.432+.216))
    layer = ("M8" if face in "EW" else "M9") if kind=="clock" else ("M4" if face in "EW" else "M3")
    return dict(name=name, dir=direction, width=1, kind=kind, face=face,
                window_um=[round(at-.216,6),round(at+.216,6)], layers=[layer], order="lsb_low")


# QC default observer (unchanged): the sys-face controller's two real inputs.
QC_OBSERVER=dict(module="qfd_sys_face_lctx3_wrapped",instance_suffix="u_sys_face",
                 fault_port="obs_fault",ready_port="seq_cfg_image_ready")
# ROW-18 opt-in keys of an observer row (clock_landings.observer_relay); absent = byte-identical default
_OBSERVER_KEYS=("module","instance_suffix","fault_port","ready_port")
_OBSERVER_RELAY_KEYS=("ready_relay","ready_relay_xy_um")


def _observer_row(observer):
    """The sidecar/plan observer entry: the four port keys, plus the opt-in relay keys only when the row carries them."""
    return {**{k:observer[k] for k in _OBSERVER_KEYS},**{k:observer[k] for k in _OBSERVER_RELAY_KEYS if k in observer}}


def _observer_relay_cycles(observer):
    """+1 status cycle of the ready relay on the root->consumer leg (0 without the option)."""
    if not observer:return 0
    try:return CL.OBSERVER_RELAY_CYCLES if CL.observer_relay(observer) else 0
    except CL.LandingError as e:raise ValueError(str(e))


def _bus_geom(t, bus):
    if bus in t.get("_cland_geom",{}):return t["_cland_geom"][bus]
    for b in t.get("buses",[]):
        if b["name"] == bus and "window_um" in b and "face" in b:
            return b
    for s in t.get("ft_slots",[]):
        for suffix,face,window in (("_i","in_face","in_window_um"),("_o","out_face","out_window_um")):
            if s["name"]+suffix == bus and window in s:
                return dict(name=bus,face=s[face],window_um=s[window],width=s["width"])
    raise ValueError(f"landing bus geometry missing: {bus}")


def face_crossing(t,bus,box,width):
    """DIE-QC-97: (demand, capacity) of along-face crossing tracks for a face band box of a <width>-bit bus: demand =
    bits whose pins lie outside the box's along-face span (uniform pin spread over the window); capacity = parallel
    tracks in the strip between the face and the box's near edge x FACE_CROSSING_TARGET."""
    b=_bus_geom(t,bus);lo,hi=b["window_um"];w,h=t["outline_um"];f=b["face"]
    a0,a1=(box[1],box[3]) if f in "EW" else (box[0],box[2])
    L=max(hi-lo,1e-6);out=max(0.0,min(hi,a0)-lo)+max(0.0,hi-max(lo,a1))
    demand=width*min(out,L)/L
    strip={"W":box[0],"E":w-box[2],"S":box[1],"N":h-box[3]}[f]
    cap=strip*sum(1/p for p in PARALLEL_PITCH_UM["v" if f in "EW" else "h"])*FACE_CROSSING_TARGET
    return demand,cap


def _bus_xy(t,bus):
    b=_bus_geom(t,bus);at=sum(b["window_um"])/2;w,h=t["outline_um"]
    return [0 if b["face"]=="W" else w,at] if b["face"] in "EW" else [at,0 if b["face"]=="S" else h]


def _fill_ft_windows(raw,path):
    """Materialize omitted slot-side windows from the real abutting port.

    Existing plans omit some input windows when the source side owns the
    shared seam geometry. The ring still needs that exact local face window.
    """
    P=S.Plan(raw,path);inferred=defaultdict(list)
    for pr in P.ports.values():
        for side in ("src","dst"):
            pn=pr[side]["part"]
            if pn not in P.parts:continue
            bus=pr[side]["bus"];tn=P.parts[pn]["type"]
            for slot in P.types[tn].get("ft_slots",[]):
                for suffix,fk,wk in (("_i","in_face","in_window_um"),("_o","out_face","out_window_um")):
                    if slot["name"]+suffix!=bus or wk in slot:continue
                    f=slot[fk];df=P.die_face(pn,f);x0,y0,x1,y1=P.rect(pn);lo,hi=pr["window_um"]
                    pts=([(x0 if df=="W" else x1,v) for v in (lo,hi)] if df in "EW" else
                         [(v,y0 if df=="S" else y1) for v in (lo,hi)])
                    axis=1 if f in "EW" else 0
                    vals=sorted(round(P.to_type(pn,xy)[axis],6) for xy in pts)
                    inferred[(tn,slot["name"],wk)].append(vals)
    for (tn,name,wk),vals in inferred.items():
        if any(max(abs(a-b) for a,b in zip(vals[0],v))>1e-4 for v in vals[1:]):
            raise ValueError(f"nonuniform inferred seam geometry {tn}.{name}.{wk}: {vals}")
        slot=next(s for s in raw["partition_types"][tn]["ft_slots"] if s["name"]==name)
        suffix="_i" if wk=="in_window_um" else "_o";face=slot["in_face" if suffix=="_i" else "out_face"]
        # Keep inferred information in the helper only. Adding an input window
        # to the canonical slot would also assert its internal output layer /
        # order at the seam, changing448 existing valid port contracts.
        raw["partition_types"][tn].setdefault("_cland_geom",{})[name+suffix]=dict(
            name=name+suffix,face=face,window_um=vals[0],width=slot["width"])


def _fill_port_windows(raw,path,table):
    """Type-local face/window for landing buses whose geometry lives on the PORT.

    Plans such as KV declare bus geometry only on the die-frame port (face =
    source face, destination uses the opposite face). Placed replicas may be
    mirrored/rotated (MX/MY/R180), so each endpoint is mapped back to the TYPE
    frame from the port's die window and the replica's orient. One window set
    per type: every replica carrying the bus must map to the same type-local
    window, else the compose fails (no per-instance pins on a shared type).
    Buses that already declare type geometry are left untouched.
    """
    P=S.Plan(raw,path);need=set();ports={p["id"]:p for p in raw["ports"]}
    for r in table["ports"]:
        pr=ports[r["port"]]
        for side in ("src","dst"):
            pn=pr[side]["part"]
            if pn in P.parts:need.add((P.parts[pn]["type"],pr[side]["bus"]))
    inferred=defaultdict(list)
    for pr in raw["ports"]:
        if not all(k in pr for k in ("face","window_um")):continue
        for side in ("src","dst"):
            pn=pr[side]["part"]
            if pn not in P.parts:continue
            tn=P.parts[pn]["type"];bus=pr[side]["bus"]
            if (tn,bus) not in need:continue
            t=raw["partition_types"][tn]
            if bus in t.get("_cland_geom",{}) or _has_type_geom(t,bus):continue
            df=pr["face"] if side=="src" or pr["src"]["part"]==S.DIE_PART else S.OPP[pr["face"]]
            tf=P.type_face(pn,df);x0,y0,x1,y1=P.rect(pn);lo,hi=pr["window_um"]
            pts=([(x0 if df=="W" else x1,v) for v in (lo,hi)] if df in "EW" else
                 [(v,y0 if df=="S" else y1) for v in (lo,hi)])
            axis=1 if tf in "EW" else 0
            vals=sorted(round(P.to_type(pn,xy)[axis],6) for xy in pts)
            inferred[(tn,bus)].append((tf,vals,pn))
    for (tn,bus),rows in inferred.items():
        tf,vals,_=rows[0]
        bad=[(f,v,pn) for f,v,pn in rows[1:] if f!=tf or max(abs(a-b) for a,b in zip(vals,v))>1e-4]
        if bad:raise ValueError(f"nonuniform type-local landing window {tn}.{bus}: {rows[0]} vs {bad[:3]}")
        width=next((b.get("width") for b in raw["partition_types"][tn].get("buses",[]) if b["name"]==bus),None)
        raw["partition_types"][tn].setdefault("_cland_geom",{})[bus]=dict(
            name=bus,face=tf,window_um=vals,width=width,source="port window -> type frame (orient-aware)",
            replicas=len(rows))


def _has_type_geom(t,bus):
    try:_bus_geom(t,bus);return True
    except ValueError:return False


def _hard(raw,tn):
    return bool(raw["partition_types"][tn].get("hard"))


def _reset_entry_xy(W,raw,tn):
    """Reset entry of a type: generated wavefront entry, or a hard partition's delivered-reset tap."""
    if tn in W["types"] and "in_um" in W["types"][tn]:return W["types"][tn]["in_um"]
    t=raw["partition_types"][tn]
    return list(t.get("reset",{}).get("tap_um",[t["outline_um"][0]/2,t["outline_um"][1]/2]))


def _hard_tree(entry,point,reach=405-2.16):
    """Registered monitor chain inside a hard partition's SOFT wrapper.

    The hard IP has no generated reset tree. Its landing ring sits at the
    received window (digital edge); ready/fault return to the delivered-reset
    entry (the reset-neighbour edge) through registered collector stages <=
    reach apart along the L path. Boot-time only: zero data cycles.
    """
    (ex,ey),(px,py)=entry,point;total=abs(px-ex)+abs(py-ey)
    n=max(0,math.ceil(total/reach)-1);nodes=[]
    for i in range(1,n+1):
        d=total*i/(n+1);dx=min(d,abs(px-ex));dy=d-dx
        nodes.append([round(ex+math.copysign(dx,px-ex),3),round(ey+math.copysign(dy,py-ey),3)])
    relays=[];prev="rst_root_n"
    for i,xy in enumerate(nodes):
        q=f"cland_h{i}";relays.append(dict(q=q,d=prev,xy=xy,name="u_cland_collect_"+q));prev=q
    return dict(hard=True,root=list(entry),relays=relays,n_clock_taps=0,leaf_node=prev,
                max_hop_um=round(total/(n+1),3))


def _grid_scan(w,h,obstacles,margin,px,py,area,depth,length,g=2.16,reach=405-2.16):
    """FALLBACK-S81-2 10-26: exhaustive macro-free bank search, used ONLY when the face-strip and compact-bank
    searches above find nothing.  Same legality (outline margin, no obstacle overlap, every corner within reach of the
    bus pin), same reserved area; any aspect from the face strip (depth x length) to near-square, both orientations,
    on a 2.16-um grid (prefix-sum occupancy).  Returns legal boxes (may be empty)."""
    import numpy as np
    nx,ny=int(w//g),int(h//g)
    if nx<=0 or ny<=0:return []
    occ=np.zeros((nx,ny),np.int32)
    for o in obstacles:
        i0,i1=max(0,int(math.floor(o[0]/g))),min(nx,int(math.ceil(o[2]/g)))
        j0,j1=max(0,int(math.floor(o[1]/g))),min(ny,int(math.ceil(o[3]/g)))
        if i1>i0 and j1>j0:occ[i0:i1,j0:j1]=1
    m=int(math.ceil(margin/g));occ[:m,:]=1;occ[nx-m:,:]=1;occ[:,:m]=1;occ[:,ny-m:]=1
    S=np.zeros((nx+1,ny+1),np.int64);S[1:,1:]=occ.cumsum(0).cumsum(1)
    shapes=set();a_cells=area/(g*g)
    for d in sorted({max(4,int(math.ceil(depth/g)))*k for k in (1,2,3,4,6,8)}):
        L=int(math.ceil(a_cells/d))
        if L>=4:shapes.update({(d,L),(L,d)})
    s0=int(math.ceil(math.sqrt(a_cells)));shapes.add((s0,s0))
    # PATH-S81-PD 10-26: thin long banks (4..8 rows/cols deep, any length) along a face edge or a free channel,
    # still every corner within reach and the same reserved area. Only reached when every search above failed.
    for d in range(4,9):
        L=int(math.ceil(a_cells/d))
        if L>=4:shapes.update({(d,L),(L,d)})
    out=[]
    for bw,bh in sorted(shapes):
        if bw>nx or bh>ny:continue
        blk=S[bw:,bh:]-S[:-bw,bh:]-S[bw:,:-bh]+S[:-bw,:-bh]
        ii,jj=np.nonzero(blk==0)
        if not len(ii):continue
        x0=ii*g;y0=jj*g;x1=x0+bw*g;y1=y0+bh*g
        far=np.maximum(np.maximum(abs(x0-px),abs(x1-px))+np.maximum(abs(y0-py),abs(y1-py)),0)
        ok=np.nonzero(far<=reach)[0]
        if not len(ok):continue
        k=ok[np.argmin(far[ok])]
        out.append([float(x0[k]),float(y0[k]),float(x1[k]),float(y1[k])])
    return out


BAND_RESERVE="padded"   # "padded" (default) | "live" (LAND-KV-1) | "ring_ff" (DIE-HEAD-11), opt-in via compose(band_reserve=)
BAND_MODES=("padded","live","ring_ff")
# DIE-HEAD-11 10-28 (opt-in BAND_RESERVE="ring_ff"): the band is sized from the ring FLOP COUNT x the measured mapped
# footprint per ring flop under the landing_placement.tcl reserve rule (each cell ceil(w/0.40/site) sites wide). Measured
# on the mapped count-aligned ring ot_dp_clk_landing_ca W=567 DEPTH 4 (hd_tile u_cland_i, one-entry kit 10-28): 2949
# flops, 12834 cells, body 1657.1 um2, reserved footprint 4177.4 um2 -> 1.4166 um2 per flop. The padded formula
# reserved 2636 um2 there (its 4 x 0.0729/bit non-flop term predates the CA ring, which maps ~9.9k AO/AND/INV cells),
# so the placer ran out of band rows by construction (GPL: OT_CLAND no legal site for u_ring.s_d[0][26]).
RING_FF_RESERVE_UM2=4177.4/2949
RING_FF_PACK=1.05   # row-end allowance: first-fit leaves <= one widest reserved cell (DFF 2.7 um) per row unused
# DIE-HEAD-12 10-28 (opt-in compose(band_spread=S), ring_ff only): a ring_ff band is ~99 % reserved by construction, and
# landing_placement.tcl packs the ring first-fit in netlist order, so the band runs at the reserve density whatever its
# size (hd_tile u_cland_i: 0.51 cell util / 10.8 signal pins per um2 in the band vs 0.23 die mean; 49 % of the probe GRT
# overflow inside the band +-10 um, CHECKED DIE-HEAD-11 probe). band_spread S > 1 sizes the band at S x the reserve
# (S = 2 -> ~0.5 of the reserve density) and records spread = band area / reserve; landing_place.py passes it to
# landing_placement.tcl, which widens every ring cell's reserved footprint by spread, so the ring fills the WHOLE band at
# 1/spread of the reserve density. A band that does not fit at S (macro-free, every corner within reach of the bus pin)
# steps S down by 0.05 to 1.0 (the plain ring_ff band); the grid-scan fallback is only used at 1.0.
BAND_SPREAD=1.0
# CLAND-CLASS-1 11-11 (KV kv3_hg/hgi ft0_i/ft1_i 3_3_place_gp "OT_CLAND no legal nonoverlapping row/site in reserved
# band"): the live/padded modes size a narrow band from the PRE-CA ring; landing_placement.tcl reserves every ring cell
# ceil(w/0.40/site) sites, so the band must hold the MAPPED count-aligned ring at that 40 % reserve. Measured on mapped
# netlists (cell widths from the ASAP7 LEF, reserve = sum ceil(w/0.4/0.054)*0.054*0.27):
#   KV kv3_hgi_v1 cas W=2 153 ff 739 cells 100.2 um2 -> 253.0 (band 223.9); W=16 209 ff 977 cells 130.0 -> 327.9
#   (band 261.3, the failing band); W=1057 5525 ff 23615 cells 3068.0 -> 7732.6; HEAD hd_tile ca W=567 -> 4177.4.
# ca_ring_reserve40_um2(W) = 5.36 W + 114 ceil(W/64) + 130 covers all four (0 to +0.4 %; W = plan width + epoch = RTL W).
# A ring_place "ff" band (DIE-HEAD-13: only the ring FLOPS are FIRM, the logic is left to GPL) reserves the flops only:
# ca_ring_flops(W) = 4 W + 72 ceil(W/64) + 73 (KV 153/209/5525 exact, HEAD 2949 -> 2989) x 0.729 um2 per flop
# (DFFHQNx1 1.08 um -> ceil(1.08/0.4/0.054) = 50 sites x 0.27; measured 111.5/152.4/4027.7 um2 = 0.729/flop).
# BAND_USE_MAX (compose(band_use_max=), resize_undersized_bands(use_max=)): every ring band is at least
# reserve40 x RING_FF_PACK / BAND_USE_MAX, i.e. the ring reserve uses <= BAND_USE_MAX of the band (0.5 -> cell area
# <= ~20 % of the band) whatever the band_reserve mode; a band that does not fit at 0.5 steps the use up by 0.05 to
# 1.0 (the bare reserve, the smallest band the placer can fill), then falls back to the mode area (recorded
# band_use > 1, advisory). None (module default) keeps _storage_band byte-identical for direct callers.
BAND_USE_MAX=None
# S81-CA-BAND (opt-in compose(band_clock_obstacles=True); default off = byte-identical): die clock islands and die clock-tree
# reserved sites (the svc channel taps) are band obstacles in EVERY band mode, not only ring_ff (FABLE-PD-S81-0850 lever 4c)
BAND_CLOCK_OBST=False
CA_RESERVE40=(5.36,114.0,130.0)
CA_FLOPS=(4,72,73)
FF_RESERVE40_UM2=0.729
def ca_ring_flops(width,has_epoch=True):
    wl=int(width)+int(has_epoch);a,b,c=CA_FLOPS
    return a*wl+b*math.ceil(wl/64)+c
def ca_ring_reserve40_um2(width,has_epoch=True,ring_place="all"):
    """FIRM footprint landing_placement.tcl reserves for the mapped CA ring: all cells, or the flops only (ring_place ff)"""
    if ring_place=="ff":return ca_ring_flops(width,has_epoch)*FF_RESERVE40_UM2
    wl=int(width)+int(has_epoch);a,b,c=CA_RESERVE40
    return a*wl+b*math.ceil(wl/64)+c
def band_use(width,area_um2,has_epoch=True,ring_place="all"):
    """reserved-footprint use of a ring band: ca_ring_reserve40 x RING_FF_PACK / band area (> 1: the ring cannot fit)"""
    return ca_ring_reserve40_um2(width,has_epoch,ring_place)*RING_FF_PACK/max(float(area_um2),1e-9)
# DIE-HEAD-13 10-28 (opt-in compose(band_ring="ff"), ring_ff only): the band records ring_place="ff"; landing_place.py
# emits ring:<bus>[@spread]+ff and landing_placement.tcl places only the ring FLOPS FIRM in bit-major order at the spread
# that fills the band, leaving the ring logic to global placement (DIE-HEAD-12 probe B: -97 % GRT overflow on hd_tile vs
# the ring FIRM in netlist order). Default "all" keeps every band byte-identical.
BAND_RING="all"
# DIE-QC-97 11-09 (opt-in FACE_CROSSING, on in resize_undersized_bands; compose default off = byte-identical): a face
# band slid ALONG its face away from its own pin window makes every bit outside the band's along-face span run parallel
# to the face in the strip between the face and the band.  sle_hc1__cl22c1ff36 b_hw_i (1573 bits, S pins x 4.3..276.3):
# DIE-KV-32 resize moved the band to x 108.5..380.5 (the deeper rect hit the not-yet-resized rs_n1 band), ~600 bits
# over a 17.28-um strip, GRT-0116 with 18833 overflow all in y 0..40 / x 100..360.  The crossing demand must fit the
# parallel tracks of that strip at FACE_CROSSING_TARGET (the ft_track_use target); candidates that do are taken first.
FACE_CROSSING=False
FACE_CROSSING_TARGET=0.5
# DIE-QC-97 11-10 (opt-in FACE_HOME, on only in rehome_far_bands; compose and resize_undersized_bands byte-identical): a
# face band whose pin window reaches into the 17.28-um outline margin (a corner window) has NO legal face strip, because
# the strip spans the raw window and its low end sits inside the margin; the compact-bank fallback then stops at the
# first aspect that fits, which can be a bank against ANOTHER face.  slw_st_a_v2__cl9f076a5c b_hw_ctl_hc0_i (1573 bits,
# E pins y 4.32..276.29): resized to the S-face bank [332.61,60.48,604.80,105.84] (every bit off-window); x_fw_ctl_i
# (536 bits, S pins x 476.06..568.22) then lost its own face strip and went 168.48 um north, over SRAM btb[0]:
# GRT-0116, 200 overflow, all in the 11.88-um ring strip at y 168.5..180.4.  FACE_HOME also tries the face strip over
# the window clamped into the margin (same reserved area, depth from it), nearest legal inset first.
FACE_HOME=False
FACE_HOME_FAR_UM=50.0
PARALLEL_PITCH_UM={"h":(0.039,0.048,0.064),"v":(0.036,0.048,0.064)}   # ASAP7 M2/M4/M6 (h), M3/M5/M7 (v)


def _rect_overlap(a,o):
    return min(a[2],o[2])>max(a[0],o[0])+1e-6 and min(a[3],o[3])>max(a[1],o[1])+1e-6


# DIE-KV-42 10-29 (KV-022 SD try3 3_5 DPL-0033): gen_phys.phy_pg_pdn writes every die.pg.domains region inside a type
# as a HARD placement dbBlockage (pdn.tcl, VDDPHY supply region), which can be wider than the PHY macro the band search
# already avoids (KV sys_SD: macro to x 1866.24, supply region to x 1883.52 -> the ring bands at x 1872.72..1883.52 were
# packed into the blockage). phy_supply_rects gives those regions in the type frame (same geometry as
# gen_phys.phy_pg_domains: die domain clipped to each instance, union over instances; never raises), and _storage_band
# treats them as blocked. Plans without such a region, and bands that do not overlap one, stay byte-identical.
def phy_supply_rects(P,tn):
    doms=(getattr(P,"die",None) or {}).get("pg",{}).get("domains",[]) or []
    out=[]
    for inst,p in P.parts.items():
        if p["type"]!=tn:continue
        a=P.rect(inst)
        for d in doms:
            b=d["rect_um"];r=[max(a[0],b[0]),max(a[1],b[1]),min(a[2],b[2]),min(a[3],b[3])]
            if r[0]>=r[2]-1e-6 or r[1]>=r[3]-1e-6:continue
            u,v=P.to_type(inst,r[:2]),P.to_type(inst,r[2:])
            rt=[round(min(u[0],v[0]),4),round(min(u[1],v[1]),4),round(max(u[0],v[0]),4),round(max(u[1],v[1]),4)]
            if rt not in out:out.append(rt)
    return out


# FLOW-7 10-30 (DIE-KV-43 KV-022 SD try5, 3_3 OT_CLAND "u_cland_collect_rst_rl_39 ... band upper bound 0.0 um2"): the
# ring band search did not see the type's reset-tree relay sites (reset relays, local taps rst_n_t*, the tree root). The
# kit places each relay / collector / raw reset copy in the same 4.32-um box around the relay xy (landing_place.near),
# so a ring band packed over that box leaves the collector no site; the b64 fail-closed check catches it only at 3_3.
# reset_site_rects gives those boxes, and _storage_band(resets=...) avoids them.  A band that overlaps none of them
# is returned unchanged (byte-identical plans); only an overlapping band is searched again with them as obstacles.
def reset_site_rects(tree):
    if not tree:return []
    pts=[r["xy"] for r in tree.get("relays",[]) if r.get("xy")]+([tree["root"]] if tree.get("root") else [])
    out=[]
    for x,y in pts:
        r=[round(x-2.16,6),round(y-2.16,6),round(x+2.16,6),round(y+2.16,6)]
        if r not in out:out.append(r)
    return out


def _reset_sites_for_type(plan,tn,tree,base_type=None):
    """Explicit type opt-in: frozen unrelated bands keep their previous geometry."""
    selected=plan.get("budgets",{}).get("cland_avoid_reset_types",[])
    return reset_site_rects(tree) if tn in selected or base_type in selected else []


# DIE-QC-97 11-09 (FACE_CROSSING only, i.e. resize_undersized_bands; compose byte-identical): when no candidate band
# covers its own pin window, also try face-aligned bands that are SHALLOWER and LONGER than the window (same reserved
# area, depth from 4 rows up to the strip depth on the 2.16-um grid) and cover the whole window along the face, at the
# nearest legal inset.  cbf_q00__cl870de686 na_i00 (515 bits, N pins x 94.6..183.2 over hard core u_t01, whose top +
# CLEAR_UM leaves 47.5 um): the 51.84-um strip did not fit there, so the band went to the W gutter corner
# [28.1,2425.3,79.9,2514.2] (every bit off-window), stacked with bc_o01's 517 N pins and bout flops: GRT-0116, 65 of 66
# overflow gcells in x 0..100 / y 2450..2531.  A 47.52 x 95.04 band at x 91.3..186.3 covers the window (0 crossing).
def _face_wide_boxes(t,b,w,h,obstacles,margin,px,py,area,depth,length,lo,hi):
    f=b["face"];along=h if f in "EW" else w;out=[]
    for k in range(4,int(round(depth/2.16))):
        d=2.16*k;L=math.ceil(area/d/2.16)*2.16
        if L<=length+1e-6 or L>along-2*margin:continue
        s0=max(margin,min(along-margin-L,(lo+hi-L)/2));s1=s0+L
        if s0>lo+1e-6 or s1<hi-1e-6:continue
        for inset in [margin+2.16*j for j in range(88)]:
            box=([inset,s0,inset+d,s1] if f=="W" else [w-inset-d,s0,w-inset,s1] if f=="E" else
                 [s0,inset,s1,inset+d] if f=="S" else [s0,h-inset-d,s1,h-inset])
            if box[0]<margin or box[1]<margin or box[2]>w-margin or box[3]>h-margin:break
            if max(abs(x-px)+abs(y-py) for x in(box[0],box[2]) for y in(box[1],box[3]))>405-2.16:break
            if any(min(box[2],o[2])>max(box[0],o[0])+1e-6 and min(box[3],o[3])>max(box[1],o[1])+1e-6 for o in obstacles):
                continue
            out.append(box);break
    return out


def _face_clamped_boxes(t,b,w,h,obstacles,margin,px,py,area):
    """FACE_HOME only: the face strip over the pin window clamped into the outline margin, depth = reserved area / the
    clamped length (2.16-um grid), at the nearest legal inset (same legality as the face strip).  [] when none fits."""
    f=b["face"];along=h if f in "EW" else w;lo,hi=b["window_um"]
    s0,s1=max(lo,margin),min(hi,along-margin)
    if s1-s0<8.64:return []
    d=math.ceil(area/(s1-s0)/2.16)*2.16
    for inset in [margin+2.16*j for j in range(88)]:
        box=([inset,s0,inset+d,s1] if f=="W" else [w-inset-d,s0,w-inset,s1] if f=="E" else
             [s0,inset,s1,inset+d] if f=="S" else [s0,h-inset-d,s1,h-inset])
        if box[0]<margin-1e-6 or box[1]<margin-1e-6 or box[2]>w-margin+1e-6 or box[3]>h-margin+1e-6:break
        if max(abs(x-px)+abs(y-py) for x in(box[0],box[2]) for y in(box[1],box[3]))>405-2.16:break
        if any(min(box[2],o[2])>max(box[0],o[0])+1e-6 and min(box[3],o[3])>max(box[1],o[1])+1e-6 for o in obstacles):
            continue
        return [[round(v,6) for v in box]]
    return []


def face_distance(t,bus,rect):
    """distance from a band's pin face (the bus's own face) to the band's near edge, um"""
    f=_bus_geom(t,bus)["face"];w,h=t["outline_um"]
    return {"S":rect[1],"N":h-rect[3],"W":rect[0],"E":w-rect[2]}[f]


def _compact_bank_boxes(xs,ys,bw,bh,w,h,margin,px,py,obstacles):
    """LAND-RING-2 11-12 (CLAND-CLASS-1 profile: kv3_pv_v7 > 2 h, 99 % in this scan): the compact-bank candidate scan
    of _storage_band with the same predicates in the same order (x0 over xs, y0 over ys, set iteration order), so the
    returned list is identical, vectorized over ys.  Exact in IEEE doubles because float + and max/min are monotone:
    (1) the corner reach max_corners(|x-px|+|y-py|) == max|x-px| + max|y-py|;
    (2) min(A,B) > max(C,D)+e  <=>  A>C+e and A>D+e and B>C+e and B>D+e, so a box [x0,x1]x[y0,y1] is blocked by an
        obstacle o iff x1>o0+e, o2>x0+e, o2>o0+e, x1>x0+e and the same in y; per x0 the x-blocking obstacles are sorted
        by o1+e and a prefix max of o3 answers "some o has o1+e < y1 and o3 > y0+e" for every y0 at once."""
    import numpy as np
    R=405-2.16;out=[]
    yv=[y0 for y0 in ys if not (y0<margin or y0+bh>h-margin)]
    if not yv:return out
    Y0=np.array(yv,dtype=float);Y1=Y0+bh;Y0e=Y0+1e-6
    DY=np.maximum(np.abs(Y0-py),np.abs(Y1-py))
    ybox=Y1>Y0e
    O=np.array(obstacles,dtype=float).reshape(-1,4)
    O0e=O[:,0]+1e-6;O1e=O[:,1]+1e-6
    ok=(O[:,2]>O0e)&(O[:,3]>O1e)
    for x0 in xs:
        x1=x0+bw
        if x0<margin or x1>w-margin:continue
        dx=max(abs(x0-px),abs(x1-px))
        if dx>R:continue
        keep=(dx+DY)<=R
        if not keep.any():continue
        if x1>x0+1e-6 and len(O):
            m=ok&(x1>O0e)&(O[:,2]>x0+1e-6)
            if m.any():
                order=np.argsort(O1e[m],kind="stable")
                a=O1e[m][order];pm=np.maximum.accumulate(O[m][order,3])
                k=np.searchsorted(a,Y1,side="left")
                blocked=(k>0)&(pm[np.maximum(k-1,0)]>Y0e)&ybox
                keep&=~blocked
        for i in np.flatnonzero(keep).tolist():
            out.append([x0,yv[i],x1,yv[i]+bh])
    return out


def _storage_band(t,bus,width,used,*,has_epoch=True,_scale=None,phy=(),resets=(),_use=None):
    if resets:
        try:b=_storage_band(t,bus,width,used,has_epoch=has_epoch,_scale=_scale,phy=phy)
        except ValueError:b=None
        if b is not None and not any(_rect_overlap(b["rect_um"],o) for o in resets):return b
        hit=[list(o) for o in resets if b is not None and _rect_overlap(b["rect_um"],o)]
        b=_storage_band(t,bus,width,list(used)+[list(o) for o in resets],has_epoch=has_epoch,_scale=_scale,phy=phy)
        b["reset_sites_avoided_um"]=hit
        return b
    if phy:
        try:b=_storage_band(t,bus,width,used,has_epoch=has_epoch,_scale=_scale)
        except ValueError:b=None
        if b is not None and not any(_rect_overlap(b["rect_um"],o) for o in phy):return b
        b=_storage_band(t,bus,width,list(used)+[list(o) for o in phy],has_epoch=has_epoch,_scale=_scale)
        b["phy_supply_blockage_um"]=[list(o) for o in phy]
        return b
    if _use is None and BAND_USE_MAX is not None:
        uses=[round(BAND_USE_MAX+0.05*k,4) for k in range(int(round((1.0-BAND_USE_MAX)/0.05))+1)]+[-1]
        for k,u in enumerate(uses):
            try:return _storage_band(t,bus,width,used,has_epoch=has_epoch,_scale=_scale,_use=u)
            except ValueError:
                if k==len(uses)-1:raise
    if _scale is None and BAND_RESERVE=="ring_ff" and BAND_SPREAD>1:
        steps=[round(BAND_SPREAD-0.05*k,4) for k in range(int(round((BAND_SPREAD-1)/0.05))+1)]
        for k,sc in enumerate(steps):
            try:return _storage_band(t,bus,width,used,has_epoch=has_epoch,_scale=sc,_use=_use)
            except ValueError:
                if k==len(steps)-1:raise
    scale=1.0 if _scale is None else _scale
    b=_bus_geom(t,bus);w,h=t["outline_um"];lo,hi=b["window_um"]
    length=max(hi-lo,8.64);rw=64*math.ceil((width+int(has_epoch))/64)
    spanlo=(lo+hi-length)/2;spanhi=spanlo+length
    # Conservative physical reserve includes padded ring slots/readout, control,
    # selectors and local clock buffering, at40% fill and actualASAP7 FF area.
    # LAND-KV-1 10-27 (opt-in BAND_RESERVE="live"): ot_dp_clk_landing pads the ring to 64-bit chunks with constant-0
    # inputs and unused outputs, which synthesis removes. Measured (yosys synth -flatten, origin/main 133d979e4 RTL):
    # W=1/15/64 -> 140/196/392 flops = 4*(W+3)+124, plus 612 non-flop cells per 64-bit chunk. The live reserve uses
    # that measured count at the same 40 % fill; W=64 gives 397 um2 (padded formula 396). Default "padded" keeps
    # every existing compose byte-identical.
    if BAND_RESERVE=="padded":area=(5*rw*.2916 + 4*rw*.0729 + 160*.2916)/.40
    elif BAND_RESERVE=="ring_ff":area=(5*rw+160)*RING_FF_RESERVE_UM2*RING_FF_PACK   # ring flop count (padded ring + control) x footprint
    else:
        wl=width+int(has_epoch)
        area=((4*(wl+3)+124)*.2916 + 612*math.ceil(wl/64)*.0729)/.40
    reserve=area;area=reserve*scale   # DIE-HEAD-12 band_spread: band area = spread x reserve (scale 1.0 = unchanged)
    r40=ca_ring_reserve40_um2(width,has_epoch,BAND_RING)
    # CLAND-CLASS-1 band-use floor.  The floor IS the band area (the mapped CA ring model), not max(mode area, floor):
    # the ring_ff mode area (padded 5*rw+160 flops) is >= the 0.5 floor for W < ~64 and would pin every step at the padded
    # area, so the 0.55..1.0 steps could never shrink (KV ft10/ft19/ft24 resize: 84.24-um macro-free depth at every
    # step).  An explicit band_spread target (_scale) still sets a larger band.
    if _use is not None and _use>0:area=max(r40*RING_FF_PACK/_use,reserve*scale if _scale is not None else 0.0)
    depth=math.ceil(max(8.64,area/length)/2.16)*2.16
    obstacles=RT.blockages(t)+used+_tap_obstacles(t)   # S81-BANDTAP-1115: a single rect never covers a reserved tap site
    if BAND_RESERVE=="ring_ff" or BAND_CLOCK_OBST:
        # the die clock driver islands and die clock-tree cell sites are placement blockages in the kit (die_islands.tcl,
        # reserved_sites.tcl); a band over them loses rows the reserve counted, so ring_ff keeps the band off them
        ck=t.get("clock") or {}
        obstacles=obstacles+[list(r) for r in ck.get("die_islands_um",[])]+\
            [list(r["rect_um"]) for r in ck.get("reserved_sites_um",[]) if r.get("kind")=="die_clock_tree"]
    # Existing face registers and fixed FT banks remain in place. The new ring
    # may use nearby open rows, never their occupied site bands.
    margin=17.28
    for slot in t.get("ft_slots",[]):
        cell=slot.get("bit_site_cell_um",[1.404,.27])
        for stage in slot.get("bit_sites_um",[]):
            if stage:
                obstacles.append([min(p[0] for p in stage)-cell[0]/2,min(p[1] for p in stage)-cell[1]/2,
                                  max(p[0] for p in stage)+cell[0]/2,max(p[1] for p in stage)+cell[1]/2])
        if not slot.get("bit_sites_um"):
            obstacles += [[x-2.16,y-2.16,x+2.16,y+2.16] for x,y in slot.get("regs_um",[])]
    candidates=[];px,py=_bus_xy(t,bus)
    for inset in [margin+2.16*k for k in range(88)]:
        f=b["face"]
        box=([inset,spanlo,inset+depth,spanhi] if f=="W" else
             [w-inset-depth,spanlo,w-inset,spanhi] if f=="E" else
             [spanlo,inset,spanhi,inset+depth] if f=="S" else [spanlo,h-inset-depth,spanhi,h-inset])
        if box[0]<margin or box[1]<margin or box[2]>w-margin or box[3]>h-margin:continue
        if max(abs(x-px)+abs(y-py) for x in(box[0],box[2]) for y in(box[1],box[3]))>405-2.16:continue
        if any(min(box[2],o[2])>max(box[0],o[0])+1e-6 and min(box[3],o[3])>max(box[1],o[1])+1e-6 for o in obstacles):continue
        candidates.append(box)
    # A dense face may have no full-height strip beside a macro. A compact
    # bank in the adjoining macro-free row is valid when EVERY storage point
    # stays within405um of the original bus pin. Consider both bank aspects;
    # do not move the pin or add an unpriced relay stage.
    px,py=_bus_xy(t,bus)
    aspects=[(depth,length),(length,depth)]
    # FALLBACK-HEAD 10-26: a face whose rows are all macro (s81_head hd_tile W/E: elemA columns from y8.64) may still
    # have a macro-free CHANNEL within reach (hd_tile: the45-um horizontal core channel). Only when both legacy
    # aspects fail, also try equal-area banks whose short side fits such a channel. Same area, same405-um rule.
    extra=[]
    for k in range(5,41):
        hh=2.16*k;ww=math.ceil(area/hh/2.16)*2.16
        extra += [(ww,hh),(hh,ww)]
    for bw,bh in (() if candidates else aspects+extra):
        if candidates and (bw,bh) not in aspects:break
        xs={margin,w-bw-margin,max(margin,min(w-bw-margin,px-bw/2))}
        ys={margin,h-bh-margin,max(margin,min(h-bh-margin,py-bh/2))}
        for o in obstacles:
            xs.update((o[0]-bw-2.16,o[2]+2.16));ys.update((o[1]-bh-2.16,o[3]+2.16))
        candidates += _compact_bank_boxes(xs,ys,bw,bh,w,h,margin,px,py,obstacles)
    if FACE_CROSSING and not any(face_crossing(t,bus,c,width)[0]<0.5 for c in candidates):
        wide=_face_wide_boxes(t,b,w,h,obstacles,margin,px,py,area,depth,length,lo,hi)
        if not wide and FACE_HOME:wide=_face_clamped_boxes(t,b,w,h,obstacles,margin,px,py,area)
        if wide:candidates=wide
    if not candidates and scale==1.0:
        candidates=_grid_scan(w,h,obstacles,margin,px,py,area,depth,length)
    if candidates:
        hop=lambda b:max(abs(x-px)+abs(y-py) for x in(b[0],b[2]) for y in(b[1],b[3]))
        if FACE_CROSSING:
            def over(b):
                dm,cp=face_crossing(t,bus,b,width);return max(0.0,dm-cp)
            box=min(candidates,key=lambda b:(over(b)>0,over(b),hop(b)))
        else:box=min(candidates,key=hop)
        if (box[2]-box[0])*(box[3]-box[1])+1e-6<area:
            raise ValueError(f"clock landing band area undersized for {bus}")
        return dict(rect_um=[round(x,6) for x in box],width=width,ring_width=rw,
                    live_data_storage_flops=5*(width+int(has_epoch)),padded_data_storage_flops=5*rw,
                    clock_roles=dict(forwarded_write_flops=4*rw,local_read_flops=rw),
                    max_pin_to_band_hop_um=round(max(abs(x-px)+abs(y-py) for x in(box[0],box[2]) for y in(box[1],box[3])),3),
                    area_reserve_um2=round(reserve,3),placement="PROPOSED legal macro-free band; mapped anchoring pending",
                    **({} if _scale is None else dict(spread=round((box[2]-box[0])*(box[3]-box[1])/reserve,4),band_spread_target=BAND_SPREAD)),
                    **({} if BAND_RING=="all" else dict(ring_place=BAND_RING)),
                    **({} if _use is None else dict(ca_reserve40_um2=round(r40,3),band_use_target=_use if _use>0 else None,
                       band_use=round(r40*RING_FF_PACK/((box[2]-box[0])*(box[3]-box[1])),4))))
    raise ValueError(f"no macro-free clock landing storage band for{bus}, required depth{depth:.2f}um")


# DIE-S81-47 11-01 (S81 "landing band absent": 17 FAIL bands in 11 svc/leaf types, CHECKED exhaustive single-rect
# search: no legal rect, free area in reach 1.1-6x the reserve).  Used ONLY where _storage_band finds no rect (opt-in
# compose(band_multi_rect=True), or fill_failed_bands on an existing plan): the reserve is split over 2..max_rects
# disjoint rects, each legal under the same rules as one band (17.28-um outline margin, no overlap with blockages /
# other bands / FT bit sites / PHY supply / reset sites, every corner within 405-2.16 um of the bus pin), greedy on a
# 1.08-um grid: each step takes the free rect nearest the pin that covers the rest of the reserve, else the largest
# free rect (>= 4.32 um along the rows, >= 2.16 um = 8 rows across; the S81 free space is macro channels).  rects_um lists them nearest-pin first; rect_um = rects_um[0] (landing_place.py
# emits one cland_groups entry per rect, landing_placement.tcl packs the ring over them in that order).
def _band_reserve_um2(width,has_epoch=True):
    rw=64*math.ceil((width+int(has_epoch))/64)
    if BAND_RESERVE=="padded":return (5*rw*.2916 + 4*rw*.0729 + 160*.2916)/.40
    if BAND_RESERVE=="ring_ff":return (5*rw+160)*RING_FF_RESERVE_UM2*RING_FF_PACK
    wl=width+int(has_epoch)
    return ((4*(wl+3)+124)*.2916 + 612*math.ceil(wl/64)*.0729)/.40


def _tap_obstacles(t):
    """S81-BANDTAP-1115: clock.tap_reserved_um (explicit channel taps, S81-PHYT1) and clock.band_keepout_um (tap windows a
    plan row opens in a band: a legal tap site for sinks that no tap reaches) are placement obstacles of EVERY band search,
    single-rect (_storage_band) and multi-rect (_storage_rects) alike"""
    ck=t.get("clock") or {}
    return [list(r) for r in ck.get("tap_reserved_um",[])]+[list(r) for r in ck.get("band_keepout_um",[])]


def _tap_reach(t):
    """S81-BANDTAP-1115 (COORD 11-15, S81-PHYT1 ASK): per-type opt-in clock.band_tap_reach_um = R.  Ring band points must
    lie within R (L1) of a legal tap site: every planned tap (clock.taps, added_taps) and clock.band_tap_sites_um.  Used for
    the types whose legal tap sites exist only in channels / at the die edge (svc_lo t6 ft2_i, svc_hi t2 attnh_i0), so a
    band slides to sinks a tap can reach instead of leaving them without a legal site.  None = off (default, unchanged)"""
    ck=t.get("clock") or {};R=ck.get("band_tap_reach_um")
    if not R:return None
    sites=[tuple(x["xy"]) for x in list(ck.get("taps") or [])+list(ck.get("added_taps") or []) if x.get("xy") and x.get("kind")!="core"]   # core taps feed their own core only
    sites+=[tuple(x) for x in ck.get("band_tap_sites_um",[])]
    return (float(R),sites) if sites else None


def _reach_mask(shape,g,reach):
    import numpy as np
    R,sites=reach;nx,ny=shape;m=np.zeros(shape,bool)
    xc=(np.arange(nx)+.5)*g;yc=(np.arange(ny)+.5)*g;r=R-g       # cell centre within R - g: the whole 1.08-um cell is within R
    for sx,sy in sites:
        i0,i1=max(0,int((sx-R)//g)),min(nx,int((sx+R)//g)+2);j0,j1=max(0,int((sy-R)//g)),min(ny,int((sy+R)//g)+2)
        if i1<=i0 or j1<=j0:continue
        m[i0:i1,j0:j1]|=(np.abs(xc[i0:i1,None]-sx)+np.abs(yc[None,j0:j1]-sy))<=r
    return m


def _band_obstacles(t,used,phy=(),resets=()):
    obstacles=RT.blockages(t)+[list(o) for o in used]+[list(o) for o in phy]+[list(o) for o in resets]+_tap_obstacles(t)
    if BAND_RESERVE=="ring_ff" or BAND_CLOCK_OBST:
        ck=t.get("clock") or {}
        obstacles+=[list(r) for r in ck.get("die_islands_um",[])]+\
            [list(r["rect_um"]) for r in ck.get("reserved_sites_um",[]) if r.get("kind")=="die_clock_tree"]
    for slot in t.get("ft_slots",[]):
        cell=slot.get("bit_site_cell_um",[1.404,.27])
        for stage in slot.get("bit_sites_um",[]):
            if stage:
                obstacles.append([min(p[0] for p in stage)-cell[0]/2,min(p[1] for p in stage)-cell[1]/2,
                                  max(p[0] for p in stage)+cell[0]/2,max(p[1] for p in stage)+cell[1]/2])
        if not slot.get("bit_sites_um"):
            obstacles += [[x-2.16,y-2.16,x+2.16,y+2.16] for x,y in slot.get("regs_um",[])]
    return obstacles


def _hop(box,px,py):
    return max(abs(x-px)+abs(y-py) for x in(box[0],box[2]) for y in(box[1],box[3]))


def _storage_rects(t,bus,width,used,*,branch=3,depth=2,**kw):
    """S81-BANDTAP-1115 band defrag: the greedy carve (_storage_rects_one) cuts a channel at every reserved tap site and
    its first picks decide the piece count (svc_hi t6 attnh_i0 9 -> 16 rects once the 8.64-um tap sites were obstacles).
    Re-run the same legal carve with the first `depth` picks taken from the `branch` best distinct free rects and keep the
    result with the FEWEST rects (a tie keeps the plain greedy result); picks=() is the old greedy, so the result never has more
    pieces than before.  Every piece has the same legality (margin, reach, obstacles incl. tap sites)."""
    import itertools
    best=None;err=None
    for picks in itertools.product(range(branch),repeat=depth):
        try:b=_storage_rects_one(t,bus,width,used,picks=picks,**kw)
        except ValueError as e:err=e;continue
        key=(len(b.get("rects_um") or [1]),)               # strictly fewer pieces only: a tie keeps the greedy rects (no churn)
        if best is None or key<best[0]:best=(key,b)
        if key[0]<=1:break
    if best is None:raise err
    return best[1]


def _storage_rects_one(t,bus,width,used,*,has_epoch=True,phy=(),resets=(),max_rects=24,g=1.08,margin=17.28,reach=405-2.16,
                   min_w=4,min_h=2,picks=(),reach_k=1.0,place=None,reserve=None):
    import numpy as np
    w,h=t["outline_um"];px,py=_bus_xy(t,bus);rw=64*math.ceil((width+int(has_epoch))/64)
    reserve=_band_reserve_um2(width,has_epoch) if reserve is None else reserve;obstacles=_band_obstacles(t,used,phy,resets)
    if place and place.get("min_area_um2"):reserve=max(reserve,float(place["min_area_um2"]))   # e.g. ring density <= 0.6 (r186)
    nx,ny=int(w//g),int(h//g)
    free=np.ones((nx,ny),bool)
    for o in obstacles:
        i0,i1=max(0,int(math.floor(o[0]/g))),min(nx,int(math.ceil(o[2]/g)))
        j0,j1=max(0,int(math.floor(o[1]/g))),min(ny,int(math.ceil(o[3]/g)))
        if i1>i0 and j1>j0:free[i0:i1,j0:j1]=False
    m=int(math.ceil(margin/g));free[:m,:]=False;free[nx-m:,:]=False;free[:,:m]=False;free[:,ny-m:]=False
    xs=np.arange(nx+1)*g;ys=np.arange(ny+1)*g
    dx=np.maximum(np.abs(xs[:-1]-px),np.abs(xs[1:]-px));dy=np.maximum(np.abs(ys[:-1]-py),np.abs(ys[1:]-py))
    free&=(dx[:,None]+dy[None,:])<=reach+1e-9
    if place and place.get("region_um"):                      # S81-BANDTAP-1115 r186: the band lives inside this region
        rg=place["region_um"];m_=np.zeros(free.shape,bool)
        m_[max(0,int(math.ceil(rg[0]/g))):min(nx,int(rg[2]//g)),max(0,int(math.ceil(rg[1]/g))):min(ny,int(rg[3]//g))]=True
        free&=m_
    tr=_tap_reach(t) if not (place and place.get("no_reach")) else None
    if tr:free&=_reach_mask(free.shape,g,(tr[0]*reach_k,tr[1]))               # S81-BANDTAP-1115: band points a legal tap site reaches
    rects=[];left=reserve
    while left>1e-6:
        if len(rects)>=max_rects:break
        ii,jj=np.nonzero(free)
        if not len(ii):break
        i_lo,i_hi,j_lo,j_hi=int(ii.min()),int(ii.max())+1,int(jj.min()),int(jj.max())+1
        sub=free[i_lo:i_hi,j_lo:j_hi];cands=[]
        hgt=np.zeros(sub.shape[0],np.int64)
        for j in range(sub.shape[1]):                   # maximal free rects: histogram over x, rows grow in y
            hgt=np.where(sub[:,j],hgt+1,0);stack=[]
            for i in range(sub.shape[0]+1):
                hh=int(hgt[i]) if i<sub.shape[0] else 0;start=i
                while stack and stack[-1][1]>=hh:
                    si,sh=stack.pop()
                    if sh>=min_h and i-si>=min_w:cands.append((si,j-sh+1,i,j+1))
                    start=si
                if hh and (not stack or stack[-1][1]<hh):stack.append((start,hh))
        if not cands:break
        need=left/(g*g);best=None;scored=[]
        for a0,b0,a1,b1 in cands:
            best=None
            W,H=a1-a0,b1-b0
            opts=[]
            if W*H>=need:
                wc=max(min_w,math.ceil(need/H))
                pi,pj=int(round(px/g))-i_lo,int(round(py/g))-j_lo      # the pin's cell in the sub-grid
                if wc<=W:opts+=[(x,b0,x+wc,b1) for x in {a0,a1-wc,min(max(a0,pi-wc//2),a1-wc)}]
                hc=max(min_h,math.ceil(need/W))
                if hc<=H:opts+=[(a0,y,a1,y+hc) for y in {b0,b1-hc,min(max(b0,pj-hc//2),b1-hc)}]
                for o in opts:
                    box=[(o[0]+i_lo)*g,(o[1]+j_lo)*g,(o[2]+i_lo)*g,(o[3]+j_lo)*g]
                    key=(0,_hop(box,px,py),(o[2]-o[0])*(o[3]-o[1]))
                    if best is None or key<best[0]:best=(key,o)
            else:
                box=[(a0+i_lo)*g,(b0+j_lo)*g,(a1+i_lo)*g,(b1+j_lo)*g]
                key=(1,-W*H,_hop(box,px,py))
                if best is None or key<best[0]:best=(key,(a0,b0,a1,b1))
            if best is not None:scored.append(best)
        scored.sort(key=lambda s:s[0]);best=scored[min(picks[len(rects)] if len(rects)<len(picks) else 0,len(scored)-1)]
        a0,b0,a1,b1=best[1]
        free[a0+i_lo:a1+i_lo,b0+j_lo:b1+j_lo]=False
        box=[round((a0+i_lo)*g,6),round((b0+j_lo)*g,6),round((a1+i_lo)*g,6),round((b1+j_lo)*g,6)]
        rects.append(box);left-=(box[2]-box[0])*(box[3]-box[1])
    if left>1e-6:
        raise ValueError(f"no multi-rect clock landing storage band for {bus}: {reserve-left:.0f} of {reserve:.0f} um2 "
                         f"in {len(rects)} rects within reach")
    rects.sort(key=lambda b:(_hop(b,px,py),b))
    for b in rects:                                     # the same legality as one band, on the exact coordinates
        assert b[0]>=margin-1e-6 and b[1]>=margin-1e-6 and b[2]<=w-margin+1e-6 and b[3]<=h-margin+1e-6,b
        assert _hop(b,px,py)<=reach+1e-6,b
        assert not any(_rect_overlap(b,o) for o in obstacles),b
    assert not any(_rect_overlap(a,b) for k,a in enumerate(rects) for b in rects[k+1:])
    one=len(rects)==1                                   # a single legal rect on the finer grid: a plain band
    return dict(rect_um=list(rects[0]),**({} if one else dict(rects_um=[list(b) for b in rects])),width=width,ring_width=rw,
                live_data_storage_flops=5*(width+int(has_epoch)),padded_data_storage_flops=5*rw,
                clock_roles=dict(forwarded_write_flops=4*rw,local_read_flops=rw),
                max_pin_to_band_hop_um=round(max(_hop(b,px,py) for b in rects),3),
                area_reserve_um2=round(reserve,3),
                placement=("PROPOSED legal macro-free band (multi-rect search, 1 rect); mapped anchoring pending" if one else
                           f"PROPOSED legal macro-free multi-rect band ({len(rects)} rects, no single legal rect); "
                           "mapped anchoring pending"),
                **({} if BAND_RING=="all" else dict(ring_place=BAND_RING)))


def _collector_graph(P,W,root):
    """Orient only the MONITOR on the undirected reset edges. Reset is unchanged."""
    if root not in P.parts:raise ValueError(f"monitor observer partition {root} missing")
    graph=defaultdict(list)
    for pn,r in W["parts"].items():
        if r["parent"] is not None:graph[pn].append(r["parent"]);graph[r["parent"]].append(pn)
    parent={root:None};todo=[root]
    while todo:
        pn=todo.pop()
        for other in graph[pn]:
            if other not in parent:parent[other]=pn;todo.append(other)
    if set(parent)!=set(P.parts):raise ValueError("monitor reset-neighbor graph disconnected")
    return parent


def _monitor_endpoints(P,W,src,dst,hard_xy=None):
    """Local terminal nodes on an unchanged physical reset-neighbor edge.

    A hard partition (no generated reset tree, e.g. a hard PHY) is only ever a
    reset LEAF: its monitor root is the one registered collector in its soft
    wrapper (digital edge), at hard_xy(part); it can never be a monitor parent.
    """
    if W["parts"][src]["parent"]==dst:
        k=int(W["parts"][src]["source"].rsplit("_",1)[1])
        if P.types[P.parts[dst]["type"]].get("hard"):
            raise ValueError(f"monitor edge {src}->{dst}: a hard partition cannot collect monitor children")
        dt=RT.for_type(P,P.parts[dst]["type"])
        if P.types[P.parts[src]["type"]].get("hard"):
            if hard_xy is None:raise ValueError(f"monitor edge {src}->{dst}: hard source needs its wrapper collector site")
            sxy=hard_xy(src)
        else:sxy=W["types"][P.parts[src]["type"]]["in_um"]
        return dict(src_node="rst_root_n",src_xy=sxy,
                    dst_node=f"rst_n_t{RT.consumer_count(dt)+k}",dst_xy=W["types"][P.parts[dst]["type"]]["outs"][k][1:])
    if W["parts"][dst]["parent"]==src:
        if P.types[P.parts[src]["type"]].get("hard"):
            raise ValueError(f"monitor edge {src}->{dst}: a hard partition cannot collect monitor children")
        k=int(W["parts"][dst]["source"].rsplit("_",1)[1])
        st=RT.for_type(P,P.parts[src]["type"])
        return dict(src_node=f"rst_n_t{RT.consumer_count(st)+k}",src_xy=W["types"][P.parts[src]["type"]]["outs"][k][1:],
                    dst_node="rst_root_n",dst_xy=W["types"][P.parts[dst]["type"]]["in_um"])
    raise ValueError(f"monitor edge {src}->{dst} is not an existing reset-neighbor edge")


def _ca_out_buses(table,pports):
    """CA-MIXED-1: {(sender partition, sender bus)} that forward a count-aligned start (cland_fstart_out): every landed
    sender bus of a whole-network count-aligned table, only those feeding a bind crossing of a mixed one"""
    ca=table.get("count_aligned")
    return {(r["src"],pports[r["port"]]["src"]["bus"]) for r in table["ports"] if CL.ca_port(ca,r["port"])}


def _ca_mask(table,pports,pn,ins,outs):
    """CA-MIXED-1 cohort key part: the count-aligned subsets of a partition's landed input / output buses (copies of a
    type that choose differently per landing are different hardware -> a cohort split)"""
    ca=table.get("count_aligned");cao=_ca_out_buses(table,pports)
    return dict(ca_inputs=sorted(b for b,r in ins[pn].items() if CL.ca_port(ca,r["port"])),
                ca_outputs=sorted(b for b in outs[pn] if (pn,b) in cao))


def _ca_relay(table,pn):
    """count-aligned intra-region start relay role of a partition (DIE-KV-3/CAORIGIN, COORD 21:14 ASK 3):
    "tx" = origin partition of a multi-partition region (cland_rstart_out), "rx" = relay partition (cland_rstart_in)"""
    ca=table.get("count_aligned") or {};parts=ca.get("parts")
    if not parts or pn not in parts:return None
    if parts[pn]["role"]=="relay":return "rx"
    return "tx" if any(v["role"]=="relay" and v["src"]==pn for v in parts.values()) else None


def _ca_relay_pins(t,table,pn,ins,outs):
    """one scalar ctl pin beside the partition's first landed bus (tree bus first for a child origin)"""
    role=_ca_relay(table,pn)
    if role is None:return
    ca=table["count_aligned"];reg=ca["regions"].get(ca["parts"][pn]["region"],{})
    tb=None
    if role=="tx" and reg.get("tree_port"):
        tb=next((b for b,r in ins.items() if r["port"]==reg["tree_port"]),None)
    bus=tb or (sorted(ins)[0] if ins else sorted(outs)[0])
    name,d=("cland_rstart_out","out") if role=="tx" else ("cland_rstart_in","in")
    t.setdefault("buses",[]).append(_scalar(t,name,d,_bus_xy(t,bus),"ctl",shift=2.16*5))


def _ca_strap_pins(raw,table):
    """MESO-STRAP-1 (OWNER 12.15a, opt-in count_aligned.strap_form): declare each type's strap_ca_* input pins as
    types[].count_straps (like types[].id_straps: no plan port/bus, no pin register; kit SDC set_false_path -from,
    die_trial free ports, the parent's TIEHI/TIELO cell per bit sits next to the pin).  Values are per instance
    (count_align_bind.strap_ties), never in the plan."""
    ca=table.get("count_aligned") or {}
    if not ca.get("strap_form"):return None
    import count_align_bind as CAB
    st=CAB.strap_ties(ca,raw)
    for tn,info in st["types"].items():
        if info["straps"]:
            raw["partition_types"][tn]["count_straps"]=[dict(name=sp,width=w,note="OWNER 12.15a count strap (tied at the parent)")
                                                        for sp,w in sorted(info["straps"].items())]
    return st


def _ca_start_pins(raw,table):
    """START-TREE compose slice (DIE-HEAD-11, opt-in: count_aligned.start_ports from a --start-tree clock bind): every
    origin type that captures a start port gets ONE input pin cland_tstart_in, every type that launches one gets ONE output
    pin cland_tstart_out (= its region start; one launch tap per partition, fanned out at the die top), both beside the
    type's first landed bus.  Real -> real start ports become 1-bit registered ctl plan ports cland_tstart__<port>; the
    ends at a virtual region are die-level start stages (start_stage_emit.py: rs_<region> in / pst_<region> out), listed
    in the sidecar (count_aligned.start_pins) and wired as die-top ports by clock_landings.top_rtl."""
    ca=table.get("count_aligned") or {}
    if not ca.get("start_ports"):return None
    doc=CL.start_pins(raw,ca)
    for tn,pins in doc["type_pins"].items():
        t=raw["partition_types"][tn];names={b["name"] for b in t.get("buses",[])}
        ref=sorted(b[len("cland_fstart_in_"):] for b in names if b.startswith("cland_fstart_in_")) or \
            sorted(b[len("cland_fstart_out_"):] for b in names if b.startswith("cland_fstart_out_"))
        xy=_bus_xy(t,ref[0]) if ref else [v/2 for v in t["outline_um"]]
        for pin,d in sorted(pins.items()):
            if pin in names:raise ValueError(f"type {tn}: start pin {pin} already declared")
            t.setdefault("buses",[]).append(_scalar(t,pin,d,xy,"ctl",shift=2.16*(11 if pin==CL.RAW_RESET_PIN_OUT else 6 if d=="in" else 7)))
    for e in doc["plan_ports"]:
        raw["ports"].append(dict(id="cland_tstart__"+CL.ident(e["port"]),src=dict(part=e["src_part"],bus=CL.START_PIN_OUT),
            dst=dict(part=e["dst_part"],bus=CL.START_PIN_IN),width=1,kind="ctl",epoch=False))
    ids=[p["id"] for p in raw["ports"]]
    if len(ids)!=len(set(ids)):raise ValueError("start pins: duplicate plan port ids after sanitising")
    return doc


def _ca_relay_ports(raw,table):
    """registered same-region ctl edge origin -> each relay partition (tx flop -> rx flop, timed by die STA as an
    intra-region related pair; never a landed crossing)"""
    parts=(table.get("count_aligned") or {}).get("parts") or {}
    for pn,v in sorted(parts.items()):
        if v["role"]=="relay":
            raw["ports"].append(dict(id="cland_relay__"+pn,src=dict(part=v["src"],bus="cland_rstart_out"),
                dst=dict(part=pn,bus="cland_rstart_in"),width=1,kind="ctl",epoch=False))


def _intra_links(raw,table,region):
    """Plan ports that stay inside one clock region (monitor="region"): (id, src, src_bus, dst, dst_bus)."""
    landed={r["port"] for r in table["ports"]}
    out=[]
    for pr in raw["ports"]:
        s,d=pr["src"]["part"],pr["dst"]["part"]
        if pr["id"] in landed or s not in region or d not in region:continue
        if region[s]!=region[d]:raise ValueError(f"region monitor: port {pr['id']} crosses {region[s]}->{region[d]} but is not landed")
        out.append((pr["id"],s,pr["src"]["bus"],d,pr["dst"]["bus"]))
    return out


def _dataflow_tree(P,table,pports,observer,intra=()):
    """Monitor DAG on the landed DATA ports (opt-in monitor="dataflow").  Potential = reverse-BFS distance to the
    observer over the data ports; each type gets ONE uniform tree bus (an out bus that strictly lowers the potential
    for every instance), so the monitor needs no per-position cohort types.  Other outputs carry local-only status,
    so the AND network has no cycle.  intra (opt-in monitor="region", DIE-HEAD-2): the plan's same-region links
    (_intra_links) join the walk, so parts that reach the observer only through their region are covered; their
    status rides registered region-clock ctl pins, no ring.  -> (tree_bus {type: bus|None}, parent {part: part|None}, dist)."""
    rin=defaultdict(set);outp=defaultdict(list)
    for r in table["ports"]:
        pr=pports[r["port"]];outp[r["src"]].append((pr["src"]["bus"],r["dst"]));rin[r["dst"]].add(r["src"])
    for _,s,sb,d,_db in intra:
        outp[s].append((sb,d));rin[d].add(s)
    dist={observer:0};todo=[observer]
    while todo:
        u=todo.pop(0)
        for v in sorted(rin[u]):
            if v not in dist:dist[v]=dist[u]+1;todo.append(v)
    if set(dist)!=set(P.parts):raise ValueError(f"dataflow monitor: {len(set(P.parts)-set(dist))} parts cannot reach observer {observer}")
    by=defaultdict(list)
    for pn,p in P.parts.items():by[p["type"]].append(pn)
    tree_bus={};parent={}
    for tn,ns in sorted(by.items()):
        if observer in ns:
            if len(ns)!=1:raise ValueError(f"dataflow monitor: observer type {tn} is replicated")
            tree_bus[tn]=None;parent[observer]=None;continue
        buses=sorted({b for n in ns for b,_ in outp[n]})
        ok=[b for b in buses if all(any(bb==b and dist[d]<dist[n] for bb,d in outp[n]) for n in ns)]
        if not ok:raise ValueError(f"dataflow monitor: {tn} has no uniform out bus toward the observer")
        tree_bus[tn]=min(ok,key=lambda b:(max(dist[d] for n in ns for bb,d in outp[n] if bb==b),b))
        for n in ns:parent[n]=min(d for bb,d in outp[n] if bb==tree_bus[tn] and dist[d]<dist[n])
    return tree_bus,parent,dist


def _compose_dataflow(raw,plan_path,table,pports,ins,outs,region,base_type,observer_part,observer=None,intra=None):
    """Monitor rides each landed data crossing: 2 status bits (ready, fault) in the receiving data ring (spare padded
    ring bits, same forwarded write clock), scalar ctl pins named by the DATA bus, so every instance of a type has
    identical ports and every pin has exactly one real driver/receiver (no absent-child ties, no cohort types)."""
    P=S.Plan(raw,plan_path);W=RT.wf_plan(P)
    mode="dataflow" if intra is None else "region"
    tree_bus,parent,dist=_dataflow_tree(P,table,pports,observer_part,intra or ())
    # monitor="region": status rides only the same-region links leaving each type's tree bus (registered ctl pins on
    # the region clock); every instance of a type must then see the same such inputs (exact uniform hardware).
    mon_intra=[l for l in (intra or ()) if l[2]==tree_bus[P.parts[l[1]]["type"]]]
    iin=defaultdict(set)
    for _,s_,sb,d,db in mon_intra:
        if db in ins[d]:raise ValueError(f"region monitor: {d}.{db} is both landed and same-region")
        iin[d].add(db)
    for tn in raw["partition_types"]:
        sigs={tuple(sorted(iin[n])) for n,p in P.parts.items() if p["type"]==tn}
        if len(sigs)>1:raise ValueError(f"region monitor: {tn} instances differ in same-region monitor inputs {sorted(sigs)}")
        outsig={any(l[1]==n for l in mon_intra) for n,p in P.parts.items() if p["type"]==tn}
        if len(outsig)>1:raise ValueError(f"region monitor: {tn} instances differ in same-region tree-bus use")
    bytype={};placement_failures=[];monitor_edges=[]
    for tn,t in raw["partition_types"].items():
        names=sorted(pn for pn,p in P.parts.items() if p["type"]==tn);pn=names[0]
        for n in names:
            if sorted(ins[n])!=sorted(ins[pn]) or sorted(outs[n])!=sorted(outs[pn]):
                raise ValueError(f"dataflow monitor: {tn} instances differ in landed buses ({n} vs {pn})")
            if _ca_relay(table,n)!=_ca_relay(table,pn):
                raise ValueError(f"count-aligned start relay TYPE_SPLIT required: {tn} ({n} vs {pn})")
        sig=dict(inputs=sorted(ins[pn]),outputs=sorted(outs[pn]),active=True,observer=pn==observer_part,
                 monitor=mode,tree_bus=tree_bus[tn])
        if intra is not None:
            sig.update(intra_inputs=sorted(iin[pn]),
                       intra_outputs=[tree_bus[tn]] if tree_bus[tn] and any(l[1]==pn for l in mon_intra) else [])
        info=dict(base_type=base_type[pn],mask=sig,tree=None,local_sources=[],children=[],up_buses=[],
                  up_parent=None,reset_entry_um=W["types"].get(tn,{}).get("in_um"),bands={},
                  bus_geometry=copy.deepcopy(t.get("_cland_geom",{})))
        used=[];phy=phy_supply_rects(P,tn)
        for bus,r in sorted(ins[pn].items()):
            point=_bus_xy(t,bus)
            try:band=_storage_band(t,bus,int(r["width"])+2,used,phy=phy);used.append(band["rect_um"])
            except ValueError as e:
                placement_failures.append(dict(type=tn,bus=bus,error=str(e)));band=dict(placement="FAIL",rect_um=None)
            band.update(instance="u_cland_"+bus,monitor_bits=dict(ready=int(r["width"])+1,fault=int(r["width"])+2,
                        note="status rides the data ring under the same forwarded write clock"))
            info["bands"][bus]=band
            info["local_sources"].append(dict(name=bus,ready="landing_ready_"+bus,fault="landing_fault_"+bus,xy_um=point,band=band))
            b=_scalar(t,"fclk_in_"+bus,"in",point,"clock");t.setdefault("buses",[]).append(b)
            t.setdefault("clock",{}).setdefault("edge_clocks",[]).append(dict(port=b["name"],tap_um=point,period_mult=1,
                note="source-forwarded ring write clock (data + 2 monitor bits); actual source-export/window STA required"))
            if CL.ca_port(table.get("count_aligned"),r["port"]):t["buses"].append(_scalar(t,"cland_fstart_in_"+bus,"in",point,"ctl",shift=2.16*4))
            for j,kind in enumerate(("ready","fault")):
                t["buses"].append(_scalar(t,f"cland_dn_{kind}_{bus}","in",point,"ctl",shift=2.16*(j+2)))
            info["children"].append(dict(bus=bus,ready=f"cland_dn_ready_{bus}",fault=f"cland_dn_fault_{bus}",xy_um=point,seam=True))
        for bus in sorted(outs[pn]):
            point=_bus_xy(t,bus)
            t.setdefault("buses",[]).append(_scalar(t,"fclk_out_"+bus,"out",point,"clock"))
            if (pn,bus) in _ca_out_buses(table,pports):t["buses"].append(_scalar(t,"cland_fstart_out_"+bus,"out",point,"ctl",shift=2.16*4))
            for j,kind in enumerate(("ready","fault")):
                t["buses"].append(_scalar(t,f"cland_up_{kind}_{bus}","out",point,"ctl",shift=2.16*(j+2)))
            info["up_buses"].append(dict(bus=bus,carries="aggregate" if bus==tree_bus[tn] else "local"))
        for bus in sig.get("intra_inputs",[]):     # region clock: plain registered status, no ring, no forwarded clock
            point=_bus_xy(t,bus)
            for j,kind in enumerate(("ready","fault")):
                t.setdefault("buses",[]).append(_scalar(t,f"cland_dn_{kind}_{bus}","in",point,"ctl",shift=2.16*(j+2)))
            info["children"].append(dict(bus=bus,ready=f"cland_dn_ready_{bus}",fault=f"cland_dn_fault_{bus}",xy_um=point,seam=False))
        for bus in sig.get("intra_outputs",[]):
            if bus in outs[pn]:continue            # landed tree bus already carries the up pins
            point=_bus_xy(t,bus)
            for j,kind in enumerate(("ready","fault")):
                t.setdefault("buses",[]).append(_scalar(t,f"cland_up_{kind}_{bus}","out",point,"ctl",shift=2.16*(j+2)))
            info["up_buses"].append(dict(bus=bus,carries="aggregate",same_region=True))
        _ca_relay_pins(t,table,pn,ins[pn],outs[pn])
        tgt=_bus_xy(t,tree_bus[tn]) if tree_bus[tn] else [v/2 for v in t["outline_um"]]
        srcs=[c["xy_um"] for c in info["children"]] or [tgt]
        info["local_registered_depth"]=1+max(math.ceil((abs(x-tgt[0])+abs(y-tgt[1]))/405) for x,y in srcs)
        info.update(collector_root_node=("observer" if tree_bus[tn] is None else "cland_up_ready_"+tree_bus[tn]),collector_root_xy=tgt)
        bytype[tn]=info
    for r in table["ports"]:
        pr=pports[r["port"]]
        raw["ports"].append(dict(id="cland_clk__"+r["port"],src=dict(part=r["src"],bus="fclk_out_"+pr["src"]["bus"]),
            dst=dict(part=r["dst"],bus="fclk_in_"+pr["dst"]["bus"]),width=1,kind="clock",epoch=False))
        if CL.ca_port(table.get("count_aligned"),r["port"]):
            # count-aligned form (MESO-INTEG-1): the sender's start rides beside the bus (ring write-count reset and,
            # on a start-tree port, the receiver's origin sync input); registered both ends, boot only
            raw["ports"].append(dict(id="cland_start__"+r["port"],src=dict(part=r["src"],bus="cland_fstart_out_"+pr["src"]["bus"]),
                dst=dict(part=r["dst"],bus="cland_fstart_in_"+pr["dst"]["bus"]),width=1,kind="ctl",epoch=False))
        for kind in ("ready","fault"):
            raw["ports"].append(dict(id=f"cland_mon_{kind}__{r['port']}",src=dict(part=r["src"],bus=f"cland_up_{kind}_{pr['src']['bus']}"),
                dst=dict(part=r["dst"],bus=f"cland_dn_{kind}_{pr['dst']['bus']}"),width=1,kind="ctl",epoch=False))
        tn=P.parts[r["src"]]["type"]
        monitor_edges.append(dict(port=r["port"],src=r["src"],dst=r["dst"],seam=True,
            carries="aggregate" if pr["src"]["bus"]==tree_bus[tn] and parent[r["src"]]==r["dst"] else "local",
            data_cycles_added=0,boot_transport_extra_cycles=3))
    for pid,s_,sb,d,db in mon_intra:
        for kind in ("ready","fault"):
            raw["ports"].append(dict(id=f"cland_mon_{kind}__{pid}",src=dict(part=s_,bus=f"cland_up_{kind}_{sb}"),
                dst=dict(part=d,bus=f"cland_dn_{kind}_{db}"),width=1,kind="ctl",epoch=False))
        monitor_edges.append(dict(port=pid,src=s_,dst=d,seam=False,carries="aggregate" if parent[s_]==d else "local",
            data_cycles_added=0,boot_transport_extra_cycles=1+STATUS_FACE_CYCLES))
    _ca_relay_ports(raw,table)
    _ca_strap_pins(raw,table)
    tstart=_ca_start_pins(raw,table)
    # boot budget: rings train in parallel (21); an aggregate input arrives after its source's aggregate + ring (3);
    # a local-only input after the source's local ready; then the receiver's registered depth.
    loc={pn:W["max_release"]+21+bytype[P.parts[pn]["type"]]["local_registered_depth"] for pn in P.parts};agg={}
    for pn in sorted(P.parts,key=lambda n:-dist[n]):
        d=bytype[P.parts[pn]["type"]]["local_registered_depth"]
        arr=[W["max_release"]+21]
        for e in monitor_edges:
            if e["dst"]==pn:arr.append((agg[e["src"]] if e["carries"]=="aggregate" else loc[e["src"]])+e["boot_transport_extra_cycles"])
        agg[pn]=max(arr)+d
    side=copy.deepcopy(table);side["added_cycles_per_crossing"]="count_aligned" if table.get("count_aligned") else 3
    if tstart:side["count_aligned"]["start_pins"]=tstart
    side["collector"]=dict(root=observer_part,monitor=mode,observer=dict(part=observer_part,**(_observer_row(observer)
            if observer else dict(module="OPEN",instance_suffix="OPEN",fault_port="OPEN",ready_port="OPEN"))),
        parts={pn:dict(type=P.parts[pn]["type"],parent=parent[pn],active=True,potential=dist[pn]) for pn in P.parts},
        types=bytype,edges=monitor_edges,base_type_by_part=base_type,tree_bus=tree_bus,
        reset_max_release=W["max_release"],max_die_hop_um=0,placement_failures=placement_failures,physical_qualified=False,
        start_contract="START waits for registered root ready; root fault is observed; raw-reset ring training beforeSTART",
        boot_budget=dict(raw_reset_release_max_cycles=W["max_release"],ring_train_max_cycles=21,
            ready_at_glue_max_cycles=agg[observer_part]+_observer_relay_cycles(observer),observer_input_capture_cycles=1,
            **({"observer_ready_relay_cycles":_observer_relay_cycles(observer)} if _observer_relay_cycles(observer) else {}),
            contract="Cycles after external reset release, clocks running continuously; START is also gated by actual registered ready, never this budget alone.",
            physical_clock_phase_qualified=False,data_cycles_added=0))
    return _finish(raw,P,bytype,pports,side)


def _split_by_landed_mask(raw,plan_path,ins,outs,table=None,pports=None):
    """monitor="region": one clone per (type, landed in/out mask) cohort, named like the reset-mode cohorts; the
    reset-entry sites are pinned from the unsplit plan first, so the clones keep their base type's entry."""
    P=S.Plan(raw,plan_path);W=RT.wf_plan(P)
    raw.setdefault("reset",{}).setdefault("in_sites",{}).update({tn:t["in_um"] for tn,t in W["types"].items() if "in_um" in t})
    groups=defaultdict(lambda:defaultdict(list))
    for p in raw["partitions"]:
        mk=dict(inputs=sorted(ins[p["name"]]),outputs=sorted(outs[p["name"]]))
        if table is not None and CL.ca_mixed(table.get("count_aligned")):mk.update(_ca_mask(table,pports,p["name"],ins,outs))
        groups[p["type"]][json.dumps(mk,sort_keys=True)].append(p["name"])
    for tn,cohorts in sorted(groups.items()):
        if len(cohorts)==1:continue
        old=raw["partition_types"].pop(tn)
        for sig,names in sorted(cohorts.items()):
            name=tn+"__cl"+hashlib.sha256((tn+sig).encode()).hexdigest()[:8]
            clone=copy.deepcopy(old);clone["module"]=name;clone["landing_base_type"]=tn
            clone["note"]=clone.get("note","")+f";clock landing region cohort from {tn} (landed mask)"
            raw["partition_types"][name]=clone
            if tn in raw["reset"]["in_sites"]:raw["reset"]["in_sites"][name]=raw["reset"]["in_sites"][tn]
            for p in raw["partitions"]:
                if p["name"] in names:p["type"]=name


FORWARD_SOURCES=("tap","clk")
FORWARD_SOURCE="tap"


def clear_generated_landing_infra(raw):
    """A new compose owns its generated pins/clocks; retain only native infrastructure."""
    for t in raw.get("partition_types",{}).values():
        ck=t.get("clock",{})
        old=ck.pop("landing_contract",None)
        if not old:continue
        names={p['name'] for p in old.get('pins',[])}
        t['buses']=[b for b in t.get('buses',[]) if b['name'] not in names]
        ck['edge_clocks']=[e for e in ck.get('edge_clocks',[]) if e['port'] not in names]
    raw.get('clock',{}).pop('landing_network',None)


# FABLE-FIX-S81-RINGS 11-16 (FABLE-PD-S81-0117 lever 3, COORD r268): the S81 CA re-compose of 11-15 ran with the default
# band_ring="all" and silently dropped ring_place="ff" from all 988 ring bands; every ring then packed FIRM in netlist
# order (t65: 68,983 FIRM cells) and 13 of 13 leaf kits with a ring of >= 513 bits failed GRT (38k-250k overflow; t68 with
# the key back on the same rects: 132,927 -> 0).  ring_place_missing lists the ring bands of >= min_bits bits that are not
# flops-only; compose(ring_ff_min_bits=N) refuses to return a plan that has one (fail closed), and kit_preflight repeats
# the check on the kit.  Monitor bands, bands without a rect (placement FAIL) and hard ring cores are not judged.
RING_FF_MIN_BITS=256
def ring_place_missing(bands,min_bits=RING_FF_MIN_BITS):
    """[(bus,width)] of the ring bands of >= min_bits bits without ring_place "ff" (bands = landing_contract.bands)"""
    out=[]
    for bus,b in sorted((bands or {}).items()):
        if bus.startswith("monitor_") or not isinstance(b,dict) or not b.get("rect_um") or b.get("hard_core"):continue
        w=int(b.get("width") or 0)
        if w>=int(min_bits) and b.get("ring_place")!="ff":out.append((bus,w))
    return out


def compose(*a,ring_ff_min_bits=None,**k):
    global BAND_USE_MAX,BAND_CLOCK_OBST
    saved=(BAND_USE_MAX,BAND_CLOCK_OBST)
    try:out=_compose(*a,**k)
    finally:BAND_USE_MAX,BAND_CLOCK_OBST=saved
    if ring_ff_min_bits:
        raw=out[0] if isinstance(out,tuple) else out
        bad=[(tn,bus,w) for tn,t in sorted(raw.get("partition_types",{}).items())
             for bus,w in ring_place_missing(((t.get("clock") or {}).get("landing_contract") or {}).get("bands"),ring_ff_min_bits)]
        if bad:
            raise ValueError(f"RING-FF-GUARD: {len(bad)} landing ring band(s) of >= {int(ring_ff_min_bits)} bits without "
                             f"ring_place=ff in {len({x[0] for x in bad})} type(s) (compose band_ring=ff / --band-ring ff): "
                             +", ".join(f"{tn}.{bus}[{w}]" for tn,bus,w in bad[:8]))
    return out


# S81-RINGS-O 11-16 (F2s RINGFF accept: 82 svc bands lost ring_place ff under --band-ring ff): a frozen band
# (clock.band_fixed_um, S81-BANDTAP-1115) keeps its rects, but the ring FORM is the compose's: the frozen dicts were
# written by composes that ran band_ring "all" and so carry no ring_place key.  Stamp the compose BAND_RING on a frozen
# band without the key; an explicit ring_place on the frozen band wins.
MONITOR_RESEAT_NOTE="MONITOR-PIN (S81-MONITOR-PIN-1745): frozen monitor seat re-searched at its cland_dn pins"


def monitor_seat_um(rect,xy):
    """Manhattan um from a monitor band's centre (its seat) to a pin point"""
    x0,y0,x1,y1=rect
    return abs((x0+x1)/2-xy[0])+abs((y0+y1)/2-xy[1])


def _frozen_band(fx):
    band=copy.deepcopy(fx)
    if BAND_RING!="all" and "ring_place" not in band:band["ring_place"]=BAND_RING
    return band


def _compose(plan,table,plan_path=None,observer_part="glue",observer=None,monitor="reset",band_reserve="padded",band_spread=1.0,band_ring="all",
            forward_source="tap",band_order_by_type=None,band_multi_rect=False,band_use_max=0.5,band_use_max_by_type=None,band_clock_obstacles=False):
    """band_reserve="live" (opt-in): storage bands reserve the live ring (width+epoch) instead of the 64-bit padded ring.
    observer: {module, instance_suffix, fault_port, ready_port} of the real
    one-bit fault/ready inputs gated in observer_part (reset mode default QC_OBSERVER).
    monitor="dataflow" (opt-in, FALLBACK-HEAD): observer None stays OPEN (fails closed at bind).
    monitor="region" (opt-in, DIE-HEAD-2): dataflow monitor whose observer walk also follows same-region links
    (multi-partition clock regions); types split once by their landed mask (exact uniform hardware).
    forward_source="clk" (opt-in, DIE-KV-13 / COORD 10-28): a forwarded clock output's landing contract
    source_clock_port is the type's ONE RTL clock input 'clk' (binders that emit a single clk port per partition, KV),
    the nearest tap name kept as source_clock_tap; default "tap" = the nearest R4 tap-grid port name (unchanged).
    band_order_by_type (opt-in): base-type -> "largest_first" reserves wide rings before narrow rings that can
    otherwise occupy their only legal corridor. The default name order and every area/reach guard are unchanged.
    band_multi_rect (opt-in, DIE-S81-47): a ring bus with no legal single band takes a multi-rect band (_storage_rects)
    instead of placement FAIL; default False keeps every compose byte-identical.
    band_use_max (CLAND-CLASS-1 11-11, default 0.5): every ring band holds the mapped CA ring reserve at <= this use
    (ca_ring_reserve40 x pack / band area), stepping up to 1.0 only where a band cannot fit; None = the old mode area."""
    if band_order_by_type is not None and (not isinstance(band_order_by_type,dict) or
            any(order not in ("name","largest_first") for order in band_order_by_type.values())):
        raise ValueError("band_order_by_type must map base types to name or largest_first")
    if forward_source not in FORWARD_SOURCES:raise ValueError(f"unknown forward_source {forward_source}")
    global FORWARD_SOURCE
    FORWARD_SOURCE=forward_source
    if monitor not in ("reset","dataflow","region"):raise ValueError(f"unknown monitor mode {monitor}")
    if band_reserve not in BAND_MODES:raise ValueError(f"unknown band_reserve {band_reserve}")
    if band_spread!=1.0 and (band_reserve!="ring_ff" or not 1.0<band_spread<=4.0):
        raise ValueError(f"band_spread {band_spread} needs band_reserve=ring_ff and 1 < spread <= 4")
    if band_ring not in ("all","ff") or (band_ring=="ff" and band_reserve!="ring_ff"):
        raise ValueError(f"band_ring {band_ring} must be all or ff (ff needs band_reserve=ring_ff)")
    if band_use_max is not None and not 0.1<=float(band_use_max)<=1.0:raise ValueError(f"band_use_max {band_use_max} not in [0.1,1]")
    global BAND_RESERVE,BAND_SPREAD,BAND_RING,BAND_USE_MAX,BAND_CLOCK_OBST
    BAND_CLOCK_OBST=bool(band_clock_obstacles)
    BAND_RESERVE=band_reserve;BAND_SPREAD=float(band_spread);BAND_RING=band_ring
    BAND_USE_MAX=None if band_use_max is None else float(band_use_max)
    if observer is not None or monitor=="reset":
        observer=dict(QC_OBSERVER if observer is None else observer)
        missing=[k for k in ("module","instance_suffix","fault_port","ready_port") if not observer.get(k)]
        if missing:raise ValueError(f"clock landing observer spec missing {missing}")
        _observer_relay_cycles(observer)   # ROW-18: validate ready_relay / ready_relay_xy_um up front
    original=copy.deepcopy(plan);raw=copy.deepcopy(plan)
    clear_generated_landing_infra(raw)
    _fill_ft_windows(raw,plan_path)
    _fill_port_windows(raw,plan_path,table)
    base_type={p["name"]:p["type"] for p in raw["partitions"]}
    req=CL.requirements(raw,table)
    pports={p["id"]:p for p in raw["ports"]}
    ins=defaultdict(dict);outs=defaultdict(set)
    for r in table["ports"]:
        pr=pports[r["port"]]
        ins[r["dst"]][pr["dst"]["bus"]]=dict(r,src_bus=pr["src"]["bus"],dst_bus=pr["dst"]["bus"])
        outs[r["src"]].add(pr["src"]["bus"])
    region={}
    for p in raw["partitions"]:
        t=raw["partition_types"][p["type"]];x,y=p["origin_um"];w,h=t["outline_um"]
        rs=[r["tag"] for r in table["regions"] if r["box_um"][0]<=x+w/2<r["box_um"][2] and r["box_um"][1]<=y+h/2<r["box_um"][3]]
        if len(rs)!=1:raise ValueError(f"part{p['name']} has no unique whole clock region")
        region[p["name"]]=rs[0]
    if monitor=="dataflow":     # opt-in (FALLBACK-HEAD): uniform per-type monitor on the data crossings, no cohort split
        return _compose_dataflow(raw,plan_path,table,pports,ins,outs,region,base_type,observer_part,observer)
    if monitor=="region":
        _split_by_landed_mask(raw,plan_path,ins,outs,table,pports)
        return _compose_dataflow(raw,plan_path,table,pports,ins,outs,region,base_type,observer_part,observer,
                                 intra=_intra_links(raw,table,region))
    # Pin the existing reset-entry choices before splitting replicated types.
    # Parent/child graph can refine after OUT-site cohorts shrink, so repeat the
    # exact active-child hardware partition until no further type splits occur.
    P=S.Plan(raw,plan_path);W=RT.wf_plan(P)
    raw.setdefault("reset",{}).setdefault("in_sites",{}).update({tn:t["in_um"] for tn,t in W["types"].items() if "in_um" in t})
    def hard_xy(pn):
        # Hard partition: the ring lands at the digital edge (soft wrapper,
        # received window); the monitor leaves at the delivered-reset entry.
        if not ins[pn]:raise ValueError(f"hard partition {pn} is active without a local landing")
        return _reset_entry_xy(W,raw,P.parts[pn]["type"])
    for _ in range(len(raw["partitions"])+1):
        P=S.Plan(raw,plan_path);W=RT.wf_plan(P)
        monitor_parent=_collector_graph(P,W,observer_part)
        active={pn for pn, bs in ins.items() if bs}
        for pn in list(active):
            q=pn
            while monitor_parent[q] is not None:
                q=monitor_parent[q];active.add(q)
        children=defaultdict(list)
        for pn in sorted(active):
            par=monitor_parent[pn]
            if par is not None:
                end=_monitor_endpoints(P,W,pn,par,hard_xy)
                children[par].append(dict(part=pn,node=end["dst_node"],xy_um=end["dst_xy"],seam=region[pn]!=region[par]))
        signatures={}
        for pn,p in P.parts.items():
            ch=sorted(children[pn],key=lambda c:(c["xy_um"],c["seam"],c["part"]))
            up=_monitor_endpoints(P,W,pn,monitor_parent[pn],hard_xy) if pn in active and monitor_parent[pn] is not None else None
            signatures[pn]=dict(inputs=sorted(ins[pn]),outputs=sorted(outs[pn]),active=pn in active,observer=pn==observer_part,
                up_xy=up["src_xy"] if up else None,
                up_seam=pn in active and monitor_parent[pn] is not None and region[pn]!=region[monitor_parent[pn]],
                children=[dict(xy_um=c["xy_um"],seam=c["seam"]) for c in ch],
                **({"ca_relay":_ca_relay(table,pn)} if _ca_relay(table,pn) else {}),
                **(_ca_mask(table,pports,pn,ins,outs) if CL.ca_mixed(table.get("count_aligned")) else {}))
        groups=defaultdict(lambda:defaultdict(list))
        for pn,p in P.parts.items():groups[p["type"]][json.dumps(signatures[pn],sort_keys=True)].append(pn)
        split=False
        for tn,cohorts in groups.items():
            if len(cohorts)==1:continue
            split=True;old=raw["partition_types"].pop(tn)
            for sig,names in cohorts.items():
                base=base_type[names[0]];name=base+"__cl"+hashlib.sha256((tn+sig).encode()).hexdigest()[:8]
                clone=copy.deepcopy(old);clone["module"]=name;clone["landing_base_type"]=base
                clone["note"]=clone.get("note","")+f";clock landing cohort from{base} (exact local monitor children)"
                raw["partition_types"][name]=clone
                if "in_um" in W["types"].get(tn,{}):raw["reset"]["in_sites"][name]=W["types"][tn]["in_um"]
                ko=raw["reset"].get("keep_outs") or {}
                if tn in ko:ko[name]=list(ko[tn])    # S81-TYPEMERGE R3a: a cohort clone keeps the family union of reset outs
                for p in raw["partitions"]:
                    if p["name"] in names:p["type"]=name
        if not split:break
    else:raise ValueError("clock landing cohort refinement did not terminate")
    # Final topology is the topology the new wrappers and ports actually use.
    P=S.Plan(raw,plan_path);W=RT.wf_plan(P)
    bytype={};placement_failures=[];monitor_edges=[]
    use_global=BAND_USE_MAX
    for tn,t in raw["partition_types"].items():
        # S81-CA-BAND: band_use_max_by_type {type: use}: only the named types take a tighter (higher-use) band
        BAND_USE_MAX=float((band_use_max_by_type or {}).get(tn,use_global)) if (band_use_max_by_type or {}).get(tn,use_global) is not None else None
        pn=next(pn for pn,p in P.parts.items() if p["type"]==tn)
        sig=signatures[pn];hard=bool(t.get("hard"))
        if hard and children[pn]:raise ValueError(f"hard partition type {tn} would collect monitor children")
        # Hard partitions carry no generated reset tree: the landing ring and
        # its one collector live in the soft wrapper on the delivered reset
        # (the same reset the wrapper's own ft stations use).
        if pn in active and hard:
            if len(ins[pn])!=1:raise ValueError(f"hard partition {pn}: exactly one landing per hard wrapper supported, got {sorted(ins[pn])}")
            tree=_hard_tree(hard_xy(pn),_bus_xy(t,next(iter(ins[pn]))))
        else:tree=RT.for_type(P,tn) if pn in active else None
        info=dict(base_type=base_type[pn],mask=sig,tree=tree,local_sources=[],children=[],up_parent=monitor_parent[pn] if pn in active else None,
                  reset_entry_um=W["types"].get(tn,{}).get("in_um"),bands={},bus_geometry=copy.deepcopy(t.get("_cland_geom",{})))
        used=[];phy=phy_supply_rects(P,tn);resets=_reset_sites_for_type(raw,tn,tree,base_type[pn])
        landings=sorted(ins[pn].items())
        band_order=(band_order_by_type or {}).get(base_type[pn],(band_order_by_type or {}).get("*","name"))   # "*" = every type (S81-CA-BAND)
        if band_order=="largest_first":
            landings.sort(key=lambda row:(-int(row[1]["width"]),row[0]))
            info["band_order"]=band_order
        for fb,fx in sorted(((t.get("clock") or {}).get("band_fixed_um") or {}).items()):   # frozen bands first: moved bands avoid them
            if fx.get("rect_um"):used+=[list(x) for x in (fx.get("rects_um") or [fx["rect_um"]])]
        for bus,r in landings:
            point=_bus_xy(t,bus)
            if hard:tap=None
            else:
                tapxy={int(r["q"].split("rst_n_t")[1]):r["xy"] for r in tree["relays"] if r["q"].startswith("rst_n_t")}
                tap=min(range(RT.consumer_count(tree)),key=lambda i:abs(tapxy[i][0]-point[0])+abs(tapxy[i][1]-point[1]))
            band=None
            fx=((t.get("clock") or {}).get("band_fixed_um") or {}).get(bus)
            if fx and fx.get("rect_um"):
                # S81-BANDTAP-1115 (COORD 11-15 FABLE-PD-S81-1200 A): a frozen band (rows carry the rects composed earlier, or a
                # moved rect) is taken as is: taps and bands stop chasing each other
                band=_frozen_band(fx)
            try:
                bp=((t.get("clock") or {}).get("band_place_um") or {}).get(bus)
                if band is None and bp and band_multi_rect:        # S81-BANDTAP-1115 r186: placement region + minimum area for this bus
                    try:
                        band=_storage_rects_staged(t,bus,int(r["width"]),used,phy=phy,resets=resets,place=bp)
                        band["band_place_um"]=bp;used+=band.get("rects_um") or [band["rect_um"]]
                    except ValueError:band=None
                if band is None and _tap_reach(t) and band_multi_rect:      # S81-BANDTAP-1115: tap-reach types take the reach-masked search first
                    for k in (1.0,1.5,2.0):                     # widest reach last; none = the plain search below
                        try:
                            band=_storage_rects_staged(t,bus,int(r["width"]),used,phy=phy,resets=resets,reach_k=k)
                            band["tap_reach_um"]=round(_tap_reach(t)[0]*k,3);used+=band.get("rects_um") or [band["rect_um"]];break
                        except ValueError:band=None
                if band is None:band=_storage_band(t,bus,int(r["width"]),used,phy=phy,resets=resets);used.append(band["rect_um"])
            except ValueError as e:
                band=None
                if band_multi_rect:
                    try:band=_storage_rects_staged(t,bus,int(r["width"]),used,phy=phy,resets=resets);used+=band.get("rects_um") or [band["rect_um"]]
                    except ValueError:band=None
                if band is None:
                    placement_failures.append(dict(type=tn,bus=bus,error=str(e)));band=dict(placement="FAIL",rect_um=None)
            band["instance"]="u_cland_"+bus
            info["bands"][bus]=band
            status=None
            if not hard and band.get("rect_um") and abs(tapxy[tap][0]-point[0])+abs(tapxy[tap][1]-point[1])>405:
                # The ring's ready/fault flops sit in its band, not at the pin.
                # Only when the pin is beyond reach of every tap (QC never is)
                # the collector tap is chosen from the band centre instead.
                x0,y0,x1,y1=band["rect_um"];status=[round((x0+x1)/2,3),round((y0+y1)/2,3)]
                tap=min(range(RT.consumer_count(tree)),key=lambda i:abs(tapxy[i][0]-status[0])+abs(tapxy[i][1]-status[1]))
            info["local_sources"].append(dict(name=bus,ready="landing_ready_"+bus,fault="landing_fault_"+bus,tap=tap,
                xy_um=status or point,pin_xy_um=point,band=band,**(dict(node=tree["leaf_node"],reset="delivered") if hard else {})))
            b=_scalar(t,"fclk_in_"+bus,"in",point,"clock");t.setdefault("buses",[]).append(b)
            t.setdefault("clock",{}).setdefault("edge_clocks",[]).append(dict(port=b["name"],tap_um=point,period_mult=1,
                note="source-forwarded ring write clock; actual source-export/window STA required"))
            if CL.ca_port(table.get("count_aligned"),r["port"]):t["buses"].append(_scalar(t,"cland_fstart_in_"+bus,"in",point,"ctl",shift=2.16*4))
        for bus in sorted(outs[pn]):
            t.setdefault("buses",[]).append(_scalar(t,"fclk_out_"+bus,"out",_bus_xy(t,bus),"clock"))
            if (pn,bus) in _ca_out_buses(table,pports):t["buses"].append(_scalar(t,"cland_fstart_out_"+bus,"out",_bus_xy(t,bus),"ctl",shift=2.16*4))
        _ca_relay_pins(t,table,pn,ins[pn],outs[pn])
        if pn in active:
            if monitor_parent[pn] is None and hard:raise ValueError(f"hard partition {pn} cannot be the monitor root")
            if monitor_parent[pn] is None:
                tap=RT.leaf_tap(P,tn);node=f"rst_n_t{tap}"
                point=next(r["xy"] for r in tree["relays"] if r["q"]==node)
            else:
                end=_monitor_endpoints(P,W,pn,monitor_parent[pn],hard_xy);node=end["src_node"];point=end["src_xy"]
                for j,kind in enumerate(("ready","fault")):
                    t.setdefault("buses",[]).append(_scalar(t,"cland_up_"+kind,"out",point,"ctl",shift=2.16*(j+2)))
                if sig["up_seam"]:t.setdefault("buses",[]).append(_scalar(t,"fclk_out_cland_up","out",point,"clock",shift=2.16))
            info.update(collector_root_node=node,collector_root_xy=point)
            ch=sorted(children[pn],key=lambda c:(c["xy_um"],c["seam"],c["part"]))
            for i,c in enumerate(ch):
                row=dict(c,index=i,ready=f"cland_dn_ready_{i}",fault=f"cland_dn_fault_{i}")
                for j,kind in enumerate(("ready","fault")):
                    t.setdefault("buses",[]).append(_scalar(t,f"cland_dn_{kind}_{i}","in",c["xy_um"],"ctl",shift=2.16*(j+2)))
                if c["seam"]:
                    b=_scalar(t,f"fclk_in_cland_dn_{i}","in",c["xy_um"],"clock",shift=2.16)
                    t.setdefault("buses",[]).append(b);t["clock"].setdefault("edge_clocks",[]).append(dict(port=b["name"],tap_um=c["xy_um"],period_mult=1,
                        note="reverse monitor forwarded clock; 2bit landed ring, boot-only cost"))
                if c["seam"]:
                    monbus=f"cland_dn_ready_{i}"
                    fxm=((t.get("clock") or {}).get("band_fixed_um") or {}).get(f"monitor_{i}")   # frozen (S81-BANDTAP-1115)
                    # MONITOR-PIN (S81-MONITOR-PIN-1745): a frozen seat > the rule from its cland_dn pin is searched again
                    stale=bool(fxm and fxm.get("rect_um") and monitor_seat_um(fxm["rect_um"],c["xy_um"])>CBC.MONITOR_PIN_REACH_UM)
                    try:
                        if fxm and fxm.get("rect_um") and not stale:band=copy.deepcopy(fxm)
                        else:
                            band=_storage_band(t,monbus,2,used,has_epoch=False,phy=phy,resets=resets);used.append(band["rect_um"])
                            if stale:band.update(reseated_from_um=list(fxm["rect_um"]),reseat=MONITOR_RESEAT_NOTE)
                    except ValueError as e:
                        band=None
                        if band_multi_rect:        # S81-CA-BAND: the 2-bit monitor ring takes the same notched band as a landing
                            try:band=_storage_rects_staged(t,monbus,2,used,has_epoch=False,phy=phy,resets=resets);used+=band.get("rects_um") or [band["rect_um"]]
                            except ValueError:band=None
                        if band is None:
                            placement_failures.append(dict(type=tn,bus=monbus,error=str(e)));band=dict(placement="FAIL",rect_um=None)
                    band["instance"]=f"u_cland_monitor_{i}"
                    if band.get("rect_um") and monitor_seat_um(band["rect_um"],c["xy_um"])>CBC.MONITOR_PIN_REACH_UM:
                        placement_failures.append(dict(type=tn,bus=monbus,error=(
                            f"MONITOR-PIN: monitor_{i} seat {band['rect_um']} is {monitor_seat_um(band['rect_um'],c['xy_um']):.0f} um "
                            f"from its cland_dn pin {c['xy_um']} (> {CBC.MONITOR_PIN_REACH_UM:g})")))
                    info["bands"][f"monitor_{i}"]=band
                info["children"].append(row)
        bytype[tn]=info
    # Separate physical transport: clock and monitor ports never carry epochs.
    for r in table["ports"]:
        pr=pports[r["port"]]
        raw["ports"].append(dict(id="cland_clk__"+r["port"],src=dict(part=r["src"],bus="fclk_out_"+pr["src"]["bus"]),
            dst=dict(part=r["dst"],bus="fclk_in_"+pr["dst"]["bus"]),width=1,kind="clock",epoch=False))
        if CL.ca_port(table.get("count_aligned"),r["port"]):
            # count-aligned form (MESO-INTEG-1): the sender's start rides beside the bus (ring write-count reset and,
            # on a start-tree port, the receiver's origin sync input); registered both ends, boot only
            raw["ports"].append(dict(id="cland_start__"+r["port"],src=dict(part=r["src"],bus="cland_fstart_out_"+pr["src"]["bus"]),
                dst=dict(part=r["dst"],bus="cland_fstart_in_"+pr["dst"]["bus"]),width=1,kind="ctl",epoch=False))
    _ca_relay_ports(raw,table)
    _ca_strap_pins(raw,table)
    tstart=_ca_start_pins(raw,table)
    for pn in sorted(active):
        par=monitor_parent[pn]
        if par is None:continue
        ch=sorted(children[par],key=lambda c:(c["xy_um"],c["seam"],c["part"]))
        i=next(i for i,c in enumerate(ch) if c["part"]==pn)
        for kind in ("ready","fault"):
            raw["ports"].append(dict(id=f"cland_mon_{kind}__{pn}",src=dict(part=pn,bus="cland_up_"+kind),
                dst=dict(part=par,bus=f"cland_dn_{kind}_{i}"),width=1,kind="ctl",epoch=False))
        seam=region[pn]!=region[par]
        if seam:raw["ports"].append(dict(id="cland_mon_clk__"+pn,src=dict(part=pn,bus="fclk_out_cland_up"),
            dst=dict(part=par,bus=f"fclk_in_cland_dn_{i}"),width=1,kind="clock",epoch=False))
        end=_monitor_endpoints(P,W,pn,par,hard_xy);a=P.to_die(pn,end["src_xy"]);b=P.to_die(par,end["dst_xy"])
        monitor_edges.append(dict(src=pn,dst=par,dst_index=i,seam=seam,hop_um=abs(a[0]-b[0])+abs(a[1]-b[1]),
            data_cycles_added=0,boot_transport_extra_cycles=3 if seam else STATUS_FACE_CYCLES))
    root=observer_part
    side=copy.deepcopy(table);side["added_cycles_per_crossing"]="count_aligned" if table.get("count_aligned") else 3
    if tstart:side["count_aligned"]["start_pins"]=tstart
    side["collector"]=dict(root=root,observer=dict(part=root,**_observer_row(observer)),
        parts={pn:dict(type=P.parts[pn]["type"],parent=monitor_parent[pn],active=pn in active)
        for pn in P.parts},types=bytype,edges=monitor_edges,base_type_by_part=base_type,
        reset_max_release=W["max_release"],max_die_hop_um=max([e["hop_um"] for e in monitor_edges]or[0]),
        placement_failures=placement_failures,physical_qualified=False,
        start_contract="START waits for registered root ready; root fault is observed; raw-reset ring training beforeSTART")
    # Conservative deterministic boot budget from the actual rerooted graph.
    # All local rings train in parallel; charging another full training budget
    # at each region seam also covers a late upstream ready transition.
    deadlines={};local_depths={}
    for pn in sorted(active):
        inf=bytype[P.parts[pn]["type"]];tree=inf["tree"];rootnode=inf["collector_root_node"]
        if tree.get("hard"):local_depths[pn]=len(tree["relays"])+1;continue
        adj=defaultdict(list)
        for r in tree["relays"]:adj[r["q"]].append(r["d"]);adj[r["d"]].append(r["q"])
        distances={rootnode:0};todo=[rootnode]
        while todo:
            n=todo.pop()
            for q in adj[n]:
                if q not in distances:distances[q]=distances[n]+1;todo.append(q)
        nodes=[f"rst_n_t{s['tap']}" for s in inf["local_sources"]]+[c["node"] for c in inf["children"]]
        local_depths[pn]=max([distances[n]+1 for n in nodes]or[0])
    def deadline(pn):
        if pn in deadlines:return deadlines[pn]
        child=[deadline(c["part"])+(21 if c["seam"] else STATUS_FACE_CYCLES) for c in children[pn]]
        deadlines[pn]=max([W["max_release"]+21]+child)+local_depths[pn]
        return deadlines[pn]
    side["collector"]["boot_budget"]=dict(raw_reset_release_max_cycles=W["max_release"],
        ring_train_max_cycles=21,local_registered_depths=local_depths,
        ready_at_glue_max_cycles=deadline(root)+_observer_relay_cycles(observer),observer_input_capture_cycles=1,
        **({"observer_ready_relay_cycles":_observer_relay_cycles(observer)} if _observer_relay_cycles(observer) else {}),
        contract="Cycles after external reset release, clocks running continuously; START is also gated by actual registered ready, never this budget alone.",
        physical_clock_phase_qualified=False,data_cycles_added=0)
    return _finish(raw,P,bytype,pports,side)



def settle_floor(side):
    """START-SETTLE (P-STALE-TABLE, QC-R3-TREERTL 11-27): the die START (ot_dp_landing_root SETTLE = count_aligned.root_settle_cycles) must
    not fire before the last partition leaves reset, so SETTLE >= the collector ready bound of THIS plan (max wavefront release + ring
    training + chain depths = boot_budget.ready_at_glue_max_cycles, derived from the bound plan, never a constant).  The 64 of
    count_align_bind --root-settle is only a floor.  Returns the settle in force (None without a count_aligned table / boot budget)."""
    ca=side.get("count_aligned");bb=(side.get("collector") or {}).get("boot_budget")
    if not ca or not isinstance(bb,dict) or bb.get("ready_at_glue_max_cycles") is None:return None
    need=int(bb["ready_at_glue_max_cycles"])
    have=int(ca.get("root_settle_cycles",64))
    if have<need:ca["root_settle_cycles"]=need
    return int(ca["root_settle_cycles"])


def _finish(raw,P,bytype,pports,side):
    # A measured SOURCE control contract survives regeneration only for the
    # same complete sidecar identity. Other graphs keep an incomplete estimate;
    # neither form grants physical clock qualification or replaces live ready.
    if side.get("source_boot_readiness_contract"):
        import source_boot_readiness as SBR
        side=SBR.reapply(side)
        # Metadata identity cannot prove that emitter templates/primitive RTL
        # stayed unchanged. Require the fresh full emitted-RTL comparison.
        side["collector"]["boot_budget"]["source_causal_bound_qualified"]=False
        side["collector"]["boot_budget"]["emitted_RTL_requalification_required"]=True
        side["source_boot_readiness_contract"]["emitted_RTL_requalification_required"]=True
    elif isinstance(side.get("collector",{}).get("boot_budget"),dict):
        # sidecars without a boot budget (every non-KV die) are left untouched
        side["collector"]["boot_budget"]["source_causal_bound_qualified"]=False
    settle_floor(side)
    # These are clock/reset-adjacent infrastructure pins, like existing tap
    # and wavefront pins. They are NOT ordinary aligned functional bus ports
    # and do not create fictitious R8 lanes. Keep exact physical endpoint and
    # registered-hop contracts in the infrastructure model instead.
    import gen_phys as GP
    for tn,t in raw["partition_types"].items():
        special=[b for b in t.get("buses",[]) if b["name"].startswith(("fclk_","cland_"))]
        pins=[];w,h=t["outline_um"]
        for b in special:
            at=sum(b["window_um"])/2;f=b["face"]
            point=([2.16 if f=="W" else w-2.16,at] if f in "EW" else [at,2.16 if f=="S" else h-2.16])
            # Optional physically sited count-origin input, beside its actual
            # measured capture tap. The default face-derived pins are unchanged.
            capture=t.get("clock",{}).get("start_capture_um")
            if b["name"]==CL.START_PIN_IN and capture is not None:
                if len(capture)!=2 or not all(math.isfinite(float(v)) for v in capture) or not (0<float(capture[0])<w and 0<float(capture[1])<h):
                    raise ValueError(f"{tn}: invalid START capture site {capture}")
                point=list(map(float,capture))
            point=list(GP._snap_tap(P,*point))
            pin=dict(name=b["name"],dir=b["dir"],kind=b["kind"],layer=P.layer_budget["partition_signal_max"],
                     xy_um=point,epoch=False)
            if pin["kind"]=="clock" and pin["dir"]=="in":
                ec=next(e for e in t["clock"]["edge_clocks"] if e["port"]==b["name"])
                ec["tap_um"]=point
            if pin["kind"]=="clock" and pin["dir"]=="out":
                roots=GP.die_normal_clock_pins(P,tn)
                if not roots:raise ValueError(f"{tn}: no normal clock tap to forward")
                tap=min(roots,key=lambda r:abs(r[1]-point[0])+abs(r[2]-point[1]))[0]
                if FORWARD_SOURCE=="clk":
                    pin["source_clock_port"]="clk";pin["source_clock_tap"]=tap
                else:
                    pin["source_clock_port"]=tap
            pins.append(pin)
        if pins:
            t["clock"]["landing_contract"]=dict(pins=pins,bands=bytype[tn]["bands"],
                base_type=bytype[tn]["base_type"],registered_monitor=bytype[tn]["mask"]["active"],
                physical_qualified=False,collector_tree=bytype[tn]["tree"],
                collector_root_node=bytype[tn].get("collector_root_node"),
                collector_local_sources=bytype[tn]["local_sources"],
                collector_children=bytype[tn]["children"],
                **({"monitor":bytype[tn]["mask"]["monitor"]} if bytype[tn]["mask"].get("monitor") in ("dataflow","region") else {}))
        t["buses"]=[b for b in t.get("buses",[]) if b not in special]
    # DIE-QC-67 PINDUP 11-03: a new plan is written with its landing pins on separate sites (see schema.Plan for old ones)
    import landing_contract as LC
    from types import SimpleNamespace
    Q=SimpleNamespace(types=raw["partition_types"],layers=getattr(P,"layers",None),layer_budget=P.layer_budget)
    for tn in sorted(raw["partition_types"]) if Q.layers else ():
        sep=LC.separate_pins(Q,tn)
        if sep is not None:raw["partition_types"][tn]=sep
    infra_edges=[]
    for pr in raw["ports"]:
        if pr["id"] in pports:continue
        if S.DIE_PART in (pr["src"]["part"],pr["dst"]["part"]):continue
        infra_edges.append(dict(id=pr["id"],src=pr["src"],dst=pr["dst"],kind=pr["kind"],width=1,
            epoch=False,max_hop_um=405,source_registered=pr["kind"]=="ctl",capture_registered=pr["kind"]=="ctl"))
    raw["ports"]=[pr for pr in raw["ports"] if pr["id"] in pports]
    ca=side.get("count_aligned")
    raw["clock"]["landing_network"]=dict(edges=infra_edges,root_observer=side["collector"]["observer"],
        data_cycles_per_crossing="count_aligned" if ca else 3,physical_qualified=False,
        **({"count_aligned_cycles":{p:int(c["sched_lat"]) for p,c in ca["ports"].items()},
            "count_aligned_bind":{k:ca[k] for k in ("schema","root","pad","root_settle_cycles")}} if ca else {}),
        # CA-MIXED-1: per-landing form; crossings outside count_aligned_cycles are rings priced at ring_cycles (or 3)
        **({"count_aligned_mixed":True,"ring_cycles":{p:int(n) for p,n in sorted((ca.get("ring_cycles") or {}).items())}}
           if CL.ca_mixed(ca) else {}))
    if ca and ca.get("start_pins"):
        # DIE-HEAD-21 (COORD 10-28 22:37): declare the external START-tree pins (die start stages) in the plan;
        # landing_contract.check proves the declaration (and, given the sidecar, that it equals this start tree)
        import landing_contract as LC
        raw["clock"]["landing_network"]["start_tree"]=LC.start_declaration(ca["start_pins"],
            {p["name"]:p["type"] for p in raw["partitions"]},
            {tn:{q["name"]:q["dir"] for q in t.get("clock",{}).get("landing_contract",{}).get("pins",[])}
             for tn,t in raw["partition_types"].items()},
            {(e[s]["part"],e[s]["bus"]) for e in infra_edges for s in ("src","dst")})
    for t in raw["partition_types"].values():t.pop("_cland_geom",None)
    return raw,side


# DIE-KV-32 10-29 (opt-in, fix-only): a plan composed with band_reserve="live"/"padded" sizes each storage band from the
# pre-CA ring (612 non-flop cells per 64-bit chunk); the count-aligned ring maps ~1.7x that (KV io_ft u_cland_ft0_i W=523:
# 11853 cells / 2721 flops, 3902 um2 reserved at 40 % fill in a 2641 um2 band; hroot ft10_i W=33: 351 in 317, CHECKED
# 3_3_place_gp "no legal nonoverlapping row/site in reserved band"). resize_undersized_bands re-sizes, in the named
# types only, every ring band whose area is below the ring_ff reserve (ring flop count x measured footprint), with the
# same _storage_band search (405-um reach, macro/island/clock-site/FT-site/other-band free); bands that already meet the
# reserve and do not overlap a PHY supply-region hard blockage (DIE-KV-42), monitor bands and all other types stay
# byte-identical.
def ring_ff_reserve_um2(width,has_epoch=True):
    rw=64*math.ceil((int(width)+int(has_epoch))/64)
    return (5*rw+160)*RING_FF_RESERVE_UM2*RING_FF_PACK


def resize_undersized_bands(plan,sidecar,types,use_max=None):
    """use_max (CLAND-CLASS-1 11-11, opt-in; None = byte-identical): a band is undersized also when its CA ring reserve
    use (band_use) exceeds use_max, and is re-searched with the same band-use floor as compose(band_use_max=)."""
    global BAND_RESERVE,BAND_SPREAD,BAND_RING,BAND_USE_MAX
    geoms=sidecar["collector"]["types"];out=copy.deepcopy(plan);report=[]
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING);saved_use=BAND_USE_MAX
    if use_max is not None and not 0.1<=float(use_max)<=1.0:raise ValueError(f"use_max {use_max} not in [0.1,1]")
    BAND_USE_MAX=None if use_max is None else float(use_max)
    global FACE_CROSSING
    saved_fc=FACE_CROSSING
    BAND_RESERVE,BAND_SPREAD,BAND_RING,FACE_CROSSING="ring_ff",1.0,"all",True
    # DIE-KV-42: the PHY supply regions (pdn.tcl hard blockages) need the die frame; a bare types-only plan has none
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        for tn in types:
            t=out["partition_types"][tn];bands=t["clock"]["landing_contract"]["bands"]
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=_reset_sites_for_type(out,tn,geoms[tn].get("tree"),t["clock"]["landing_contract"].get("base_type"))
            tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            # DIE-QC-97 11-09: decide EVERY band to resize first.  A band being resized is no obstacle to the others
            # until it has its new rect (its old rect is about to move), and the widest bus goes first so it keeps the
            # rect on its own pin window (sle_hc1 b_hw_i 1573 bits was pushed 104 um along its face by rs_n1's OLD
            # rect, which was then itself moved).  Bands that meet the reserve stay byte-identical obstacles.
            todo={}
            for bus in sorted(bands):
                b=bands[bus]
                if bus.startswith("monitor_") or not b.get("rect_um"):continue
                # KV-CLAND-CLIP 12-16: a hard-ring band reserves no rows at all (its ring is a macro), so the
                # ring_ff reserve test below is not a statement about it.  39 of the 69 drifted records on C5
                # carry this pass's resized_from_um.
                if hard_ring_band(b,t,bus):
                    _hard_ring_skip(report,tn,bus,b,"not re-sized: a hard-ring band holds no ring flops to reserve for")
                    continue
                x0,y0,x1,y1=b["rect_um"];need=ring_ff_reserve_um2(b["width"])
                if use_max is not None:   # CLAND-CLASS-1: the band-use floor replaces the padded ring_ff need
                    need=ca_ring_reserve40_um2(b["width"],ring_place=b.get("ring_place","all"))*RING_FF_PACK/float(use_max)
                inphy=any(_rect_overlap(b["rect_um"],o) for o in phy)   # DIE-KV-42: inside a hard PHY supply region
                inrst=any(_rect_overlap(b["rect_um"],o) for o in resets)   # FLOW-7: over a reset relay/collector site
                if (x1-x0)*(y1-y0)+1e-6>=need and not inphy and not inrst:continue
                todo[bus]=(need,inphy,inrst)
            done=set()
            for bus in sorted(todo,key=lambda k:(-int(bands[k]["width"]),k)):
                b=bands[bus];x0,y0,x1,y1=b["rect_um"];need,inphy,inrst=todo[bus]
                used=[list(o["rect_um"]) for k,o in bands.items()
                      if k!=bus and o.get("rect_um") and (k not in todo or k in done)]
                BAND_RING=b.get("ring_place","all") if use_max is not None else "all"   # CLAND-CLASS-1: floor per ring form
                try:nb=_storage_band(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                except ValueError as e:
                    if use_max is None:raise
                    # CLAND-CLASS-1: no legal band even at use 1.0 -> the band stays byte-identical, reported (advisory)
                    report.append(dict(type=tn,bus=bus,old_um2=round((x1-x0)*(y1-y0),1),reserve_um2=round(need,1),
                                       new_rect_um=None,band_use=round(band_use(b["width"],(x1-x0)*(y1-y0),
                                       ring_place=b.get("ring_place","all")),4),band_use_target=None,error=str(e)))
                    done.add(bus);continue
                finally:BAND_RING="all"
                # DIE-QC-97 11-09: the search runs with BAND_RING="all", so carry the band's own ring_place (DIE-HEAD-13
                # "ff") forward; dropping it silently changed the landing placement form of the resized band (plan_pv hc1)
                if "ring_place" in b:nb["ring_place"]=b["ring_place"]
                nb.update(instance=b.get("instance","u_cland_"+bus),resized_from_um=list(b["rect_um"]),
                          resize="DIE-KV-42 band overlapped a PHY supply-region hard blockage (pdn.tcl)" if inphy else
                          "FLOW-7 band overlapped a reset relay/collector site (landing_place collector box)" if inrst else
                          "DIE-KV-32 ring_ff reserve (undersized for the CA ring)" if use_max is None else
                          f"CLAND-CLASS-1 CA ring reserve use > {use_max} (band-use floor)")
                report.append(dict(type=tn,bus=bus,old_um2=round((x1-x0)*(y1-y0),1),reserve_um2=round(need,1),
                                   new_rect_um=nb["rect_um"],hop_um=nb["max_pin_to_band_hop_um"],
                                   **({} if use_max is None else dict(band_use=nb.get("band_use"),
                                                                      band_use_target=nb.get("band_use_target")))))
                bands[bus]=nb;done.add(bus)
            # DIE-QC-97 11-09 (cbf_q00__cl870de686 GRT-0116): a wide ring band that covers less than half of its own pin
            # window (most bits run along the face to reach it) is searched again with every other band as obstacle;
            # the new rect is taken only if its crossing demand is lower, else the band stays byte-identical.
            for bus in sorted(bands,key=lambda k:(-int(bands[k].get("width") or 0),k)):
                b=bands[bus]
                if bus.startswith("monitor_") or not b.get("rect_um") or int(b.get("width") or 0)<RELOCATE_MIN_BITS:continue
                dm0,_=face_crossing(tt,bus,b["rect_um"],int(b["width"]))
                if dm0<=RELOCATE_OFF_WINDOW*int(b["width"]):continue
                used=[list(o["rect_um"]) for k,o in bands.items() if k!=bus and o.get("rect_um")]
                try:nb=_storage_band(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                except ValueError:continue
                dm1,_=face_crossing(tt,bus,nb["rect_um"],int(b["width"]))
                if dm1>=dm0-0.5:continue
                if "ring_place" in b:nb["ring_place"]=b["ring_place"]
                nb.update(instance=b.get("instance","u_cland_"+bus),resized_from_um=list(b["rect_um"]),
                          resize="DIE-QC-97 off-window face band relocated onto its pin window (face crossing)")
                x0,y0,x1,y1=b["rect_um"]
                report.append(dict(type=tn,bus=bus,old_um2=round((x1-x0)*(y1-y0),1),reserve_um2=round(ring_ff_reserve_um2(b["width"]),1),
                                   new_rect_um=nb["rect_um"],hop_um=nb["max_pin_to_band_hop_um"],
                                   crossing_bits=[round(dm0,1),round(dm1,1)]))
                bands[bus]=nb
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING=saved;FACE_CROSSING=saved_fc;BAND_USE_MAX=saved_use
    return out,report


compose.__doc__=_compose.__doc__


def band_use_report(plan,use_max=0.5):
    """advisory (CLAND-CLASS-1 11-11): every ring band of every type with its CA ring reserve use; over = use > use_max"""
    rows=[]
    for tn,t in sorted((plan.get("partition_types") or {}).items()):
        for bus,b in sorted((((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).items()):
            if bus.startswith("monitor_") or b.get("width") is None:continue
            rs=b.get("rects_um") or ([b["rect_um"]] if b.get("rect_um") else [])
            if not rs:continue
            rp=b.get("ring_place","all");a=sum((r[2]-r[0])*(r[3]-r[1]) for r in rs);u=band_use(b["width"],a,ring_place=rp)
            rows.append(dict(type=tn,bus=bus,width=int(b["width"]),ring_place=rp,area_um2=round(a,1),
                             reserve40_um2=round(ca_ring_reserve40_um2(b["width"],ring_place=rp),1),use=round(u,3),over=u>use_max+1e-9,
                             reserve_fits=u<=1.0+1e-9))
    return rows


def face_home_types(plan):
    """budgets.cland_face_home_types (types or unsplit base names); [] = no type re-homed"""
    sel=list((plan.get("budgets") or {}).get("cland_face_home_types") or [])
    return [tn for tn in sorted(plan.get("partition_types",{})) if tn in sel or tn.split("__")[0] in sel]


def rehome_far_bands(plan,sidecar,types=None,far_um=None):
    """DIE-QC-97 11-10 (fix-only, opt-in: the named types, default budgets.cland_face_home_types).  Every ring band
    with pin geometry (sidecar-inferred seam/port window OR the type's own declared bus face/window) of
    >= RELOCATE_MIN_BITS bits that sits more than far_um from its own pin face, or covers less than half of its pin
    window along the face, is searched again as ONE set: widest first, the old rects of the set are no obstacle, every
    other band stays a byte-identical obstacle, with FACE_CROSSING and FACE_HOME (clamped corner-window face strip).  A
    new rect is kept only if it is nearer its face with its crossing within the strip cap, or crosses fewer bits while
    staying within far_um of its face; otherwise the band keeps its rect, which must
    then be clear of the bands already moved (else ValueError: no partial plan).  Types not named: byte-identical."""
    global BAND_RESERVE,BAND_SPREAD,BAND_RING,FACE_CROSSING,FACE_HOME
    types=face_home_types(plan) if types is None else list(types)
    far=FACE_HOME_FAR_UM if far_um is None else float(far_um)
    geoms=sidecar["collector"]["types"];out=copy.deepcopy(plan);report=[]
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING,FACE_CROSSING,FACE_HOME)
    BAND_RESERVE,BAND_SPREAD,BAND_RING,FACE_CROSSING,FACE_HOME="ring_ff",1.0,"all",True,True
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        for tn in types:
            t=out["partition_types"][tn];bands=t["clock"]["landing_contract"]["bands"]
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=_reset_sites_for_type(out,tn,geoms[tn].get("tree"),t["clock"]["landing_contract"].get("base_type"))
            tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            todo={}
            for bus in sorted(bands):
                b=bands[bus]
                if (bus.startswith("monitor_") or not b.get("rect_um") or b.get("hard_core")
                        or any(k in b for k in ("rects_um","ff_rect_um","freg_rect_um","native_role_banks"))
                        or int(b.get("width") or 0)<RELOCATE_MIN_BITS or not _has_type_geom(tt,bus)):continue
                dist=face_distance(tt,bus,b["rect_um"]);dm,_=face_crossing(tt,bus,b["rect_um"],int(b["width"]))
                if dist>far+1e-6 or dm>RELOCATE_OFF_WINDOW*int(b["width"]):todo[bus]=(dist,dm)
            done=set()
            for bus in sorted(todo,key=lambda k:(-int(bands[k]["width"]),k)):
                b=bands[bus];dist0,dm0=todo[bus]
                used=[list(o["rect_um"]) for k,o in bands.items()
                      if k!=bus and o.get("rect_um") and (k not in todo or k in done)]
                try:nb=_storage_band(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                except ValueError:nb=None
                ok=False
                if nb is not None:
                    dist1=face_distance(tt,bus,nb["rect_um"]);dm1,cap1=face_crossing(tt,bus,nb["rect_um"],int(b["width"]))
                    # nearer its face without crossing more than the strip holds, or fewer crossings while staying
                    # within far_um of the face (never trade a near-face band for a far one)
                    ok=((dist1<dist0-1e-6 and dm1<=max(dm0,cap1)+1e-6) or
                        (dm1<dm0-0.5 and dist1<=max(dist0,far)+1e-6))
                if not ok:
                    if any(_rect_overlap(b["rect_um"],o) for o in used):
                        raise ValueError(f"{tn}.{bus}: no nearer face band and its old rect {b['rect_um']} now overlaps "
                                         "a re-homed band")
                    done.add(bus);continue
                if "ring_place" in b:nb["ring_place"]=b["ring_place"]
                nb.update(instance=b.get("instance","u_cland_"+bus),resized_from_um=list(b["rect_um"]),
                          resize="DIE-QC-97 face home: band re-sited at its own pin face (corner-window clamp)")
                report.append(dict(type=tn,bus=bus,old_rect_um=list(b["rect_um"]),new_rect_um=nb["rect_um"],
                                   face_um=[round(dist0,3),round(dist1,3)],crossing_bits=[round(dm0,1),round(dm1,1)],
                                   hop_um=nb["max_pin_to_band_hop_um"]))
                bands[bus]=nb;done.add(bus)
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING,FACE_CROSSING,FACE_HOME=saved
    return out,report


# S81-MONITOR-PIN-1745 (fix-only, MONITOR-PIN rule): re-seat every landing monitor band (landing_contract.bands.monitor_<i>)
# whose seat is farther than cbc_rules.MONITOR_PIN_REACH_UM from any of its cland_dn_ready / cland_dn_fault / fclk_in_cland_dn
# pins, with the compose's own _storage_band search at the pin (same reserve, ring form and band-use target as the old band).
# The frozen copy (clock.band_fixed_um.monitor_<i>) and the sidecar band follow.  Every other band, type and key stays
# byte-identical; a monitor that finds no legal seat within the rule keeps its old band and is reported (new_rect_um None).
def rehome_far_monitors(plan,sidecar,types=None,cap=None):
    global BAND_RESERVE,BAND_SPREAD,BAND_RING,BAND_USE_MAX,FACE_CROSSING,FACE_HOME,BAND_CLOCK_OBST
    cap=CBC.MONITOR_PIN_REACH_UM if cap is None else float(cap)
    out=copy.deepcopy(plan);side=copy.deepcopy(sidecar) if sidecar is not None else None
    geoms=((side or {}).get("collector") or {}).get("types") or {}
    names=sorted(out["partition_types"]) if types is None else list(types)
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING,BAND_USE_MAX,FACE_CROSSING,FACE_HOME,BAND_CLOCK_OBST)
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    report=[]
    try:
        for tn in names:
            t=out["partition_types"][tn];ck=t.get("clock") or {};lc=ck.get("landing_contract")
            if not isinstance(lc,dict):continue
            far=sorted({i for i,_,d in CBC.monitor_pin_distances(lc) if d>cap+1e-6},key=int)
            if not far:continue
            pins={p["name"]:p["xy_um"] for p in lc.get("pins") or [] if p.get("xy_um")}
            bands=lc["bands"];g=geoms.get(tn) or {}
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=_reset_sites_for_type(out,tn,g.get("tree"),lc.get("base_type"))
            for i in far:
                key=f"monitor_{i}";bus=f"cland_dn_ready_{i}";b=bands[key]
                own=[pins[n] for n in (bus,f"cland_dn_fault_{i}",f"fclk_in_cland_dn_{i}") if n in pins]
                d0=max(monitor_seat_um(b["rect_um"],xy) for xy in own)
                tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(g.get("bus_geometry") or {})
                tt["_cland_geom"][bus]=_scalar(tt,bus,"in",pins.get(bus) or own[0],"ctl")
                used=[list(r) for k,o in bands.items() if k!=key and o.get("rect_um") for r in (o.get("rects_um") or [o["rect_um"]])]
                used+=[list(r) for k,o in (ck.get("band_fixed_um") or {}).items() if k!=key and o.get("rect_um")
                       for r in (o.get("rects_um") or [o["rect_um"]])]
                BAND_RESERVE,BAND_SPREAD,BAND_RING="ring_ff",1.0,b.get("ring_place","all")
                BAND_USE_MAX=float(b["band_use_target"]) if b.get("band_use_target") else None
                FACE_CROSSING,FACE_HOME,BAND_CLOCK_OBST=False,False,True
                err=None
                try:nb=_storage_band(tt,bus,2,used,has_epoch=False,phy=phy,resets=resets)
                except ValueError as e:nb=None;err=str(e)
                d1=max(monitor_seat_um(nb["rect_um"],xy) for xy in own) if nb else None
                row=dict(type=tn,band=key,old_rect_um=list(b["rect_um"]),pin_um=pins.get(bus),old_um=round(d0,3),
                         new_rect_um=None,new_um=None)
                moved=None
                if nb is None or d1>cap+1e-6:
                    # the pin sits where no seat fits within the rule (over a hard-core corner): the PINS move to the
                    # nearest face point (along the outline, both faces at a corner) that has a seat within the rule
                    moved=_monitor_pin_slide(tt,i,pins,own,used,phy,resets,cap)
                    if moved is None:
                        row["error"]=err or f"no seat within {cap:g} um (best {d1:.0f}) and no pin site within {MONITOR_PIN_SLIDE_UM:g} um"
                        report.append(row);continue
                    nb,newpins=moved;own=list(newpins.values())
                    d1=max(monitor_seat_um(nb["rect_um"],xy) for xy in own)
                    for q in lc["pins"]:
                        if q["name"] in newpins:q["xy_um"]=newpins[q["name"]]
                    for e in ck.get("edge_clocks") or []:
                        if e.get("port") in newpins:e["tap_um"]=newpins[e["port"]]
                    row["pins_moved_um"]=newpins
                if "ring_place" in b:nb["ring_place"]=b["ring_place"]
                nb.update(instance=b.get("instance",f"u_cland_monitor_{i}"),reseated_from_um=list(b["rect_um"]),reseat=MONITOR_RESEAT_NOTE)
                bands[key]=nb
                if key in (ck.get("band_fixed_um") or {}):ck["band_fixed_um"][key]=copy.deepcopy(nb)
                if key in (g.get("bands") or {}):g["bands"][key]=copy.deepcopy(nb)
                row.update(new_rect_um=nb["rect_um"],new_um=round(d1,3))
                report.append(row)
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING,BAND_USE_MAX,FACE_CROSSING,FACE_HOME,BAND_CLOCK_OBST=saved
    return out,side,report


MONITOR_PIN_SLIDE_UM=1000.0     # monitor-home pin fallback: farthest slide along the outline
MONITOR_PIN_SLIDE_STEP_UM=8.64


def _monitor_pin_slide(tt,i,pins,own,used,phy,resets,cap):
    """(band, {pin: xy}) for the nearest outline point (8.64-um steps, both faces at a corner) whose cland_dn pin trio has a
    monitor seat within cap, or None.  The trio keeps its spacing along the face (fclk 2.16, ready 4.32, fault 6.48 past the
    point) and the face inset of the plan's pins (W/E 2.144, N/S 2.656)."""
    w,h=tt["outline_um"];x0,y0=pins.get(f"cland_dn_ready_{i}") or own[0]
    names=(f"fclk_in_cland_dn_{i}",f"cland_dn_ready_{i}",f"cland_dn_fault_{i}")
    def trio(face,at):
        out={}
        for k,n in enumerate(names):
            if n not in pins:continue
            a=round(at+2.16*(k+1),3)
            out[n]=[2.144 if face=="W" else round(w-2.144,3),a] if face in "EW" else [a,2.656 if face=="S" else round(h-2.656,3)]
        return out
    cands=[]
    for face in "WENS":
        ext=h if face in "EW" else w
        along=y0 if face in "EW" else x0
        normal=(x0 if face=="W" else w-x0) if face in "EW" else (y0 if face=="S" else h-y0)
        n=int(MONITOR_PIN_SLIDE_UM//MONITOR_PIN_SLIDE_STEP_UM)
        for k in range(-n,n+1):
            at=along+k*MONITOR_PIN_SLIDE_STEP_UM
            if not 1.0<=at<=ext-8.0:continue
            moved=abs(normal)+abs(k*MONITOR_PIN_SLIDE_STEP_UM)
            if moved<=MONITOR_PIN_SLIDE_UM:cands.append((round(moved,3),face,round(at,3)))
    for moved,face,at in sorted(cands):
        q=trio(face,at);bus=f"cland_dn_ready_{i}"
        t2=copy.deepcopy(tt);t2["_cland_geom"][bus]=_scalar(t2,bus,"in",q.get(bus) or next(iter(q.values())),"ctl")
        try:nb=_storage_band(t2,bus,2,used,has_epoch=False,phy=phy,resets=resets)
        except ValueError:continue
        if max(monitor_seat_um(nb["rect_um"],xy) for xy in q.values())<=cap+1e-6:
            nb["pin_slide_um"]=moved
            return nb,q
    return None


def monitor_seat_rows(report):
    """J6 plan rows (path / set) of a rehome_far_monitors report: the landing contract band and its frozen copy"""
    rows=[]
    for r in report:
        if r.get("new_rect_um") is None:continue
        base=f"partition_types.{r['type']}.clock"
        rows.append(dict(type=r["type"],band=r["band"],paths=[f"{base}.landing_contract.bands.{r['band']}",
                                                              f"{base}.band_fixed_um.{r['band']}"],
                         old_rect_um=r["old_rect_um"],new_rect_um=r["new_rect_um"],seat_um=[r["old_um"],r["new_um"]],
                         **({"pins_moved_um":r["pins_moved_um"],"pin_paths":[f"{base}.landing_contract.pins",f"{base}.edge_clocks"]}
                            if r.get("pins_moved_um") else {})))
    return rows


RELOCATE_MIN_BITS=64        # DIE-QC-97: narrow control bands are not worth a move
RELOCATE_OFF_WINDOW=0.5     # relocate when more than this fraction of the bus bits lie outside the band's face span


# KV-CLAND-BAND 12-11 (fix-only): kv3_pv_v3e/v3ne 3_3 "OT_CLAND BAND FAIL u_cland_i_pvw__u_ctl_req_t ... no legal
# nonoverlapping row/site in reserved band".  EXTRACTED from landing_contract.json: the two one-column bands re-seated by
# the KV-BAND-C resize (i_pvw__u_ctl_cmd, i_pvw__u_ctl_req_t) sit at x0 = -0.08 / -4.54 um, i.e. outside the 17.28-um
# outline margin (CORE_AREA starts at 4.32), so only 8.4 x 43.2 = 363 um2 of the 746.5 um2 band is placeable
# (reserve need 576.4).  _storage_band itself never emits such a rect (margin test), so the defect is the stale/edited rect.
# repair_offmargin_bands re-places, in the named types only, every ring band whose rect leaves the [margin, outline-margin]
# frame, with the normal _storage_band search (single rect, then the staged multi-rect fill); every other band, type and
# key stays byte-identical.
def _outside_margin(rect,outline,margin=17.28):
    w,h=outline
    return rect[0]<margin-1e-6 or rect[1]<margin-1e-6 or rect[2]>w-margin+1e-6 or rect[3]>h-margin+1e-6


NEED_RATIO=0.8074   # placer ring need / area_reserve_um2, one logged failure (v3e ctl_req_t 576.4 / 713.94): ESTIMATE


def _placeable_um2(b,outline,core=4.32):
    w,h=outline;tot=0.0
    for r in b.get("rects_um") or [b["rect_um"]]:
        tot+=max(0.0,min(r[2],w-core)-max(r[0],core))*max(0.0,min(r[3],h-core)-max(r[1],core))
    return tot


def repair_offmargin_bands(plan,sidecar,types,starved_only=False,margin_factor=1.0):
    """starved_only: repair only off-margin bands whose placeable area (rects clipped to the core) is below
    margin_factor x NEED_RATIO x area_reserve_um2; clean off-margin bands stay untouched (default: all off-margin)."""
    global BAND_RESERVE,BAND_SPREAD,BAND_RING
    geoms=sidecar["collector"]["types"];out=copy.deepcopy(plan);report=[]
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING)
    BAND_RESERVE,BAND_SPREAD,BAND_RING="ring_ff",1.0,"all"
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        for tn in types:
            t=out["partition_types"][tn];bands=t["clock"]["landing_contract"]["bands"]
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=_reset_sites_for_type(out,tn,geoms[tn].get("tree"),t["clock"]["landing_contract"].get("base_type"))
            tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            bad=[k for k,b in sorted(bands.items()) if not k.startswith("monitor_") and b.get("rect_um")
                 and _outside_margin(b["rect_um"],t["outline_um"])
                 and (not starved_only or _placeable_um2(b,t["outline_um"])+1e-6<margin_factor*NEED_RATIO*b.get("area_reserve_um2",0))]
            # KV-CLAND-CLIP 12-16: a hard-ring band's rect is its macro's box, and a macro's own outline margin is
            # the hard_cores check's business, not this one's.  This is the pass with the proof: its
            # repaired_from_um key sits on 24 bands of C5, ALL 24 drifted, and 21 of them were anchored before it ran.
            for k in [k for k in bad if hard_ring_band(bands[k],t,k)]:
                _hard_ring_skip(report,tn,k,bands[k],
                                "not re-seated: a hard-ring band's margin is its macro's, checked on hard_cores[]")
            bad=[k for k in bad if not hard_ring_band(bands[k],t,k)]
            for bus in bad:
                b=bands[bus]
                used=[list(o["rect_um"]) for k,o in bands.items() if k not in bad and o.get("rect_um")]
                used+=[list(bands[k]["rect_um"]) for k in bad if k!=bus and "repaired_from_um" in bands[k]]
                try:nb=_storage_band(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                except ValueError:nb=_storage_rects_staged(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                nb.update(instance=b.get("instance","u_cland_"+bus),repaired_from_um=list(b["rect_um"]),
                          resize="KV-CLAND-BAND band outside the 17.28-um outline margin")
                report.append(dict(type=tn,bus=bus,old_rect_um=list(b["rect_um"]),new_rect_um=nb["rect_um"]))
                bands[bus]=nb
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING=saved
    return out,report


# KV-CLAND-BAND 12-11 (fix-only, halo-clear): the 4.32-um macro placement halo (OT_MACRO_HALO, placer error "band ...
# overlaps the 4.32 um macro placement halo", kv3_hg_v1p2 run_place.log:2173) is not tested by the margin / area tests.
# EXTRACTED scan of varF3 (plan 99cab437cee1548f): 126 of 2529 bands in 28 types sit closer than 4.42 um to a hard-core
# box (hg bands 0.32 / 0.54 um from ectl_q3 / u_ex_*); the hard children cl_* are the bands' own landing cells and are
# not obstacles.  repair_halo_bands clips each violating rect away from the inflated macro boxes (keeping the largest
# piece inside the 17.28-um margin), accepts it if its area stays >= margin_factor x NEED_RATIO x reserve, else
# re-seats the band with _storage_band / _storage_rects_staged using the inflated macro boxes as obstacles.
HALO_CLEAR_UM=4.42


def _core_boxes(t):
    out=[]
    for c in t.get("hard_cores",[]) or []:
        if str(c.get("inst","")).startswith("cl_") or not c.get("origin_um") or not c.get("outline_um"):continue
        o=c["origin_um"];w,h=c["outline_um"]
        if str(c.get("orient","R0")) in ("R90","R270","MXR90","MYR90"):w,h=h,w
        out.append((c.get("inst"),[o[0],o[1],o[0]+w,o[1]+h]))
    return out


def _box_gap(a,b):
    dx=max(b[0]-a[2],a[0]-b[2],0);dy=max(b[1]-a[3],a[1]-b[3],0)
    if dx==0 and dy==0:return -min(min(a[2],b[2])-max(a[0],b[0]),min(a[3],b[3])-max(a[1],b[1]))
    return (dx*dx+dy*dy)**.5


def band_macro_gap(b,boxes):
    """(gap um, inst) of the nearest hard-core box over all rects of band b (negative = overlap)"""
    best=(1e9,None)
    for r in b.get("rects_um") or [b["rect_um"]]:
        for n,m in boxes:
            g=_box_gap(r,m)
            if g<best[0]:best=(g,n)
    return best


def _clip_clear(r,boxes,halo,outline,margin=17.28):
    w,h=outline;r=[max(r[0],margin),max(r[1],margin),min(r[2],w-margin),min(r[3],h-margin)]
    for _n,m in boxes:
        if _box_gap(r,m)>=halo-1e-9:continue
        M=[m[0]-halo,m[1]-halo,m[2]+halo,m[3]+halo]
        pieces=[[r[0],r[1],min(r[2],M[0]),r[3]],[max(r[0],M[2]),r[1],r[2],r[3]],
                [r[0],r[1],r[2],min(r[3],M[1])],[r[0],max(r[1],M[3]),r[2],r[3]]]
        pieces=[q for q in pieces if q[2]>q[0] and q[3]>q[1]]
        if not pieces:return None
        r=max(pieces,key=lambda q:(q[2]-q[0])*(q[3]-q[1]))
    return [round(x,6) for x in r]


def repair_halo_bands(plan,sidecar,types,halo=HALO_CLEAR_UM,margin_factor=1.2):
    global BAND_RESERVE,BAND_SPREAD,BAND_RING
    geoms=sidecar["collector"]["types"];out=copy.deepcopy(plan);report=[]
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING)
    BAND_RESERVE,BAND_SPREAD,BAND_RING="ring_ff",1.0,"all"
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        for tn in types:
            t=out["partition_types"][tn];bands=t["clock"]["landing_contract"]["bands"]
            boxes=_core_boxes(t)
            bad=[k for k,b in sorted(bands.items()) if not k.startswith("monitor_") and b.get("rect_um")
                 and band_macro_gap(b,boxes)[0]<halo-1e-6]
            # KV-CLAND-CLIP 12-16: THE CLIP'S MISSING HALF.  _core_boxes already excludes the cl_* children (right:
            # a band's own landing cell is not its obstacle), but a hardened band was still clipped away from some
            # OTHER macro's halo with nothing tying it back to its own child.  A hard-ring band breaches no
            # placement halo -- it places no cells -- so the halo test says nothing about it.
            for k in [k for k in bad if hard_ring_band(bands[k],t,k)]:
                _hard_ring_skip(report,tn,k,bands[k],
                                "not clipped or re-seated: a hard-ring band places no cells, so it breaches no "
                                "macro placement halo")
            bad=[k for k in bad if not hard_ring_band(bands[k],t,k)]
            if not bad:continue
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=_reset_sites_for_type(out,tn,geoms[tn].get("tree"),t["clock"]["landing_contract"].get("base_type"))
            tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            for bus in bad:
                b=bands[bus];g0=band_macro_gap(b,boxes)
                need=margin_factor*NEED_RATIO*b.get("area_reserve_um2",0)
                if len(b.get("rects_um") or [])<=1:
                    r=_clip_clear(b["rect_um"],boxes,halo,t["outline_um"])
                    if r and (r[2]-r[0])*(r[3]-r[1])+1e-6>=need and band_macro_gap(dict(rect_um=r),boxes)[0]>=halo-1e-6:
                        nb=dict(b,rect_um=r,halo_repaired_from_um=list(b["rect_um"]),halo_repair="clip",
                                resize="KV-CLAND-BAND clipped clear of the macro placement halo")
                        report.append(dict(type=tn,bus=bus,gap_before_um=round(g0[0],2),near=g0[1],mode="clip",
                                           gap_after_um=round(band_macro_gap(nb,boxes)[0],2),new_rect_um=r))
                        bands[bus]=nb;continue
                infl=[[m[0]-halo,m[1]-halo,m[2]+halo,m[3]+halo] for _n,m in boxes]
                used=[list(o["rect_um"]) for k,o in bands.items() if k!=bus and o.get("rect_um")]+infl
                try:nb=_storage_band(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                except ValueError:
                    try:nb=_storage_rects_staged(tt,bus,int(b["width"]),used,phy=phy,resets=resets)
                    except ValueError:
                        report.append(dict(type=tn,bus=bus,gap_before_um=round(g0[0],2),near=g0[1],mode="UNRESOLVED"));continue
                nb.update(instance=b.get("instance","u_cland_"+bus),halo_repaired_from_um=list(b["rect_um"]),halo_repair="reseat",
                          resize="KV-CLAND-BAND re-seated clear of the macro placement halo")
                report.append(dict(type=tn,bus=bus,gap_before_um=round(g0[0],2),near=g0[1],mode="reseat",
                                   gap_after_um=round(band_macro_gap(nb,boxes)[0],2),new_rect_um=nb["rect_um"]))
                bands[bus]=nb
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING=saved
    return out,report


# KV-CLAND-CLIP 12-16 (ADV-BAND-SEAT-ANCHOR; COORD 12-16): the move-the-band-with-it half the band movers never had.
#
# A band whose ring is a signed hard child (hard_ring_seat.py:439 writes bands[bus].hard_core = cl_<bus>) is NOT a
# placement region: landing_place emits no ring group for it (HARD-RING-BAND-1), it holds no cells, and its rect is a
# RECORD OF THE MACRO -- the only thing the kit places for that bus.  Every placement-driven reason to move a band
# (reserve area, outline margin, macro halo, macro-free rows) is therefore a premise that does not hold for such a
# band, and moving it leaves the record pointing at geometry no database contains, with max_pin_to_band_hop_um
# derived from the wrong box.
# MEASURED on the counted KV plan of record plan_row_KV-AREA-C5 (sha256 8357b39a47656d5b..., EXTRACTED 2026-12-16,
# epyc7): of 418 hardened landing bands, 69 disagree with their own ring child and 349 agree.  Every one of the 69
# carries a history key of a pass in this module that has no hard_core guard, and `hard_core` appeared in exactly two
# guards in the whole module before this change (ring_place_missing, rehome_far_bands):
#   repaired_from_um      (repair_offmargin_bands)  on 24 bands, ALL 24 drifted; 21 of them were ANCHORED before it ran
#   halo_repaired_from_um (repair_halo_bands)       on 19 bands, ALL 19 drifted
#   resized_from_um       (resize_undersized_bands) on 388 bands, 39 of them drifted
#   resited_from_um       (cland_band_fit.run)      on 6 bands, ALL 6 SOUND -- innocent here, guarded all the same,
#                                                   because its re-site trigger is "macro-free area < 1.25 x reserve"
#                                                   and an anchored band's own child fills its rect
# NOTE for anyone reading a record's history: halo_repair and the single `resize` string record the LAST TOUCHER, not
# the mover.  repair_halo_bands overwrites `resize`, so the 12 kv3_hg records it moved by 0-3.88 um all read
# "clipped clear of the macro placement halo" while the 863-1026 um displacement was already in the rect it received.
#
# The two halves, which are one rule -- a hardened band moves with its core, or not at all:
#   hard_ring_band()     every band mover skips such a band and REPORTS the skip (never silently)
#   anchor_hard_bands()  the band follows the macro: rect_um = the macro's own placed box.  Record-to-seat ONLY; it
#                        never moves a macro, never writes a hard_cores row and never writes a clock.taps row, so it
#                        cannot cause the name-keyed TAPREBIND failure that re-seating does (hard_ring_seat
#                        _seat_pass appends <inst>.clk through core_tap_row).
def hard_ring_band(b,t=None,bus=None):
    """True when band record b's ring is realised as a signed hard child.

    TWO ways a band is hardened, and a guard that reads only the first misses the rest: the band may NAME its child
    (bands[<bus>].hard_core, written by hard_ring_seat.py:439), or the type may simply CARRY the child
    (hard_cores[].inst == cl_<bus> / physical_inst u_bound.u_cland_<bus>) with no flag on the band -- the second form
    is what landing_band_core.hard_ring_buses exists for, and what ADV-BAND-SEAT-ANCHOR keys on.  MEASURED on C5: of
    the 28 hardened kv3_hg/kv3_hgi bands this lane repairs, only 12 name their child, so a hard_core-only guard
    would have left 16 of them exposed.  Pass t and bus to get both forms."""
    if isinstance(b,dict) and b.get("hard_core"):return True
    return bool(t is not None and bus is not None and hard_ring_cores(t,bus,b))


def _hard_ring_skip(report,tn,bus,b,why):
    """record a skipped hardened band on a mover's report (visible, never silent)"""
    report.append(dict(type=tn,bus=bus,skipped_hard_ring=True,hard_core=b.get("hard_core"),
                       rect_um=list(b["rect_um"]) if b.get("rect_um") else None,new_rect_um=None,
                       why=f"{why}; a hard-ring band is a record of its macro, not a placement region "
                           f"(HARD-RING-BAND-1): re-anchor it with anchor_hard_bands, never move it here"))


# ADV-BAND-SEAT-ANCHOR's own thresholds (tools/die_plan/adv_band_seat_anchor.py, PR #92), both from the 1.08-um
# placement grid.  The repair is verified against that gate, not against a second check of its own.
BAND_ANCHOR_SIZE_TOL_UM=0.5
BAND_ANCHOR_ABUT_TOL_UM=1.0
# how far the plan's hard_cores row may differ from the AS-BUILT source that corroborates it before the band is
# refused.  0.5 um is the same placement grid; the failure this guards against is a plan row with an authoritative
# size beside an origin 173 um wrong, so the two numbers are corroborated SEPARATELY and from separate files.
BAND_ANCHOR_CORROBORATE_TOL_UM=0.5
# cland_band_fit.REACH, the pin-to-band planning reach, reported (not enforced) on an anchored record
CBC_REACH_UM=405-2.16
_ROT_ORIENTS=("R90","R270","MXR90","MYR90")


def core_footprint_um(h):
    """the macro's placed box, exactly as macro_place.tcl places it: origin_um + track_offset_um + outline_um, with
    the outline swapped for a rotated orient.  ValueError when either record is unreadable."""
    o=(h or {}).get("origin_um");ol=(h or {}).get("outline_um")
    for name,v in (("origin_um",o),("outline_um",ol)):
        if not isinstance(v,(list,tuple)) or len(v)<2 or not all(isinstance(x,(int,float)) for x in v[:2]):
            raise ValueError(f"{h.get('inst') if isinstance(h,dict) else h}: unreadable {name} ({v!r})")
    tr=h.get("track_offset_um") or [0.0,0.0]
    if not isinstance(tr,(list,tuple)) or len(tr)<2 or not all(isinstance(x,(int,float)) for x in tr[:2]):
        raise ValueError(f"{h.get('inst')}: unreadable track_offset_um ({tr!r})")
    x,y=float(o[0]),float(o[1]);tx,ty=float(tr[0]),float(tr[1]);w,ht=float(ol[0]),float(ol[1])
    if str(h.get("orient","R0")) in _ROT_ORIENTS:w,ht=ht,w
    if w<=0 or ht<=0:raise ValueError(f"{h.get('inst')}: zero-area outline {ol!r}")
    return [round(v,6) for v in (x+tx,y+ty,x+tx+w,y+ty+ht)]


def band_anchor_gap_um(a,b):
    """Manhattan box-to-box distance, 0 when the boxes touch or overlap (adv_band_seat_anchor.gap_um)"""
    return max(a[0]-b[2],b[0]-a[2],0.0)+max(a[1]-b[3],b[1]-a[3],0.0)


def band_anchor_delta(rect,fp):
    """(worst size difference um, gap um) between a band rect and its macro footprint"""
    return (max(abs((rect[2]-rect[0])-(fp[2]-fp[0])),abs((rect[3]-rect[1])-(fp[3]-fp[1]))),
            band_anchor_gap_um(rect,fp))


def band_is_anchored(rect,fp):
    d,g=band_anchor_delta(rect,fp)
    return d<=BAND_ANCHOR_SIZE_TOL_UM and g<=BAND_ANCHOR_ABUT_TOL_UM


def hard_ring_cores(t,bus,b=None):
    """every hard_cores[] row of type t that is band `bus`'s own ring child.  More or fewer than one is the caller's
    refusal, not a pick: the band names its core (hard_core), the seat names the band (physical_inst
    u_bound.u_cland_<bus>) and the inst convention is cl_<bus>; all three are accepted, a tie between DIFFERENT rows
    is not."""
    b=b if b is not None else (((t.get("clock") or {}).get("landing_contract") or {}).get("bands") or {}).get(bus) or {}
    want={str(b.get("hard_core") or "\0"),f"cl_{bus}"}
    out=[]
    for h in (t.get("hard_cores") or []):
        if not isinstance(h,dict):continue
        if str(h.get("inst") or "\0") in want or str(h.get("physical_inst") or "\0")==f"u_bound.u_cland_{bus}":
            if not any(h is k for k in out):out.append(h)
    return out


def _landing_source_band(lc,bus):
    """(the collector_local_sources[<bus>].band dict, its index) -- the SECOND COPY of a band record -- or (None, None).
    KV-AREA-BANDS measured 418 of 418 hardened bands on C5 carrying one, 202 already disagreeing with the primary."""
    for i,s in enumerate(lc.get("collector_local_sources") or []):
        if isinstance(s,dict) and s.get("name")==bus and isinstance(s.get("band"),dict):return s["band"],i
    return None,None


def _corroborate(h,src,tol=BAND_ANCHOR_CORROBORATE_TOL_UM):
    """[] or the reasons the plan's hard_cores row is not corroborated by the AS-BUILT sources.

    src = {"placed_um": where the macro is actually placed (origin_um + track_offset_um), read from macro_place.tcl
    or from the counted DEF's PLACED point; "placed_src": that file; "outline_um": the macro's size, read from
    kit_plan.json hard_cores.outline_um or from the signed master's own LEF SIZE; "outline_src": that file}.

    WHERE IT MOVES is checked against one file and HOW BIG IT IS against another, never both against one: the case
    this exists for is an authoritative size sitting beside an origin 173 um wrong, which a single file cannot
    expose.  Neither source is the plan."""
    if isinstance(src,dict) and src.get("absent_reason") and not src.get("placed_um"):
        # the source builder knows WHY there is no as-built evidence (e.g. the type has no counted database at all,
        # which is a missing build, not a missing file).  Carry its reason instead of the generic one.
        return [str(src["absent_reason"])]
    if not isinstance(src,dict):return ["no as-built source for this core (placed point from macro_place.tcl or the "
                                        "counted DEF, outline from kit_plan.json or the master LEF): a repair that "
                                        "corroborates nothing is not a repair"]
    bad=[]
    tr=h.get("track_offset_um") or [0.0,0.0]
    plan_placed=[float(h["origin_um"][0])+float(tr[0]),float(h["origin_um"][1])+float(tr[1])]
    for key,plan,what in (("placed_um",plan_placed,"placed point (origin_um + track_offset_um)"),
                          ("outline_um",[float(v) for v in h["outline_um"][:2]],"outline")):
        v=src.get(key);p=src.get(key.replace("_um","")+"_src") or "?"
        if not isinstance(v,(list,tuple)) or len(v)<2 or not all(isinstance(x,(int,float)) for x in v[:2]):
            bad.append(f"as-built {key} unreadable in {p} ({v!r})");continue
        d=max(abs(plan[i]-float(v[i])) for i in range(2))
        if d>tol:bad.append(f"the plan's {what} {[round(x,4) for x in plan]} disagrees with the as-built {key} "
                            f"{[float(x) for x in v[:2]]} from {p} by {d:.3f} um (> {tol:g})")
    if src.get("placed_src") and src.get("placed_src")==src.get("outline_src"):
        bad.append(f"the placed point and the outline both come from {src['placed_src']}: they must come from "
                   f"separate files (macro_place.tcl or the counted DEF / kit_plan.json or the master LEF)")
    return bad


def anchor_hard_bands(plan,types=None,*,sources=None,buses=None,require_sources=True,plan_path=None):
    """Re-anchor every DRIFTED hardened landing band record to its own ring child's placed box.

    The EXACT form (COORD 12-16): rect_um = origin_um + track_offset_um + outline_um.  It is the only form derivable
    with no side choice, so no coordinate is hand-computed, and 269 of the 349 sound records on C5 already use it.
    RECORD-TO-SEAT ONLY: no macro moves, no hard_cores row and no clock.taps row is written or read for writing.

    types/buses: restrict to these type names / "<type>/<bus>" keys (None = every counted type).
    sources: {"<type>/<inst>": {"placed_um": .., "placed_src": .., "outline_um": .., "outline_src": ..}} read from
        the AS-BUILT evidence -- where the macro is placed from macro_place.tcl or the counted DEF, how big it is
        from kit_plan.json hard_cores.outline_um or the signed master's own LEF SIZE, NEVER both from one file and
        neither of them the plan.  With require_sources (default) a band whose core has no entry, or whose entry
        disagrees with the plan row by more than BAND_ANCHOR_CORROBORATE_TOL_UM, is REFUSED.

    A band is REFUSED, never guessed, when: its ring child cannot be identified uniquely; either record is unreadable
    or zero-area; the band carries rects_um (a multi-rect band has no single box to anchor); its recorded
    max_pin_to_band_hop_um cannot be recomputed from the new rect; the as-built sources do not corroborate the plan
    row; or the rewritten record still fails the anchor test.  Returns (out, report); every report row carries the
    SIZE of both records it compared, so a row can never mean 'nothing to check'.

    plan_path: the plan's own file, used ONLY to materialise the omitted ft / port windows (_fill_ft_windows,
    _fill_port_windows) so the landing pin -- and therefore max_pin_to_band_hop_um -- is readable from the plan's own
    ports, the same geometry the kit's pins use.  No sidecar: picking one of the fourteen sidecars beside the plan of
    record would be another plan-file fragmentation guess."""
    out=copy.deepcopy(plan);report=[]
    geom=copy.deepcopy(plan)
    try:
        _fill_ft_windows(geom,plan_path)
        _fill_port_windows(geom,plan_path,{"ports":[{"port":p["id"]} for p in (geom.get("ports") or [])]})
    except Exception:       # noqa: BLE001 - without the windows the pin is simply unreadable, which is a refusal below
        geom=copy.deepcopy(plan)
    want_types=None if types is None else set(types)
    want_buses=None if buses is None else set(buses)
    used={p["type"] for p in out.get("partitions",[]) if isinstance(p,dict) and p.get("type")}
    found=0
    for tn in sorted(out.get("partition_types") or {}):
        t=out["partition_types"][tn]
        if not isinstance(t,dict) or (want_types is not None and tn not in want_types):continue
        if want_types is None and used and tn not in used:continue
        lc=((t.get("clock") or {}).get("landing_contract")) or {}
        bands=lc.get("bands") or {}
        for bus in sorted(bands):
            b=bands[bus]
            if not hard_ring_band(b,t,bus):continue
            if want_buses is not None and f"{tn}/{bus}" not in want_buses:continue
            found+=1          # a hardened band IN SCOPE (band_anchor_summary counts how many were MEASURED)
            row=dict(type=tn,bus=bus,hard_core=b.get("hard_core"),counted=tn in used)
            cores=hard_ring_cores(t,bus,b)
            if len(cores)!=1:
                report.append(dict(row,verdict="REFUSED",why=f"band names hard_core {b.get('hard_core')!r} but "
                                   f"{len(cores)} hard_cores[] rows answer to it "
                                   f"({[c.get('inst') for c in cores]}): the ring child is not unique"));continue
            h=cores[0];row["inst"]=h.get("inst")
            try:fp=core_footprint_um(h)
            except ValueError as e:
                report.append(dict(row,verdict="REFUSED",why=str(e)));continue
            rect=b.get("rect_um")
            if not (isinstance(rect,(list,tuple)) and len(rect)==4 and all(isinstance(v,(int,float)) for v in rect)):
                report.append(dict(row,verdict="REFUSED",why=f"band has no readable rect_um ({rect!r})"));continue
            rect=[float(v) for v in rect]
            row.update(band_wh_um=[round(rect[2]-rect[0],4),round(rect[3]-rect[1],4)],
                       macro_wh_um=[round(fp[2]-fp[0],4),round(fp[3]-fp[1],4)],
                       rect_um=list(rect),footprint_um=list(fp))
            if min(row["band_wh_um"])<=0:
                report.append(dict(row,verdict="REFUSED",why="band rect has zero or negative area"));continue
            d,g=band_anchor_delta(rect,fp)
            row.update(size_delta_um=round(d,4),gap_um=round(g,4))
            if band_is_anchored(rect,fp):
                report.append(dict(row,verdict="ANCHORED-ALREADY",why="record already agrees with its ring child "
                                   f"(size {d:.3f} <= {BAND_ANCHOR_SIZE_TOL_UM:g} um, gap {g:.3f} <= "
                                   f"{BAND_ANCHOR_ABUT_TOL_UM:g} um); left byte-identical"));continue
            if b.get("rects_um"):
                report.append(dict(row,verdict="REFUSED",why=f"band carries {len(b['rects_um'])} rects_um: a "
                                   "multi-rect band has no single box to anchor to the macro"));continue
            if require_sources or sources is not None:
                bad=_corroborate(h,(sources or {}).get(f"{tn}/{h.get('inst')}"))
                if bad:
                    report.append(dict(row,verdict="REFUSED",why="; ".join(bad)));continue
                src=(sources or {})[f"{tn}/{h.get('inst')}"]
                row["corroborated_by"]=[src.get("placed_src"),src.get("outline_src")]
                # KV-AREA-BANDS ruling 12-16: a BUILD KIT is a real witness of what that build placed -- the counted
                # kv3_hgi_v5 kit contradicts its own plan row, so a kit is not a restatement of the plan.  But v5 also
                # shows three builds of one type placing the same macro 51.84 um apart, so "the kit agrees with the plan
                # row" says that build matched the plan, NEVER that the macro is where a COUNTED database has it.  So
                # the two kinds of witness are counted APART and never summed: mixing them is the one thing ruled out.
                row["corroborated_tier"]=str(src.get("placed_tier") or "unspecified")
            hop=None
            if "max_pin_to_band_hop_um" in b:
                try:
                    import cland_band_fit as CBF
                    tg=(geom.get("partition_types") or {}).get(tn) or t
                    pxy=CBF.pin_xy(tg,((tg.get("clock") or {}).get("landing_contract")) or lc,bus)
                    hop=None if pxy is None else round(CBF.hop(fp,pxy),3)
                except Exception as e:      # noqa: BLE001 - an unreadable pin is a refusal, never a silent stale hop
                    report.append(dict(row,verdict="REFUSED",why=f"max_pin_to_band_hop_um {b['max_pin_to_band_hop_um']} "
                                       f"cannot be recomputed from the new rect: {type(e).__name__}: {e}"));continue
                if hop is None:
                    report.append(dict(row,verdict="REFUSED",why="the band records max_pin_to_band_hop_um "
                                       f"{b['max_pin_to_band_hop_um']} but its pin is not readable, so the repair "
                                       "would leave a derived value describing the old box"));continue
            nb=dict(b,rect_um=list(fp),band_anchored_from_um=list(rect),
                    band_anchor="KV-CLAND-CLIP 12-16: re-anchored to its own signed ring child's placed box "
                                "(origin_um + track_offset_um + outline_um); record-to-seat only, the macro did not move")
            # KV-PV-REBUILD 12-16: name the two as-built files IN the record, so a later reader can re-derive this
            # rect without re-running the tool -- the thing that lane could not do for the 12-15 arm's before-picture.
            if row.get("corroborated_by"):nb["band_anchor_sources"]=list(row["corroborated_by"])
            if hop is not None:nb["max_pin_to_band_hop_um"]=hop
            # KV-AREA-BANDS review 12-16, BLOCKING: the record has a SECOND COPY.
            # collector_local_sources[<bus>].band carries its own rect_um and max_pin_to_band_hop_um -- MEASURED on C5:
            # 418 of 418 hardened bands have it and 202 already disagree with the primary.  Writing only bands[bus]
            # would recreate this PR's own defect one level down, and ADV-BAND-SEAT-ANCHOR cannot see it because it
            # reads bands[] alone.  Both copies move together, as tools_p9_compose and band_anchor.py already do.
            # pin_xy_um / xy_um are NOT touched: the pin did not move, only the band's record of the macro.
            sec,sec_i=_landing_source_band(lc,bus)
            if sec is not None:
                if sec.get("rects_um"):
                    report.append(dict(row,verdict="REFUSED",why=f"collector_local_sources[{sec_i}].band carries "
                                       f"{len(sec['rects_um'])} rects_um: the second copy of the record has no single "
                                       "box to anchor, and leaving it behind would split the record"));continue
                row["second_copy_rect_before_um"]=list(sec["rect_um"]) if sec.get("rect_um") else None
                row["second_copy_hop_before_um"]=sec.get("max_pin_to_band_hop_um")
            # the rewritten record IS the footprint, so band_anchor_delta is (0, 0) by construction.  It is reported,
            # not asserted: an assertion that cannot fail is not a check (a post-write band_is_anchored() test here
            # survived every mutation, which is how it was found), and the acceptance evidence is the run of
            # ADV-BAND-SEAT-ANCHOR over the output plan, not a second check of this module's own arithmetic.
            d2,g2=band_anchor_delta(nb["rect_um"],fp)
            bands[bus]=nb
            if sec is not None:
                sec["rect_um"]=list(fp)
                if "max_pin_to_band_hop_um" in sec and hop is not None:sec["max_pin_to_band_hop_um"]=hop
                sec["band_anchored_from_um"]=list(row.get("second_copy_rect_before_um") or rect)
                row["second_copy_rect_after_um"]=list(fp)
                row["second_copy_hop_after_um"]=sec.get("max_pin_to_band_hop_um")
            # The TRUE hop of an anchored record can exceed the planning reach where the stale one did not -- the stale
            # value described a box no database contains.  Reported, never a refusal: refusing would keep the lie, and
            # the far corner of a macro is not a wire.  A row carrying hop_over_reach_um belongs to the over-reach
            # class (KV-AREA-BANDS' 57 long legs), not to this one.
            over=None if hop is None else round(hop-CBC_REACH_UM,3)
            report.append(dict(row,verdict="ANCHORED",new_rect_um=list(fp),
                               new_size_delta_um=round(d2,4),new_gap_um=round(g2,4),
                               recorded_hop_before_um=b.get("max_pin_to_band_hop_um"),recorded_hop_after_um=hop,
                               **({"hop_over_reach_um":over} if over is not None and over>0 else {})))
    # FAIL ON ZERO, and keep "nothing in scope" apart from "the thing is missing": a hardened band whose records
    # cannot be read is a REFUSED row above (found, not examined), never a silent pass.
    if found==0:
        raise ValueError("anchor_hard_bands found 0 hardened landing bands in scope: a repair that examined nothing "
                         "has not passed, it has not run (check --types / --buses against the plan)")
    return out,report


def band_anchor_summary(report):
    """the size of what was looked at, never a bare verdict count: a row that carries band_wh_um was MEASURED against
    its macro; a row without it is a hardened band whose own records could not be read."""
    v=Counter(r.get("verdict") for r in report)
    measured=sum(1 for r in report if r.get("band_wh_um"))
    over=sum(1 for r in report if r.get("hop_over_reach_um"))
    # tiers of witness, counted APART and deliberately NOT summed (KV-AREA-BANDS ruling 12-16)
    tiers=Counter(r.get("corroborated_tier") for r in report if r.get("verdict")=="ANCHORED")
    tier=", ".join(f"{n} on {k}" for k,n in sorted(tiers.items()) if k)
    return (f"{len(report)} hardened landing band(s) in scope, {measured} measured against their ring child, "
            f"{len(report)-measured} unreadable: {v['ANCHORED']} re-anchored, {v['ANCHORED-ALREADY']} already "
            f"anchored, {v['REFUSED']} REFUSED"
            + (f"; witness tiers of the re-anchored, never summed: {tier}" if tier else "")
            + (f"; {over} of the re-anchored record a TRUE pin-to-band hop over the {CBC_REACH_UM:g} um planning "
               f"reach (over-reach class, reported not refused)" if over else ""))


# DIE-S81-47 11-01 (fix-only): fill the placement FAIL ring bands of the named types of an existing plan with a
# multi-rect band (_storage_rects), using the sidecar bus geometry / reset tree as resize_undersized_bands does.  The
# reserve mode is the plan's compose default (padded) unless given; ring_place follows the type's other ring bands
# when they all agree.  Every other band, type and key stays byte-identical; a band that still cannot be filled
# raises (no partial fill).
# search stages, coarse first: 1.08-um grid (rects >= 4.32 x 2.16 um, <= 24), then 0.54-um grid (>= 3.24 x 2.16 um,
# <= 40) for free space split into narrow macro channels (S81 svc_hi_dsdv_svc_rs__t6 attnh_i0)
MULTI_RECT_STAGES=(dict(g=1.08,min_w=4,min_h=2,max_rects=24),dict(g=0.54,min_w=6,min_h=4,max_rects=40))


def _storage_rects_staged(t,bus,width,used,**kw):
    err=None
    for st in MULTI_RECT_STAGES:
        try:return _storage_rects(t,bus,width,used,**kw,**st)
        except ValueError as e:err=e
    raise err


def fill_failed_bands(plan,sidecar,types,band_reserve="padded"):
    global BAND_RESERVE,BAND_SPREAD,BAND_RING
    if band_reserve not in BAND_MODES:raise ValueError(f"unknown band_reserve {band_reserve}")
    geoms=sidecar["collector"]["types"];out=copy.deepcopy(plan);report=[]
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING)
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        BAND_RESERVE,BAND_SPREAD=band_reserve,1.0
        for tn in types:
            t=out["partition_types"][tn];lc=t["clock"]["landing_contract"];bands=lc["bands"]
            rings={b.get("ring_place","all") for k,b in bands.items() if b.get("rect_um") and not k.startswith("monitor_")}
            BAND_RING=rings.pop() if len(rings)==1 else "all"
            phy=phy_supply_rects(P,tn) if P is not None else []
            # Filling an absent band adds new FIRM cells beside the existing
            # collector/reset cells. Their actual occupied boxes are mandatory
            # obstacles, even when old unrelated bands did not opt into a resize.
            # S81 event2 had all17 new bands over existing FIRM reset sites.
            resets=reset_site_rects(lc.get("collector_tree"))+reset_site_rects(geoms[tn].get("tree"))
            import landing_place as LP
            resets += [list(rect) for _prefix,rect,_tag in (
                LP._reader_start_groups(t)+LP._writer_start_groups(t)+LP._status_reset_groups(t))]
            resets += [list(rect) for rect in lc.get("group_rects_um",{}).values()]
            resets=[list(r) for r in dict.fromkeys(tuple(r) for r in resets)]
            tt=copy.deepcopy(t);tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            fails=[k for k,b in sorted(bands.items()) if b.get("placement")=="FAIL" or not b.get("rect_um")]
            # KV-CLAND-CLIP 12-16: a hard-ring band is never a FAIL to fill -- its ring is a macro, placed by the
            # kit, so there is nothing to place in its rect.  It stays an obstacle (it is in `fixed` below).
            for k in [k for k in fails if hard_ring_band(bands[k],t,k)]:
                _hard_ring_skip(report,tn,k,bands[k],
                                "not filled: a hard-ring band's ring is a macro, so there are no cells to place")
            fails=[k for k in fails if not hard_ring_band(bands[k],t,k)]
            fixed=[list(r) for k,o in bands.items() if k not in fails and o.get("rect_um") for r in o.get("rects_um") or [o["rect_um"]]]
            # the type's FAIL bands share the free space: coarse stage first, every fill order (name order first), the
            # first order that fills them all wins
            done=None;err=None
            for st in MULTI_RECT_STAGES:
                for order in itertools.permutations(fails):
                    used=list(fixed);got={}
                    try:
                        for bus in order:
                            nb=_storage_rects(tt,bus,int(_bus_geom(tt,bus)["width"]),used,phy=phy,resets=resets,**st)
                            used+=nb.get("rects_um") or [nb["rect_um"]];got[bus]=nb
                    except ValueError as e:
                        err=e;continue
                    done=(st,order,got);break
                if done:break
            if not done:raise ValueError(f"{tn}: FAIL bands {fails} not fillable: {err}")
            st,order,got=done
            for bus in fails:
                nb=got[bus];nb["instance"]=bands[bus].get("instance","u_cland_"+bus)
                rs=nb.get("rects_um") or [nb["rect_um"]]
                report.append(dict(type=tn,bus=bus,rects_um=rs,reserve_um2=nb["area_reserve_um2"],
                                   area_um2=round(sum((r[2]-r[0])*(r[3]-r[1]) for r in rs),1),
                                   hop_um=nb["max_pin_to_band_hop_um"],grid_um=st["g"],fill_order=list(order)))
                bands[bus]=nb
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING=saved
    return out,report


# S81-SVC-PLANROWS 12-11 (svc_lo rs t7 hbmrd_i0, "OT_CLAND BAND FAIL ... 27183 cells, reserve need 9309 um2, band area 2476 um2"):
# the plan band (3 rects, 2,476 um2) is below even its own reserve (5,155) and far below the placement need.  Fix-only: grow
# the NAMED bands of the named types to headroom x the measured placement need by ADDING rects (_storage_rects with an explicit
# reserve, same legality as every band); the existing rects, the other bands and every other type stay byte-identical.
def grow_bands_to_need(plan,needs,sidecar=None,headroom=1.25):
    """needs = {type: {bus: placement need um2}} (the 'reserve need' of the OT_CLAND BAND FAIL line).  A band whose rect
    area is already >= headroom x need is left unchanged.  Raises when the extra area cannot be found within reach."""
    global BAND_RESERVE,BAND_SPREAD,BAND_RING
    out=copy.deepcopy(plan);report=[]
    geoms=(sidecar or {}).get("collector",{}).get("types",{})
    saved=(BAND_RESERVE,BAND_SPREAD,BAND_RING)
    P=S.Plan(out) if (out.get("die") or {}).get("pg",{}).get("domains") and out.get("partitions") else None
    try:
        BAND_RESERVE,BAND_SPREAD,BAND_RING="padded",1.0,"all"
        for tn,buses in needs.items():
            t=out["partition_types"][tn];lc=t["clock"]["landing_contract"];bands=lc["bands"]
            phy=phy_supply_rects(P,tn) if P is not None else []
            resets=reset_site_rects(lc.get("collector_tree"))+reset_site_rects((geoms.get(tn) or {}).get("tree"))
            import landing_place as LP
            resets += [list(rect) for _prefix,rect,_tag in (
                LP._reader_start_groups(t)+LP._writer_start_groups(t)+LP._status_reset_groups(t))]
            resets += [list(rect) for rect in lc.get("group_rects_um",{}).values()]
            resets=[list(r) for r in dict.fromkeys(tuple(r) for r in resets)]
            tt=copy.deepcopy(t)
            if tn in geoms:tt["_cland_geom"]=copy.deepcopy(geoms[tn]["bus_geometry"])
            for bus,need in sorted(buses.items()):
                b=bands[bus]
                if not b.get("rect_um"):raise ValueError(f"{tn}.{bus}: band has no rect (use fill-bands first)")
                # KV-CLAND-CLIP 12-16: the caller NAMED this band, so refuse loudly rather than skip quietly.
                if hard_ring_band(b,t,bus):
                    raise ValueError(f"{tn}.{bus}: band's ring is the signed hard child {b.get('hard_core') or 'cl_'+bus}, so its rect "
                                     f"is a record of that macro and holds no placeable rows: growing it would move "
                                     f"the record off its macro (HARD-RING-BAND-1).  Grow the macro's own slot, or "
                                     f"re-anchor the record with anchor_hard_bands")
                rs=[list(r) for r in (b.get("rects_um") or [b["rect_um"]])]
                have=sum((r[2]-r[0])*(r[3]-r[1]) for r in rs);target=need*headroom
                if have+1e-6>=target:
                    report.append(dict(type=tn,bus=bus,need_um2=need,have_um2=round(have,1),added=[],unchanged=True));continue
                used=[list(r) for k,o in bands.items() if k!=bus for r in (o.get("rects_um") or ([o["rect_um"]] if o.get("rect_um") else []))]+rs
                got=None;err=None
                for st in MULTI_RECT_STAGES:
                    try:got=_storage_rects(tt,bus,int(b["width"]),used,phy=phy,resets=resets,reserve=target-have,**st);break
                    except ValueError as e:err=e
                if got is None:raise ValueError(f"{tn}.{bus}: cannot add {target-have:.0f} um2 within reach: {err}")
                new=got.get("rects_um") or [got["rect_um"]]
                px,py=_bus_xy(tt,bus);allr=sorted(rs+[list(r) for r in new],key=lambda r:(_hop(r,px,py),r))
                b.update(rect_um=list(allr[0]),rects_um=allr,area_reserve_um2=round(max(b.get("area_reserve_um2",0),target),3),
                         max_pin_to_band_hop_um=round(max(_hop(r,px,py) for r in allr),3),
                         placement=f"PROPOSED legal macro-free multi-rect band ({len(allr)} rects, grown to the placement need); mapped anchoring pending",
                         grown_from_um2=round(have,1),grow_need_um2=round(need,1))
                report.append(dict(type=tn,bus=bus,need_um2=need,have_um2=round(have,1),added=new,
                                   new_um2=round(sum((r[2]-r[0])*(r[3]-r[1]) for r in allr),1),hop_um=b["max_pin_to_band_hop_um"]))
    finally:
        BAND_RESERVE,BAND_SPREAD,BAND_RING=saved
    return out,report


if __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="anchor-bands":
    # KV-CLAND-CLIP 12-16: re-anchor drifted hardened landing band records to their own ring child.  Exit 1 on any
    # refusal, and on a run that examined nothing.  --sources is REQUIRED (--no-sources is an explicit, reported
    # downgrade): the plan's own hard_cores row must be corroborated by the as-built kit, origin from macro_place.tcl
    # and outline from kit_plan.json, never both from one file.
    import argparse
    ap=argparse.ArgumentParser(prog="clock_landing_plan.py anchor-bands",
                               description="fix-only, record-to-seat: re-anchor hardened landing band records to the "
                                           "placed box of their own signed ring child")
    ap.add_argument("cmd");ap.add_argument("plan")
    ap.add_argument("--types",help="comma list of partition types (default: every counted type)")
    ap.add_argument("--bus",action="append",help="restrict to <type>/<bus> (repeatable)")
    ap.add_argument("--sources",help='json {"<type>/<inst>": {"placed_um": [..], "placed_src": "macro_place.tcl or '
                                    'counted DEF", "outline_um": [..], "outline_src": "kit_plan.json or master LEF"}}')
    ap.add_argument("--no-sources",action="store_true",help="run WITHOUT as-built corroboration (every band is "
                                                            "repaired from the plan row alone: reported, not silent)")
    ap.add_argument("--out",required=True)
    ap.add_argument("--allow-partial",action="store_true",help="write --out even when some bands were REFUSED (the repaired "
                    "ones only; exit stays 1 and the receipt says partial).  Without it a refusal writes no plan at all")
    a=ap.parse_args()
    # a plan of record is never rewritten in place: the receipt keeps the input's sha, but the bytes it names would be gone
    import os
    try:same=Path(a.out).exists() and os.path.samefile(a.plan,a.out)
    except OSError:same=False
    if same:
        print(f"anchor-bands: --out {a.out} is the same file as the input plan {a.plan} (path, symlink or hard link); a plan "
              f"of record is never overwritten in place -- write to a new path",file=sys.stderr)
        raise SystemExit(2)
    raw=json.load(open(a.plan))
    plan_sha=hashlib.sha256(open(a.plan,"rb").read()).hexdigest()
    src=json.load(open(a.sources)) if a.sources else None
    new,rep=anchor_hard_bands(raw,a.types.split(",") if a.types else None,sources=src,buses=a.bus,
                              require_sources=not a.no_sources,plan_path=a.plan)
    refused=any(r.get("verdict")=="REFUSED" for r in rep)
    for r in rep:print("OT_BAND_ANCHOR",json.dumps(r,sort_keys=True))
    if refused and not a.allow_partial:
        # all-or-nothing: a refused run leaves NO candidate plan, so a partly repaired file cannot be mistaken for the output
        print("OT_BAND_ANCHOR",band_anchor_summary(rep))
        print("anchor-bands: some bands were REFUSED, so no plan was written (--allow-partial keeps the repaired ones)",
              file=sys.stderr)
        raise SystemExit(1)
    body=json.dumps(new,indent=1)
    open(a.out,"w").write(body)
    receipt=dict(tool="clock_landing_plan.py anchor-bands",plan_in=str(Path(a.plan).resolve()),plan_in_sha256=plan_sha,
                 out=str(Path(a.out).resolve()),out_sha256=hashlib.sha256(open(a.out,"rb").read()).hexdigest(),
                 sources=str(Path(a.sources).resolve()) if a.sources else None,
                 sources_sha256=hashlib.sha256(open(a.sources,"rb").read()).hexdigest() if a.sources else None,
                 corroborated=not a.no_sources,summary=band_anchor_summary(rep),
                 partial=refused,counts={k:v for k,v in sorted(Counter(r.get("verdict") for r in rep).items())})
    open(a.out+".receipt.json","w").write(json.dumps(receipt,indent=1))
    print("OT_BAND_ANCHOR_RECEIPT",json.dumps(receipt,sort_keys=True))
    print("OT_BAND_ANCHOR",band_anchor_summary(rep))
    raise SystemExit(1 if any(r.get("verdict")=="REFUSED" for r in rep) else 0)
elif __name__=="__main__" and len(sys.argv)>1 and sys.argv[1]=="grow-bands":
    import argparse
    ap=argparse.ArgumentParser(prog="clock_landing_plan.py grow-bands",description="fix-only: grow named ring bands to headroom x the measured placement need")
    ap.add_argument("cmd");ap.add_argument("plan");ap.add_argument("--need",action="append",required=True,help="type:bus:need_um2")
    ap.add_argument("--sidecar");ap.add_argument("--headroom",type=float,default=1.25);ap.add_argument("--out",required=True)
    a=ap.parse_args();needs={}
    for n in a.need:
        tn,bus,v=n.rsplit(":",2);needs.setdefault(tn,{})[bus]=float(v)
    new,rep=grow_bands_to_need(json.load(open(a.plan)),needs,json.load(open(a.sidecar)) if a.sidecar else None,a.headroom)
    open(a.out,"w").write(json.dumps(new,indent=1))
    for r in rep:print("OT_BAND_GROW",json.dumps(r))
elif __name__=="__main__":
    import argparse
    ap=argparse.ArgumentParser(description="fix-only: re-size undersized landing storage bands (resize-bands) or fill "
                               "FAIL bands with multi-rect bands (fill-bands)")
    ap.add_argument("cmd",choices=["resize-bands","fill-bands","face-home","band-use","monitor-home"]);ap.add_argument("plan");ap.add_argument("sidecar")
    ap.add_argument("--types",help="comma list (face-home default: budgets.cland_face_home_types)");ap.add_argument("--out",required=True)
    ap.add_argument("--band-reserve",default="padded",choices=BAND_MODES,help="fill-bands: reserve mode (default padded)")
    ap.add_argument("--use-max",type=float,default=None,help="resize-bands: band-use floor (CLAND-CLASS-1, e.g. 0.5); band-use: report threshold")
    a=ap.parse_args()
    if a.cmd=="band-use":
        rows=band_use_report(json.load(open(a.plan)),a.use_max or 0.5)
        open(a.out,"w").write(json.dumps(rows,indent=1))
        for r in rows:
            if r["over"]:print("OT_BAND_USE",json.dumps(r))
        nover=sum(r["over"] for r in rows)
        print(f"OT_BAND_USE {nover}/{len(rows)} ring bands over use {a.use_max or 0.5}")
        raise SystemExit(0)
    if a.cmd=="monitor-home":     # S81-MONITOR-PIN-1745: plan -> --out plan; sidecar -> <out>.sidecar.json; rows/report beside
        new,side,rep=rehome_far_monitors(json.load(open(a.plan)),json.load(open(a.sidecar)),a.types.split(",") if a.types else None)
        open(a.out,"w").write(json.dumps(new,indent=1))
        open(a.out+".sidecar.json","w").write(json.dumps(side,indent=1))
        open(a.out+".rows.json","w").write(json.dumps(dict(rule_um=CBC.MONITOR_PIN_REACH_UM,rows=monitor_seat_rows(rep),report=rep),indent=1))
        for r in rep:print("OT_MONITOR_HOME",json.dumps(r))
        bad=[r for r in rep if r.get("new_rect_um") is None]
        print(f"OT_MONITOR_HOME {len(rep)-len(bad)} monitor seats moved to their pins, {len(bad)} without a seat within "
              f"{CBC.MONITOR_PIN_REACH_UM:g} um")
        raise SystemExit(1 if bad else 0)
    if a.cmd=="face-home":
        new,rep=rehome_far_bands(json.load(open(a.plan)),json.load(open(a.sidecar)),a.types.split(",") if a.types else None)
        open(a.out,"w").write(json.dumps(new,indent=1))
        for r in rep:print("OT_BAND_HOME",json.dumps(r))
        print(f"OT_BAND_HOME {len(rep)} bands re-homed")
        raise SystemExit(0)
    if not a.types:ap.error("--types is required")
    if a.cmd=="fill-bands":
        new,rep=fill_failed_bands(json.load(open(a.plan)),json.load(open(a.sidecar)),a.types.split(","),a.band_reserve)
        open(a.out,"w").write(json.dumps(new,indent=1))
        for r in rep:print("OT_BAND_FILL",json.dumps(r))
        hard=sum(bool(r.get("skipped_hard_ring")) for r in rep)
        print(f"OT_BAND_FILL {len(rep)-hard} FAIL bands filled, {hard} hard-ring bands skipped "
              f"(KV-CLAND-CLIP: re-anchor with anchor-bands) in {a.types}")
        raise SystemExit(0)
    new,rep=resize_undersized_bands(json.load(open(a.plan)),json.load(open(a.sidecar)),a.types.split(","),a.use_max)
    open(a.out,"w").write(json.dumps(new,indent=1))
    for r in rep:print("OT_BAND_RESIZE",json.dumps(r))
    hard=sum(bool(r.get("skipped_hard_ring")) for r in rep)
    kept=sum(r.get("new_rect_um") is None and not r.get("skipped_hard_ring") for r in rep)
    print(f"OT_BAND_RESIZE {len(rep)-kept-hard} bands re-sized, {kept} kept (no legal band at use <= 1.0), "
          f"{hard} hard-ring bands skipped (KV-CLAND-CLIP: re-anchor with anchor-bands) in {a.types}")
