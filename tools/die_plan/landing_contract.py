"""Physical pin/window contracts for the opt-in regional landing infrastructure.

Like reset wavefront pins and die clock taps, these scalar endpoints are not
functional R8 buses. Ordinary port alignment/layer rules remain unchanged.
"""
import sys
import math
import re


def _tie_unused_ok(t):
    """CLAND-TIE-2: pins a type with clock.landing_contract.tieable_children may leave without an edge: its declared tieable
    child inputs (tied to constants at the die top, CLAND-TIE-1) and its monitor outputs (cland_up_*, fclk_out_cland_up),
    which float on an instance outside the collector.  A type without tieable_children keeps the strict 'no absent-child ties'
    rule."""
    import landing_tie_children as LTC
    lc=(t.get("clock") or {}).get("landing_contract") or {}
    tie=LTC.tie_ports(lc.get("tieable_children"))
    uses = set(LTC.seam_use_ports(lc.get("tieable_children")).values())
    return set(tie)|uses|{"cland_up_ready","cland_up_fault","fclk_out_cland_up"} if tie else set()


def _dormant_open(t,part):
    """UNIFY-TOOLS-R3 DORMANT: the ring / forwarded pins of the landed class slots this copy declares spare
    (partitions[].spare_ends) whose dormant strap strap_ca_off_<slot>_i the type declares: tied 0 / open at the parent."""
    off={c["name"][len("strap_ca_off_"):-2] for c in t.get("count_straps",[]) if c["name"].startswith("strap_ca_off_")
         and c["name"].endswith("_i")}
    sp={n[:-2] if n.endswith(("_i","_o")) else n for n in part.get("spare_ends") or []}&off
    return {f"{pin}_{n}_i" for n in sp for pin in ("fclk_in","cland_fstart_in")}|{
        f"{pin}_{n}_o" for n in sp for pin in ("fclk_out","cland_fstart_out")}


STAGE_HOP_LIMIT_UM=405.0
STAGE_HOP_FROZEN=None


def _frozen_hops():
    """landing_stage_hops_frozen.json: {type: {chain: longest hop um}} of the chains already over the limit when the plan was frozen (report-only)"""
    global STAGE_HOP_FROZEN
    if STAGE_HOP_FROZEN is None:
        import json
        from pathlib import Path
        f=Path(__file__).with_name("landing_stage_hops_frozen.json")
        try:STAGE_HOP_FROZEN=json.loads(f.read_text())
        except (OSError,ValueError):STAGE_HOP_FROZEN={"unreadable":str(f)}      # a missing / unreadable list is never a silent report-only (COORD 12-23)
    return STAGE_HOP_FROZEN


def _stage_chains(o,path):
    """-> (path, stage xy list) of every `stages` list whose entries carry xy_um, anywhere under o"""
    if isinstance(o,dict):
        st=o.get("stages")
        if isinstance(st,list) and st and isinstance(st[0],dict) and "xy_um" in st[0]:
            yield path,[s["xy_um"] for s in st if s.get("xy_um")]
        for k,v in o.items():yield from _stage_chains(v,path+"/"+k)
    elif isinstance(o,list):
        for i,v in enumerate(o):yield from _stage_chains(v,path+"[%d]"%i)


def check_stage_hops(P,frozen=None,limit=STAGE_HOP_LIMIT_UM):
    """KV-WIDE 12-23 (COORD GO): the 405 um landing reach also holds between CONSECUTIVE STAGES of every clock.landing_* chain (reader_start, writer_start,
    raw_branches, ...): partition_types.<t>.clock.<landing_*>...stages[*].xy_um.  Until now only landing_network edges and declared export relays were checked; io_ft's
    1.5 mm hops (12 repeaters of wire per hop) are the 35 TT-setup fails of the rebuilt kit.  A chain over the limit that is NOT in the frozen list (a new or changed row), or
    whose hop grew past the frozen one, is an ERROR; a frozen one that did not grow is a WARNING (report-only).  Every finding names type, chain, hop index and length.
    -> dict(errors=[..], warnings=[..], findings=[dict(type,chain,hop,length_um,frozen_um,level)])"""
    import math
    die=(getattr(P,"die",None) or {}).get("name")
    out=dict(errors=[],warnings=[],findings=[])
    if frozen is None:
        doc=_frozen_hops()
        # a die with no frozen list (QC, S81, HEAD: 21 QC types are over the limit today) is REPORT-ONLY until its own list exists: the check never turns a whole existing die red
        frozen=doc.get("chains",{}) if doc.get("die")==die else None
        if "unreadable" in doc:
            # a missing / unreadable list is never a silent report-only (COORD 12-23): the KV die cannot be judged without it = ERROR; any other die stays report-only with a visible line
            msg=f"landing_stage_hops_frozen.json missing or unreadable ({doc['unreadable']}): the stage-hop check cannot tell frozen chains from new ones"
            out["errors" if die=="qwen_kvsys" else "warnings"].append(msg)
            frozen={} if die=="qwen_kvsys" else None
    types=getattr(P,"types",None) or {}
    for tn,t in sorted(types.items()):
        clock=(t.get("clock") if isinstance(t,dict) else None) or {}
        for k,v in clock.items():
            if not str(k).startswith("landing_"):continue
            for path,xy in _stage_chains(v,k):
                hops=[math.dist(xy[i],xy[i+1]) for i in range(len(xy)-1)]
                if not hops or max(hops)<=limit:continue
                i=max(range(len(hops)),key=hops.__getitem__)
                ref=((frozen or {}).get(tn) or {}).get(path)
                level="warning" if frozen is None or (ref is not None and max(hops)<=ref+1) else "error"
                msg=(f"{tn}.{path}: stage hop {i}->{i+1} is {hops[i]:.0f} um > {limit:g} um landing reach"
                     +(" (die has no frozen list: report-only)" if frozen is None else f" (frozen plan row: {ref} um, report-only)" if level=="warning" else (f" (grew from the frozen {ref} um)" if ref is not None else " (new or changed chain)")))
                out["errors" if level=="error" else "warnings"].append(msg)
                out["findings"].append(dict(type=tn,chain=path,hop=i,length_um=round(hops[i],1),frozen_um=ref,level=level))
    return out


def check(P,sidecar=None):
    """sidecar: optional compose sidecar; with it a declared START tree must equal the sidecar's (see _start_tree_check)."""
    net=P.clock.get("landing_network")
    hops=check_stage_hops(P)
    if not net:return dict(errors=list(hops["errors"]),warnings=list(hops["warnings"]),pins=0,edges=0,max_hop_um=0)
    errors=[];pinmap={};count=0
    for tn,t in P.types.items():
        c=t.get("clock",{}).get("landing_contract",{})
        ps={}
        for p in c.get("pins",[]):
            name=p.get("name");x,y=p.get("xy_um",[float("nan"),float("nan")]);w,h=t["outline_um"]
            if name in ps:errors.append(f"{tn}: duplicate infrastructure pin {name}")
            ps[name]=p;count+=1
            if p.get("dir") not in ("in","out") or p.get("kind") not in ("clock","ctl") or p.get("epoch") is not False:
                errors.append(f"{tn}.{name}: scalar clock/control pin without epoch required")
            if not all(math.isfinite(v) for v in (x,y)) or not (0<=x<=w and 0<=y<=h):
                errors.append(f"{tn}.{name}: pin outside its unchanged type outline")
            elif p.get("layer") in P.layers and not _pin_inside(P,t,p):
                errors.append(f"{tn}.{name}: placed pin rectangle outside its unchanged type outline")
            if p.get("layer") not in P.layers or int(p.get("layer","M99")[1:])>7:
                errors.append(f"{tn}.{name}: partition infrastructure pin must be on M7 or below")
            if p.get("kind")=="clock" and p.get("dir")=="in":
                ec=[e for e in t.get("clock",{}).get("edge_clocks",[]) if e["port"]==name]
                if len(ec)!=1 or ec[0].get("period_mult",1)!=1:errors.append(f"{tn}.{name}: declared same-frequency clock required")
        import landing_tie_children as LTC
        for name in LTC.seam_use_ports(c.get("tieable_children")).values():
            pin = ps.get(name, {})
            if (pin.get("dir"), pin.get("kind")) != ("in", "ctl"):
                errors.append(f"{tn}.{name}: missing declared physical seam-child use strap")
        pinmap[tn]=ps
    uses={};maxhop=0;groups={}
    for edge in net.get("edges",[]):
        points=[]
        if edge.get("width")!=1 or edge.get("epoch") is not False or edge.get("kind") not in ("ctl","clock"):
            errors.append(f"{edge.get('id')}: scalar clock/control infrastructure edge required")
        if edge.get("kind")=="ctl" and not (edge.get("source_registered") and edge.get("capture_registered")):
            errors.append(f"{edge.get('id')}: status hop must have registered ends")
        for side,d in (("src","out"),("dst","in")):
            e=edge[side];pn=e["part"];name=e["bus"]
            if pn not in P.parts:errors.append(f"{edge.get('id')}: real partition endpoint required");continue
            p=pinmap[P.parts[pn]["type"]].get(name)
            if not p:errors.append(f"{edge.get('id')}: missing physical {pn}.{name}");continue
            if p["dir"]!=d or p["kind"]!=edge["kind"]:errors.append(f"{edge.get('id')}: endpoint role mismatch {pn}.{name}")
            points.append(P.to_die(pn,p["xy_um"]));uses[(pn,name)]=uses.get((pn,name),0)+1
        relays=edge.get("relays")
        if relays is not None:
            # R-REACH-1 monitor relays: a forwarded-clock status bundle (one clock edge + its ctl edges, same relay_group)
            # re-registered on its own forwarded clock at each relay site (ctl: one flop per relay; clock: a buffer);
            # every segment keeps the reach limit.  Same sites for every edge of the group (checked below).
            if not isinstance(relays,list) or not relays or not edge.get("relay_group") or any(
                    r.get("kind") not in ("fwd_clock_relay","die_clock_relay") or len(r.get("xy_um",[]))!=2 or not all(math.isfinite(float(v)) for v in r["xy_um"])
                    for r in relays):
                errors.append(f"{edge.get('id')}: relays need relay_group + fwd/die_clock_relay sites with finite xy_um");relays=[]
            else:groups.setdefault(edge["relay_group"],[]).append(edge)
        if len(points)==2:
            pts=[points[0]]+[tuple(float(v) for v in r["xy_um"]) for r in relays or []]+[points[1]]
            hop=max(sum(abs(a-b) for a,b in zip(p,q)) for p,q in zip(pts,pts[1:]));maxhop=max(maxhop,hop)
            limit=float(edge.get("max_hop_um",405))
            if limit>405 or hop>limit+1e-6:errors.append(f"{edge.get('id')}: actual endpoint hop {hop:.3f}um exceeds405")
    for g,es in sorted(groups.items()):
        # fwd_clock_relay: one forwarded clock edge carries the relay clock; die_clock_relay: status only, each site
        # clocked from a declared die clock-tree node
        clk=[e for e in es if e["kind"]=="clock"];lead=(clk or es)[0]
        kinds={r["kind"] for e in es for r in e["relays"]}
        if kinds!={"fwd_clock_relay" if clk else "die_clock_relay"} or len(clk)>1 or any(
                (e["src"]["part"],e["dst"]["part"])!=(lead["src"]["part"],lead["dst"]["part"]) or
                [r["xy_um"] for r in e["relays"]]!=[r["xy_um"] for r in lead["relays"]] for e in es) or (
                not clk and any(not r.get("clock_node") or len(r.get("clock_node_xy_um",[]))!=2 for e in es for r in e["relays"])):
            errors.append(f"relay group {g}: needs one forwarded clock edge (fwd_clock_relay) or die clock nodes "
                          f"(die_clock_relay), every edge on the same parts and relay sites")
    st=net.get("start_tree")
    st_sum=None;opened=set()
    if st is not None:
        st_sum,opened=_start_tree_check(P,st,pinmap,uses,errors,sidecar)
    elif sidecar is not None and ((sidecar.get("count_aligned") or {}).get("start_pins") or {}).get("ports"):
        errors.append("start tree: sidecar count_aligned.start_pins present but the plan declares no landing_network.start_tree")
    for pn,p in P.parts.items():
        for name in pinmap[p["type"]]:
            n=uses.get((pn,name),0)
            if (pn,name) in opened:continue          # declared open START launch output (proved in _start_tree_check)
            if st is not None and name==START_PIN_OUT and n>=1:continue   # one launch pin, fanned out at the die top
            if n==0 and name in _tie_unused_ok(P.types[p["type"]]):continue   # CLAND-TIE-2: declared tieable child / floating monitor output
            if n==0 and name in ROLE_STRAP_OPEN and P.types[p["type"]].get("landing_role_strap") is True:continue
            if n==0 and name in _dormant_open(P.types[p["type"]],p):continue   # UNIFY-TOOLS-R3 DORMANT spare slot
            if n!=1:errors.append(f"{pn}.{name}: infrastructure pin used {n} times (no absent-child ties)")
    obs=net.get("root_observer",{})
    if obs.get("part") not in P.parts or not all(obs.get(k) for k in ("module","fault_port","ready_port")):
        errors.append("real local controller observer is required (no new external status ports)")
    errors+=check_export_relays(P)["errors"]   # KV-HUB-LEG405: declared export relays only
    errors+=hops["errors"]                     # KV-WIDE 12-23: consecutive-stage hops of the landing start / raw chains
    return dict(errors=errors,pins=count,edges=len(net.get("edges",[])),max_hop_um=maxhop,
                warnings=hops["warnings"]+[f"counted reset row {w['type']}.{w['port']} {w['instance']}: tree xy {w['tree_xy_um']} / net {w['tree_net']} "
                          f"is {w['tree_distance_um']} um from the row; the counted database ({w['odb_sha256'][:12]}) is {w['counted_distance_um']} um"
                          for _,w in sorted(getattr(P,"_counted_row_warnings",{}).items())],
                physical_qualified=False,observer=obs,**({"start_tree":st_sum} if st_sum is not None else {}))


# ---- external START tree (DIE-HEAD-11 start_ports; COORD 10-28 22:37 TOK-HEAD-LAND-1 ASK2 -> DIE-HEAD-21) ----------
# A count-aligned bind with start_tree="clock" gives each region origin ONE cland_tstart_in and each launch partition ONE
# cland_tstart_out (clock_landing_plan._ca_start_pins).  Real -> real start ports are plan ports and become ordinary
# landing_network edges.  Ends at a virtual region are die-level start stages (start_stage_emit.py ot_die_start_stages:
# rs_<region> read / pst_<region> driven), wired by clock_landings.top_rtl from the sidecar count_aligned.start_pins -- NOT
# network edges, so before this declaration every such pin read "used 0 times".  They are now DECLARED in the plan
# (landing_network.start_tree, written by compose from the same start_pins) and PROVED here, in the same declare-and-prove
# form as the fstart START inputs (face_guard land_slots "starts"):
#   use  {part, pin, net}: pin is a START pin of that part's type contract (ctl, scalar, right dir); an input reads exactly
#        one pst_<region> stage net, an output drives rs_<region> stage net(s); each pst_ net lands on one origin, each
#        rs_ net has one launch partition; a pin is used once by the start tree and never also by a network edge.
#   open {part, pin}: ONLY a cland_tstart_out of a type-shared copy that launches nothing (left unconnected at the die
#        top; an unused output is not a tie).  A START INPUT is never open: an unread start input would be a tied
#        absent child, so it keeps the "used 0 times" error.
#   side: with the compose sidecar, the declaration must equal the sidecar start tree that top_rtl wires (every
#        die_inputs / die_outputs entry declared, nothing else), and every START pin of every partition is accounted for.
# An undeclared START pin with no edge still fails "used 0 times"; any error here is a landing-contract error (the
# compose report and die check FAIL on any error).
START_PIN_IN="cland_tstart_in"     # == clock_landings.START_PIN_IN == count_align_bind.START_PIN_IN
START_PIN_OUT="cland_tstart_out"   # == clock_landings.START_PIN_OUT
# UNIFY-TOOLS ROLE-STRAP (class_merge): one type serves the origin and the relay copies of a region; strap_ca_relay
# selects the start.  clock_landings ties the unread start input of each copy to 1'b0 (origin: cland_rstart_in;
# relay: cland_tstart_in) and a copy without a relay_tx leaves cland_rstart_out open, so these may be used 0 times.
ROLE_STRAP_OPEN=frozenset((START_PIN_IN,"cland_rstart_in","cland_rstart_out"))
RAW_RESET_PIN_OUT="cland_raw_reset_out"
START_FORM="die_start_stages"
_NET={START_PIN_IN:re.compile(r"^pst_\w+$"),START_PIN_OUT:re.compile(r"^rs_\w+$"), RAW_RESET_PIN_OUT:re.compile(r"^rraw_\w+$")}


def start_declaration(start_pins,part_types,type_pins,edge_uses,raw_outputs=None):
    """landing_network.start_tree for a compose: start_pins = sidecar count_aligned.start_pins (clock_landings.start_pins),
    part_types {part: type}, type_pins {type: {pin: dir}} (landing contract pins), edge_uses {(part, pin)} already used by
    network edges.  Uses = the die-level stage ends; open = launch outputs of copies that launch nothing."""
    uses=[]
    for e in start_pins.get("die_inputs",[]):
        u=dict(part=e["src_part"],pin=START_PIN_OUT,net=e["net"])
        if u not in uses:uses.append(u)
    for e in start_pins.get("die_outputs",[]):
        uses.append(dict(part=e["dst_part"],pin=START_PIN_IN,net=e["net"]))
    uses += [dict(part=e["src_part"],pin=e.get("src_port",RAW_RESET_PIN_OUT),net=e["net"]) for e in start_pins.get("reset_inputs",[])]
    used={(u["part"],u["pin"]) for u in uses}|set(edge_uses)
    opened=[dict(part=pn,pin=START_PIN_OUT) for pn,tn in sorted(part_types.items())
            if type_pins.get(tn,{}).get(START_PIN_OUT)=="out" and (pn,START_PIN_OUT) not in used]
    opened += [dict(part=pn,pin=RAW_RESET_PIN_OUT) for pn,tn in sorted(part_types.items())
               if type_pins.get(tn,{}).get(RAW_RESET_PIN_OUT)=="out" and (pn,RAW_RESET_PIN_OUT) not in used]
    opened += [dict(part=pn,pin=pin) for pn,tn in sorted(part_types.items())
               for pin in sorted((raw_outputs or {}).get(tn,()))
               if type_pins.get(tn,{}).get(pin)=="out" and (pn,pin) not in used]
    return dict(form=START_FORM,pins=dict(input=START_PIN_IN,output=START_PIN_OUT),
                source="sidecar count_aligned.start_pins (clock_landings.top_rtl wires it)",
                uses=sorted(uses,key=lambda u:(u["part"],u["pin"],u["net"])),open=opened)


COUNTED_ROW_MAX_UM=5.0      # row xy to the counted database's relay cell (Manhattan); above it the row is named and refused.
#                           A SCREEN chosen by DIE-HEAD 12-22, NOT an electrical or wire-length limit (timing row not measured).  Largest proved row on HEAD after the
#                           13 plan corrections: 4.536 um of 167 (counted_reset_rows.py prints it on every run); raise this only with a measured figure
_HEX64=re.compile(r"[0-9a-f]{64}")


def counted_row_confirmed(row,tn=None,shas=None):
    """-> (True, None) | (False, why).  row["counted_db"] = the counted database's record for this raw reset export:
      odb_sha256   sha256 of the counted database file; MUST equal shas[tn] (the kit's own record of that database: P._counted_db_shas,
                   from the --block-metal map; no entry or another sha = refused; the proof's own sha is never trusted alone)
      db_port      the database port the export leaves by (the row's existing_port, else its port)
      db_instance  the database's name of the relay that drives db_port (the row's `instance` is the RTL name; the two differ for a
                   database whose relays were renumbered, e.g. hd_tile: the walk below is what ties them)
      relay_cell   a cell of that relay in the database: "<db_instance>/..."
      cell_xy_um   centre of relay_cell in the database
      chain        [[net, driver instance], ..] walked in the database from db_port back through buffers/inverters; first net is db_port,
                   last driver is chain_end (the database's own net names; the plan's net name does not exist there)
      chain_end    the last driver of chain: "<db_instance>/..." (the port is driven by this relay)
      distance_um  Manhattan distance of cell_xy_um to the row's xy_um, recomputed here and <= COUNTED_ROW_MAX_UM
    This function cannot read the database: a handwritten record that is self-consistent passes here.  Proofs come only from
    counted_reset_rows.py, and `counted_reset_rows.py --verify` recomputes every proof of a plan from the dumps (kit start gate)."""
    c=row.get("counted_db")
    if not isinstance(c,dict):return False,"counted_db is not an object"
    need={"odb_sha256","db_port","db_instance","relay_cell","cell_xy_um","chain","chain_end","distance_um"}
    if set(c)!=need:return False,f"counted_db keys {sorted(set(c)^need)} missing/unknown"
    if not isinstance(c["odb_sha256"],str) or not _HEX64.fullmatch(c["odb_sha256"]):return False,"odb_sha256 is not 64 hex"
    want=(shas or {}).get(tn)
    if want is None:return False,f"no independent sha of the counted database of type {tn} (kit --block-metal map): the proof's sha cannot be checked"
    if c["odb_sha256"]!=want:return False,f"odb_sha256 {c['odb_sha256'][:12]} is not the counted database {want[:12]} of type {tn}"
    inst=c["db_instance"]
    if not isinstance(inst,str) or not inst:return False,"db_instance is not a name"
    if c["db_port"]!=(row.get("existing_port") or row.get("port")):return False,f"db_port {c['db_port']!r} is not the exported port"
    for k in ("relay_cell","chain_end"):
        if not isinstance(c[k],str) or not c[k].startswith(f"{inst}/"):
            return False,f"{k} {c[k]!r} is not a cell of the database relay {inst}"
    ch=c["chain"]
    if not (isinstance(ch,list) and ch and all(isinstance(x,list) and len(x)==2 and all(isinstance(v,str) for v in x) for x in ch)):
        return False,"chain is not a list of [net, driver] pairs"
    if ch[0][0]!=c["db_port"]:return False,f"chain starts at net {ch[0][0]!r}, not at the exported port {c['db_port']!r}"
    if ch[-1][1]!=c["chain_end"]:return False,f"chain ends at {ch[-1][1]!r}, not at chain_end {c['chain_end']!r}"
    xy=c["cell_xy_um"];rxy=row.get("xy_um")
    if not (isinstance(xy,list) and len(xy)==2 and isinstance(rxy,list) and len(rxy)==2 and all(isinstance(v,(int,float)) for v in xy)):
        return False,"cell_xy_um / xy_um malformed"
    d=abs(xy[0]-rxy[0])+abs(xy[1]-rxy[1])
    if d>COUNTED_ROW_MAX_UM:return False,f"row xy is {d:.2f} um from the counted relay cell (limit {COUNTED_ROW_MAX_UM})"
    if not isinstance(c["distance_um"],(int,float)) or abs(c["distance_um"]-d)>0.01:
        return False,f"recorded distance {c['distance_um']} != recomputed {d:.3f}"
    return True,None


def _typed_raw_reset_output(P,tn,name,pinmap,cache):
    """Actual registered raw-wavefront producer, never a prefix-based exception."""
    if tn not in cache:
        import reset_tree as RT
        try:
            tree=RT.for_type(P,tn)
            relays=RT.start_relays(tree) if tree.get("start") else tree["relays"]
            cache[tn]={r["name"]:r for r in relays if not tree.get("start") or
                       r.get("role") in ("raw","boot","bootstrap_transport")}
        except (RT.ResetError,KeyError,ValueError,TypeError) as ex:
            cache[tn]=str(ex)
    sources=cache[tn]
    if not isinstance(sources,dict):return False,f"raw reset tree invalid: {sources}"
    rows=[r for r in P.types[tn].get("reset_start_raw_exports",[]) if r.get("port")==name and not r.get("existing_port")]
    if len(rows)!=1:return False,"not one declared raw reset export"
    row=rows[0];pin=pinmap.get(tn,{}).get(name,{})
    if (pin.get("dir"),pin.get("kind"),pin.get("source_registered"))!=("out","ctl",True):
        return False,"raw reset export requires a registered control OUTPUT"
    source=sources.get(row.get("instance"))
    def same_xy(a,b):
        return len(a or ())==len(b or ())==2 and all(abs(x-y)<=1e-6 for x,y in zip(a,b))
    # DIE-HEAD 12-22: a row may carry the counted database's own proof (counted_db).  The counted database is the truth for a
    # built block: a row with a VALID proof is compared with the database, never with a re-derived tree (the derivation changes
    # with the views installed and with the neighbours' views).  A tree that disagrees with such a row is a WARN with the distance.
    # The proof is read only when the tree disagrees; no proof: the exact comparison with the tree below, unchanged; a proof that is
    # refused (no independent sha, another sha, a bad chain, > limit) leaves the row refused by name.
    proof=row.get("counted_db")
    if source is None or source.get("q")!=row.get("net") or not same_xy(source.get("xy"),row.get("xy_um")):
        if proof is None:
            return False,"raw reset export source instance/net/xy differs from actual reset tree"
        okp,whyp=counted_row_confirmed(row,tn,getattr(P,"_counted_db_shas",None))
        if not okp:return False,f"{tn}.{name} {row.get('instance')}: differs from the reset tree and the counted_db proof is refused: {whyp}"
        sxy=source.get("xy") if source else None
        dist=None if not sxy or len(sxy)!=2 else round(abs(sxy[0]-row["xy_um"][0])+abs(sxy[1]-row["xy_um"][1]),3)
        P.__dict__.setdefault("_counted_row_warnings",{})[(tn,name)]=dict(
            type=tn,port=name,instance=row.get("instance"),row_net=row.get("net"),row_xy_um=list(row.get("xy_um") or ()),
            tree_net=None if source is None else source.get("q"),tree_xy_um=None if not sxy else list(sxy),
            tree_distance_um=dist,counted_distance_um=proof["distance_um"],odb_sha256=proof["odb_sha256"])
    # The physical output pin is track-snapped and may be de-duplicated beside
    # this raw FF. Source coordinates stay exact above; ordinary pin/GEOM gates
    # continue to judge the separate pin location and pin-to-register distance.
    if pin.get("source_instance")!=row["instance"]:
        return False,"raw reset export pin source differs from declaration"
    if P.types[tn].get("private_reset_start_exports"):
        if (pin.get("source_net"),pin.get("source_copy_from_net"),pin.get("source_output_pin"))!=(name,row["net"],"export_q"):
            return False,"raw reset private output does not copy the declared raw source"
    elif pin.get("source_net")!=row["net"]:
        return False,"raw reset export pin net differs from actual source"
    return True,None


def _start_tree_check(P,st,pinmap,uses,errors,side):
    """prove the declared START tree; adds its uses into `uses`; -> (summary, {(part, pin)} declared open)."""
    def bad(m):errors.append("start tree: "+m)
    if not isinstance(st,dict) or st.get("form")!=START_FORM:
        bad(f"form {st.get('form') if isinstance(st,dict) else st!r} (want {START_FORM})");return dict(uses=0,open=0),set()
    if set(st)-{"form","pins","source","uses","open","provider","reset_source"}:bad(f"unknown keys {sorted(set(st)-{'form','pins','source','uses','open','provider','reset_source'})}")
    if st.get("pins",dict(input=START_PIN_IN,output=START_PIN_OUT))!=dict(input=START_PIN_IN,output=START_PIN_OUT):
        bad(f"pins {st.get('pins')} (want input {START_PIN_IN}, output {START_PIN_OUT})")
    provider_summary=None
    if "provider" in st:
        import start_provider_plan as SP
        try:
            proof=SP.check(P,st["provider"])
            provider_summary={k:v for k,v in proof.items() if k!="errors"}
            for message in proof["errors"]:bad(message)
        except (KeyError,ValueError,TypeError,StopIteration) as ex:
            bad(f"invalid physical provider contract: {ex}")
    reset_summary=None
    if "reset_source" in st:
        import reset_route as RR
        reset_summary=RR.check_provider_root(P,st["reset_source"],st.get("provider"))
        for message in reset_summary["errors"]:bad(message)
    want={START_PIN_IN:"in",START_PIN_OUT:"out",RAW_RESET_PIN_OUT:"out"}
    edge_used={k for k,v in uses.items() if v}
    raw_cache={};raw_outputs={}
    seen=set();declared=set();net_parts={};net_pins={};n_ok=0

    def pin_ok(pn,pin,what):
        if pn not in P.parts:
            bad(f"{what} {pn}.{pin}: not a plan partition");return False
        if pin not in want:
            tn=P.parts[pn]["type"]
            if not any(r.get("port")==pin for r in P.types[tn].get("reset_start_raw_exports",[])):
                bad(f"{what} {pn}.{pin}: only {START_PIN_IN}/{START_PIN_OUT} or declared raw outputs are START-tree pins");return False
            good,why=_typed_raw_reset_output(P,tn,pin,pinmap,raw_cache)
            if not good:bad(f"{what} {pn}.{pin}: {why}");return False
            raw_outputs.setdefault(tn,set()).add(pin)
        p=pinmap[P.parts[pn]["type"]].get(pin)
        if not p:
            bad(f"{what} {pn}.{pin}: type {P.parts[pn]['type']} has no such landing-contract pin");return False
        if p.get("dir")!=want.get(pin,"out") or p.get("kind")!="ctl":
            bad(f"{what} {pn}.{pin}: dir/kind {p.get('dir')}/{p.get('kind')} (want {want.get(pin,'out')}/ctl)");return False
        # A real registered launch may fan out to a direct real child and
        # to virtual START stages. A capture input still has exactly one source;
        # an open output cannot simultaneously drive any edge.
        if (pn,pin) in edge_used and not (what == "use" and pin == START_PIN_OUT):
            bad(f"{what} {pn}.{pin}: also used by a landing_network edge");return False
        return True
    for u in st.get("uses") or []:
        pn,pin,nt=u.get("part"),u.get("pin"),u.get("net")
        if (pn,pin,nt) in seen:bad(f"use {pn}.{pin} -> {nt}: declared twice");continue
        seen.add((pn,pin,nt))
        if not pin_ok(pn,pin,"use"):continue
        raw_net="wr_"+re.sub(r"[^A-Za-z0-9_]","_",pn)+"__"+str(pin)
        if not isinstance(nt,str) or (not _NET[pin].match(nt) if pin in _NET else nt!=raw_net):
            bad(f"use {pn}.{pin}: net {nt!r} is not a die start-stage {'pst_' if pin==START_PIN_IN else 'rs_'}<region> net");continue
        if (pn,pin) in declared:
            bad(f"use {pn}.{pin}: on more than one stage net (one start wire per pin)");continue
        net_parts.setdefault(nt,set()).add(pn)
        net_pins.setdefault(nt,set()).add(pin)
        declared.add((pn,pin));uses[(pn,pin)]=uses.get((pn,pin),0)+1
        n_ok+=1
    for nt,ps in sorted(net_parts.items()):
        # HEADSTART v3 (12-01): one physical START provider output may feed several capture inputs of one die origin
        # (host_e/host_w share b4256/start_o, route_pair_not_one_bound_net); the provider contract above proves the single source
        if len(ps)>1 and nt.startswith("pst_") and "provider" in st and net_pins.get(nt)=={START_PIN_IN}:continue
        if len(ps)!=1:bad(f"stage net {nt} on {len(ps)} partitions {sorted(ps)[:3]} (want one {'origin' if nt.startswith('pst_') else 'launch partition'})")
    opened=set()
    for o in st.get("open") or []:
        pn,pin=o.get("part"),o.get("pin")
        if pin==START_PIN_IN:
            bad(f"open {pn}.{pin}: a START input cannot be open (unread start = tied absent child)");continue
        if not pin_ok(pn,pin,"open"):continue
        if (pn,pin) in declared or (pn,pin) in opened:
            bad(f"open {pn}.{pin}: also declared used / open twice");continue
        opened.add((pn,pin))
    if side is not None:
        sp=(side.get("count_aligned") or {}).get("start_pins")
        if not sp:
            bad("sidecar has no count_aligned.start_pins to prove the declaration against")
        else:
            for tn,t in P.types.items():
                for row in t.get("reset_start_raw_exports",[]):
                    if row.get("existing_port"):continue
                    good,why=_typed_raw_reset_output(P,tn,row.get("port"),pinmap,raw_cache)
                    if good:raw_outputs.setdefault(tn,set()).add(row["port"])
                    else:bad(f"{tn}.{row.get('port')}: {why}")
            exp=start_declaration(sp,{pn:p["type"] for pn,p in P.parts.items()},
                                  {tn:{n:q.get("dir") for n,q in ps.items()} for tn,ps in pinmap.items()},edge_used,raw_outputs)
            got_u={(u.get("part"),u.get("pin"),u.get("net")) for u in st.get("uses") or []}
            exp_u={(u["part"],u["pin"],u["net"]) for u in exp["uses"]}
            for x in sorted(exp_u-got_u)[:20]:bad(f"sidecar start-tree end {x[0]}.{x[1]} -> {x[2]} not declared")
            for x in sorted(got_u-exp_u)[:20]:bad(f"declared use {x[0]}.{x[1]} -> {x[2]} not in the sidecar start tree")
            got_o={(o.get("part"),o.get("pin")) for o in st.get("open") or []}
            exp_o={(o["part"],o["pin"]) for o in exp["open"]}
            for x in sorted(got_o^exp_o)[:20]:bad(f"open {x[0]}.{x[1]}: declaration != sidecar start tree")
    return dict(uses=n_ok,open=len(opened),stage_nets=len(net_parts),
                **({"physical_provider":provider_summary} if provider_summary is not None else {}),
                **({"local_root_reset":{k:v for k,v in reset_summary.items() if k!="errors"}} if reset_summary is not None else {})),opened


def on_track(P,layer,x,y):
    """FLOW-KITFAIL-2 10-29 (DIE-HEAD-34: hd_mesh_e rst_start_raw_0/1 DRT-0255 twice at x 558.72 = half an M7 pitch
    off the plan track 558.752): a landing pin is drawn as a narrow rectangle on its layer, so its crossing coordinate
    (x of a vertical layer, y of a horizontal one) must sit on a plan track (offset + k * pitch, make_tracks.tcl).
    Snap it to the nearest track; a pin already on a track keeps its exact coordinate (byte-identical io.tcl)."""
    L=getattr(P,"layers",{}).get(layer)
    if not L or not L.get("pitch_um"):return x,y
    def snap(v):
        k=round((v-L["offset_um"])/L["pitch_um"])
        q=round(L["offset_um"]+k*L["pitch_um"],4)
        return v if abs(q-v)<5e-5 else q
    return (snap(x),y) if L.get("dir")=="V" else (x,snap(y))


# DIE-QC-67 PINDUP 11-03 (tt_ctlm GRT-0031/GRT-0080 "Invalid pin placement", 12 QC types): landing scalars are placed
# independently from their bus windows (clock_landing_plan._scalar: window centre + 2.16 um steps), so two pins of a
# type can get the same site: buses exactly 8.64 um apart (fclk_out_<a> / cland_fstart_out_<b>), or two children at one
# seam point (cland_dn_ready_0 / _1), or overlap on one track.  OpenROAD refuses two pins at one position on one layer.
SEPARATE_STEP_UM=2.16   # the generator's own spacing between landing scalars


# KV-PIN-TALL 12-08: an edge clock input is not placed as a 0.432 um landing scalar: gen_phys io_tcl places it as an
# interior die spine tap, 4 * PIN_LEN_UM = 0.768 um tall (more with clock.tap_pin_heights_um).  Judged at 0.432 um, a
# scalar 0.576 um above or below it was "free" and the two nets shorted on the pin layer (KV hub_C 16, hub_Wi 15,
# hub_Wo 3, hub_Ei 1 pairs; also two edge clocks against each other).  OPT-IN (plan die.pin_tall_rule, or per type
# pin_tall_rule): it moves pins, so a plan with routed / signed blocks adopts it only with a rebuild (QC qc52: 13 types
# move under the old rule, 37 under this one).  Default off = unchanged sites.
EDGE_CLOCK_H_UM=.768


def pin_tall(P,t):
    return bool(t.get("pin_tall_rule",(getattr(P,"die",None) or {}).get("pin_tall_rule",False)))


def _pin_h(t,name,on=True):
    if not on or name not in {e["port"] for e in t.get("clock",{}).get("edge_clocks",[])}:return .432
    return max(EDGE_CLOCK_H_UM,t.get("clock",{}).get("tap_pin_heights_um",{}).get(name,EDGE_CLOCK_H_UM))


def _rects_overlap(a,b,ha=.432,hb=.432):
    """Pin rectangles 0.0800 wide, ha / hb tall (io_tcl) overlap (the same site is the extreme case)."""
    return abs(a[0]-b[0])<.08-1e-6 and abs(a[1]-b[1])<(ha+hb)/2-1e-6


def _pins_touch(a,b,ha,hb,tall):
    """overlapping_pins test.  Tall rule: one pin spacing too -- the placed spine tap is snapped (QC fw types: planned
    0.613 um apart, placed 0.598 um, a 2 nm short with the clock pin), so the bare heights do not prove clearance."""
    return abs(a[0]-b[0])<.08-1e-6 and abs(a[1]-b[1])<(ha+hb)/2+(.04 if tall else 0.)-1e-6


def _site_clear(a,b,ha=.432,hb=.432):
    """A new site keeps one pin width / spacing from every other pin rectangle."""
    return abs(a[0]-b[0])>=.08+.04 or abs(a[1]-b[1])>=(ha+hb)/2+.04


# PG-AWARE-1 11-14 (FABLE-HARD-QCHEAD section 2, the 630-kit scan rule): a landing pin inside the core must keep a via
# path off the partition PG grid.  QC su_l0 cland_tstart_in (M7, 0.080 x 0.432 at y 174.952) lies wholly over the M6 pair
# 174.624-175.296: no M6 track under it is legal, the router leaves along M7 with a 0.032 wire = Rect Only DRC 3 on every
# build (same: HEAD hd_spn_end rst_start_raw_5, hd_host_e rst_start_raw_0/2).  pg_access.pin_ok: an interior pin on a
# vertical layer holds an M6 (M7) / M5 (M6) track >= 0.072 um from every PG stripe inside its extent, and its own crossing
# track is off the stripes.  Hard types keep their LEF sites (the core owner fixes the view).
PIN_W_UM,PIN_H_UM=.08,.432   # site reservation of one pin: every spacing / overlap test above and below keeps using it, so no site moves
# Drawn width (PIN-WIDTH 12-25): the LEF table width of the layer.  80 nm is in no WIDTHTABLE, and it is a wide shape: two
# pins 48 nm apart break the 72 nm rule (kv3_pv v3e / v5e / v6ne).  Same centre, so parents land on the same track;
# VIA67 and VIA78 have M7 metal exactly 32 nm wide.  M8 / M9 have no table and stay as they were.
PIN_DRAWN_W_UM={"M5":.024,"M7":.032}


def pin_size(layer):
    """-pin_size words of one scalar landing pin"""
    return f"{PIN_DRAWN_W_UM.get(layer,PIN_W_UM):.4f} {PIN_H_UM:.4f}"


def _pg_tracks(P):
    L=getattr(P,"layers",{}) or {}
    return {ln:(v["pitch_um"],v["offset_um"]) for ln,v in L.items() if v.get("pitch_um")} or None


def _pg_interior(t,xy):
    w,h=t["outline_um"];m=4.32   # gen_phys.CORE_MARGIN_UM: the partition M5/M6 stripes stop at the core
    return m<xy[0]<w-m and m<xy[1]<h-m


# COORD 11-14 condition: signed types keep their sites (pg_pin_rule_signed.json, from the signed INDEX.tsv); a plan can
# force the rule on one type with partition_types.<t>.pg_pin_rule = true (or off with false).
_SIGNED=None


def _signed_elements():
    global _SIGNED
    if _SIGNED is None:
        import json
        from pathlib import Path
        f=Path(__file__).with_name("pg_pin_rule_signed.json")
        _SIGNED=[e["element"] for e in json.loads(f.read_text())["elements"]] if f.is_file() else []
    return _SIGNED


def pg_rule_applies(P,t):
    if "pg_pin_rule" in t:return bool(t["pg_pin_rule"])
    if t.get("hard"):return False
    tn=next((k for k,v in getattr(P,"types",{}).items() if v is t),None)
    if tn is None:return True
    return not any(e==tn or e.startswith(tn+"__") for e in _signed_elements())


# M7 stripe phase of the plan (pair centre 4.32 + 8.64 k, OT_PG_DIE_PHASE=1).  The off-phase kit M7 (0 + 8.64 k, today's
# pdngen offset bug) is fixed in the generator, not by moving pins: checking it here would move pins that sit on the
# plan's PG-free tracks (hd_tile cland_tstart_in, hd_st_turn rst_start_raw_5/7) for a stripe the fix removes.
PLAN_PG_PHASES={"M7":(4.32,)}


def pg_pin_ok(P,t,layer,xy):
    """True unless an interior pin of an unsigned soft type breaks the PG access rule (pg_access.pin_ok)."""
    import pg_access as PA
    if layer not in PA.STRIPES or not _pg_interior(t,xy) or not pg_rule_applies(P,t):return True
    tr=_pg_tracks(P);tr=dict(PA.TRACKS,**(tr or {}))
    along=PIN_H_UM if not PA.HORIZ[layer] else PIN_W_UM
    return PA.own_track(layer,xy[0],xy[1],PLAN_PG_PHASES) and PA.down_access(layer,xy[0],xy[1],along,tr,PLAN_PG_PHASES)


def pg_bad_pins(P,t):
    """[pin names] of t whose plan site breaks the PG access rule."""
    pins=t.get("clock",{}).get("landing_contract",{}).get("pins",[])
    return [p["name"] for p in pins if p.get("layer") and p.get("xy_um")
            and not _pin_pg_ok(P,t,p)]


def _pin_pg_ok(P,t,p,site=None,tn=None):
    """Preserve the plan guard and check forwarded inputs on the layer the kit uses."""
    planned=on_track(P,p["layer"],*(p["xy_um"] if site is None else site))
    if not pg_pin_ok(P,t,p["layer"],planned):return False
    layer,xy,_,_=_placed_pin(P,t,p,site,tn)
    return (layer==p["layer"] and xy==planned) or pg_pin_ok(P,t,layer,xy)


def _placed_pin(P,t,p,site=None,tn=None):
    """Return the layer, centre and dimensions io.tcl uses, including forwarded clock inputs.  tn names the type when t is a
    working copy (separate_pins) that is not a value of P.types."""
    edge=next((e for e in t.get("clock",{}).get("edge_clocks",[]) if e["port"]==p["name"]),None)
    if edge is not None and getattr(P,"layer_budget",None):
        import gen_phys as GP
        tn_=next((n for n,v in P.types.items() if v is t),None) or tn     # the type's own reservation (plan clock.tap_reserve_snap)
        if tn_ is None and t.get("clock",{}).get("tap_reserve_snap"):raise ValueError("landing pin of an opted-in type (clock.tap_reserve_snap) passed as a copy: its type name is unknown, the reservation would be dropped")
        x,y=GP._snap_tap(P,*(edge["tap_um"] if site is None else site),tn=tn_)
        layer=P.layer_budget["partition_signal_max"]
        width=GP.LAYER_W.get(layer,.04)
    else:
        layer=p["layer"]
        x,y=on_track(P,layer,*(p["xy_um"] if site is None else site))
        width=PIN_W_UM
    # io.tcl prints both coordinates and sizes to four decimal places.
    x,y,height=round(x,4),round(y,4),round(_pin_h(t,p["name"]),4)
    return layer,(x,y),width,height


def _pin_inside(P,t,p,site=None,tn=None):
    _,(x,y),width,height=_placed_pin(P,t,p,site,tn)
    w,h=t["outline_um"]
    return min(x-width/2,w-x-width/2,y-height/2,h-y-height/2)>=-1e-8


def overlapping_pins(P,t):
    """[pin names] that must leave their site, in keep order: clock inputs, clocks, then name order keep theirs;
    exclude out-of-bounds soft pins first, then (PG-AWARE-1) every interior pin whose site has no PG-legal via path."""
    edge={e["port"] for e in t.get("clock",{}).get("edge_clocks",[])}
    fixed=set(t.get("clock",{}).get("view_fixed_pins") or [])     # VIEW-FIXED: a counted block's pins keep their sites (first)
    pins=t.get("clock",{}).get("landing_contract",{}).get("pins",[])
    kept,out=[],[]
    for p in sorted(pins,key=lambda p:(p["name"] not in fixed,p["name"] not in edge,p.get("kind")!="clock",p["name"])):
        if not p.get("layer") or not p.get("xy_um"):continue    # check() reports an incomplete pin
        layer,xy,_,_=_placed_pin(P,t,p)
        if not t.get("hard") and not _pin_inside(P,t,p):
            out.append(p["name"])
            continue
        h=_pin_h(t,p["name"],pin_tall(P,t))
        if any(l==layer and _pins_touch(xy,q,h,hq,pin_tall(P,t)) for l,q,hq in kept):out.append(p["name"])
        else:kept.append((layer,xy,h))
    return out+[n for n in pg_bad_pins(P,t) if n not in out]


def separate_pins(P,tn):
    """A copy of type tn with overlapping or out-of-bounds landing pins re-sited, or None when it has none (input untouched).  Each pin
    of overlapping_pins slides along its nearest face in SEPARATE_STEP_UM steps to the nearest legal track clear of the
    type's other landing pins (clock taps and reset outs need the sink bins, too heavy for every plan load:
    test_landing_pin_sites checks them on the plan).  A moved clock input takes its edge_clocks tap with it.
    Deterministic, so every tool that loads the plan (io.tcl, pin records, the freeze, routes, die checks) sees the same sites."""
    import copy
    import gen_phys as GP
    t=P.types[tn];move=overlapping_pins(P,t)
    fixed=set(t.get("clock",{}).get("view_fixed_pins") or [])
    if fixed:
        pgb=set(pg_bad_pins(P,t))
        stuck=[n for n in move if n in fixed and n not in pgb]
        bad=[]
        for n in stuck:
            # two VIEW-FIXED pins are judged by their REAL view boxes (pin_gap_rules: M7 32 nm in x, 40 nm in y), not by the nominal
            # pin height: a trimmed pin passes, a defective pair is refused by name; a named pair waiver is for TRIAL kits only
            bx=t["clock"].get("view_fixed_boxes") or {}
            if n not in bx:bad.append((n,"no view box"));continue
            import pin_gap_rules as PGR
            waived={tuple(sorted(w)) for w in t["clock"].get("view_fixed_waived_pairs") or []}
            for m in sorted(fixed-{n}):
                if m not in bx or bx[m][0]!=bx[n][0]:continue
                a=[round(v*1000) for v in bx[n][1:]];b=[round(v*1000) for v in bx[m][1:]]
                gap,kind,need=PGR.pair_gap_nm(a,b,bx[n][0])
                if gap<need and tuple(sorted((n,m))) not in waived:bad.append((n,f"{m}: gap {gap:g} nm {kind} < {need} nm"))
        if bad:
            raise ValueError(f"{tn}: counted-view pins violate the gap rule (real view boxes), a routed block's pin cannot move; repair the "
                             f"block or waive the pair by name for a TRIAL kit: {bad}")
        move=[n for n in move if n not in fixed]
    if not move:return None
    t=dict(t);t["clock"]=dict(t["clock"]);lc=t["clock"]["landing_contract"]=dict(t["clock"]["landing_contract"])
    lc["pins"]=copy.deepcopy(lc["pins"])
    if "edge_clocks" in t["clock"]:t["clock"]["edge_clocks"]=copy.deepcopy(t["clock"]["edge_clocks"])
    edge={e["port"]:e for e in t["clock"].get("edge_clocks",[])}
    pins={p["name"]:p for p in lc["pins"]}
    w,h=t["outline_um"]
    outside={name for name in move if not _pin_inside(P,t,pins[name],tn=tn)}
    tall=pin_tall(P,t) or bool(outside)
    taken=[]
    for p in lc["pins"]:
        if not p.get("layer") or not p.get("xy_um") or p["name"] in move:continue
        layer,xy,_,_=_placed_pin(P,t,p,tn=tn)
        taken.append((layer,xy,_pin_h(t,p["name"],tall)))
    for name in move:
        layer,(x0,y0),_,_=_placed_pin(P,t,pins[name],tn=tn)
        along_x=min(y0,h-y0)<=min(x0,w-x0)    # nearest face S/N: slide in x; E/W: slide in y
        declared=pins[name]["layer"]
        planned=on_track(P,declared,*pins[name]["xy_um"])
        blocked=not pg_pin_ok(P,t,declared,planned)
        if blocked or not pg_pin_ok(P,t,layer,(x0,y0)):
            # PG-AWARE-1: slide along the pin's own layer (a vertical pin moves in y onto legal tracks of the layer
            # below); 2.16 = half the M5/M6 pair pitch, never a multiple of 4.32 (FABLE-HARD-QCHEAD dead end)
            along_x=bool(P.layers.get(declared if blocked else layer,{}).get("dir")=="H") if getattr(P,"layers",None) else False
        sites=[]
        # T7: a scalar centre on the outline leaves half the metal outside. First try the same
        # track inset from the outline. A PG snap can leave the margin, so check the result too.
        margin=max(.432,_pin_h(t,name,tall)/2)
        xc=min(max(x0,.432),w-.432);yc=min(max(y0,margin),h-margin)

        def legal(q):
            if not (.432<=q[0]<=w-.432 and margin<=q[1]<=h-margin):return None
            q=GP._snap_tap(P,*q,pg_legal=not t.get("hard"),tn=tn)
            _,xy,_,_=_placed_pin(P,t,pins[name],q,tn)
            if not _pin_inside(P,t,pins[name],q,tn) or not _pin_pg_ok(P,t,pins[name],q,tn):return None
            if any(xy[0]+.04+GP.TAP_RESERVE_CLEAR_UM>r[0] and xy[0]-.04-GP.TAP_RESERVE_CLEAR_UM<r[2] and xy[1]+.216+GP.TAP_RESERVE_CLEAR_UM>r[1] and xy[1]-.216-GP.TAP_RESERVE_CLEAR_UM<r[3] for r in (GP.tap_reserve_rects(P,tn) or [])):return None
            if all(l!=layer or _site_clear(xy,b,_pin_h(t,name,tall),hb)
                   for l,b,hb in taken):return q
            return None

        if name in outside:
            q=legal((xc,yc))
            if q:sites.append(q)
        # DIE-QC-68: try both faces for a corner pin inside the edge margin.
        for ax in (along_x,not along_x):
            if sites:break
            for n in range(1,200):
                for sgn in (1,-1):
                    q=legal((xc+sgn*n*SEPARATE_STEP_UM,yc) if ax else (xc,yc+sgn*n*SEPARATE_STEP_UM))
                    if q:sites.append(q)
                if sites:break
        if not sites:
            # A full band stops that one type at its GRT, never every consumer of the plan: the site stays as planned.
            print(f"LANDING_PIN_SITE_FULL {tn}.{name}: no free site near {x0:g},{y0:g}, site kept",file=sys.stderr)
            taken.append((layer,(x0,y0),_pin_h(t,name,tall)));continue
        _,xy,_,_=_placed_pin(P,t,pins[name],sites[0],tn)
        q=list(xy);pins[name]["xy_um"]=q
        taken.append((layer,xy,_pin_h(t,name,tall)))
        if name in edge:edge[name]["tap_um"]=q
    return t


def io_tcl(P,tn):
    t=P.types[tn];c=t.get("clock",{}).get("landing_contract",{})
    input_clocks={e["port"] for e in t.get("clock",{}).get("edge_clocks",[])}
    out=[]
    for p in c.get("pins",[]):
        if "outline_um" in t and not _pin_inside(P,t,p):
            raise ValueError(f"{tn}.{p['name']}: placed pin rectangle outside type outline")
        if p["name"] in input_clocks:continue # existing edge_clock_pins handles these
        x,y=on_track(P,p["layer"],*p["xy_um"])
        out.append(f"place_pin -pin_name {{{p['name']}}} -layer {p['layer']} -location {{{x:.4f} {y:.4f}}} "
                   f"-pin_size {{{pin_size(p['layer'])}}} ;# real scalar landing infrastructure pin")
    return "\n".join(out)+("\n" if out else "")


def data_output_selectors(P,tn):
    """Actual non-clock output ports, including landed status/start wires.

    Explicit collections work in OpenSTA; Synopsys collection operators do not.
    """
    import gen_phys
    import gen_rtl
    t=P.types[tn]
    out=[gen_rtl.sv_id(b['name'])+'[*]' for b in t.get('buses',[]) if b['dir']=='out']
    out += [gen_rtl.sv_id(sl['name']+'_o')+'[*]' for sl in t.get('ft_slots',[])]
    out += [p['name']+('[*]' if int(p.get('width',1))>1 else '') for p in t.get('pads',[])
            if p.get('dir')=='out' and not p.get('clock',False)]
    out += [name for name,_x,_y in gen_phys.reset_out_pins(P,tn)]
    out += [p['name'] for p in t.get('clock',{}).get('landing_contract',{}).get('pins',[])
            if p['dir']=='out' and p['kind']!='clock']
    return list(dict.fromkeys(out))


def sdc(P,tn,text):
    c=P.types[tn].get("clock",{}).get("landing_contract",{})
    if not c:return text
    exports=[p for p in c["pins"] if p["kind"]=="clock" and p["dir"]=="out"]
    if exports:
        selectors=" ".join(data_output_selectors(P,tn))
        text=text.replace("[all_outputs]","$cland_data_outputs")
        text=f"set cland_data_outputs [get_ports {{{selectors}}}]\n"+text
        for p in exports:
            text+=f"create_generated_clock -name {p['name']} -master_clock clk -source [get_ports {p['source_clock_port']}] -divide_by 1 [get_ports {p['name']}]\n"
    # Same existing meso ring phase-window law, at exactly833ps. No clock
    # groups, false paths or clock relaxation. Physical clock/export/RC gates
    # still qualify the actual ring; these are its timing constraints.
    # COORD 10-31 (OWNER 12.24c follow-up): full half-period window; OT_MARGIN_POLICY=legacy keeps T/2-60 (A/B),
    # same law as sdc_lint.landing_window_setup_ps()
    import os
    window=float(P.die["period_ps"])/2-(60.0 if os.environ.get("OT_MARGIN_POLICY","nominal").strip().lower()=="legacy" else 0.0)
    for p in c["pins"]:
        if p["kind"]!="clock" or p["dir"]!="in":continue
        n=p["name"]
        for a,b in ((n,"clk"),("clk",n)):
            text+=f"set_max_delay -ignore_clock_latency {window:.4f} -from [get_clocks {a}] -to [get_clocks {b}]\n"
            text+=f"set_min_delay -ignore_clock_latency 0 -from [get_clocks {a}] -to [get_clocks {b}]\n"
    return text+ring_input_sdc(P,tn)


RING_INPUTS_TAG="# OT_FWD_RING_INPUTS"
RING_MIN_TAG="# OT_FWD_RING_MIN"     # opt-in clock.ring_hold: the ring input -min the gate / sign-off overlays re-apply


def ring_input_ports(P,tn):
    """[(forwarded clock, [input port selectors])]: the inputs a landing ring writes on its forwarded clock.

    clock_landings.py emits u_cland_<b> with .fclk(fclk_in_<b>) and .d(<b>) (dataflow form: .d({cland_dn_fault_<b>,
    cland_dn_ready_<b>, <b>})), so these ports are captured by fclk_in_<b>, never by the local clk.  A band whose
    bus is not an input port of the type fails closed.  Empty when the type has no forwarded input ring."""
    import gen_rtl
    t=P.types[tn];c=t.get("clock",{}).get("landing_contract",{})
    pins={p["name"]:p for p in c.get("pins",[])}
    widths={gen_rtl.sv_id(b["name"]):int(b.get("width",1)) for b in t.get("buses",[]) if b["dir"]=="in"}
    widths.update({gen_rtl.sv_id(sl["name"]+"_i"):2 for sl in t.get("ft_slots",[])})   # ft slots are vectors
    import clock_landings as CL
    out=[]
    for b in sorted(c.get("bands",{})):
        ck=f"fclk_in_{b}"
        if pins.get(ck,{}).get("kind")!="clock" or pins[ck].get("dir")!="in":continue
        if b not in widths:raise ValueError(f"{tn}: landing band {b} has forwarded clock {ck} but no input port {b}")
        sel=[b+("[*]" if widths[b]>1 else "")]
        sel+=[n for n in (f"cland_dn_ready_{b}",f"cland_dn_fault_{b}") if pins.get(n,{}).get("dir")=="in"]
        # HEAD-RINGHOLD-2: a count-aligned writer captures its start t_rst_n = cland_fstart_in_<b> (launched by the
        # sender relay on the clk that fclk_out forwards, ot_dp_clk_landing_ca "synchronous to fclk") on wclk, so it is
        # timed against fclk_in_<b> like cland_dn_ready/fault: at the T/2 capture for a falling-edge writer (l48f
        # hd_turn_a CTS: -337.87 when left on vclk) and (DIE-HEAD-55, l48z hd_spn_eshim_rx sign-off TT -254.67 on vclk)
        # at the full-cycle capture for a rise writer -- the same source-synchronous launch on both edges.
        if pins.get(f"cland_fstart_in_{b}",{}).get("dir")=="in":sel.append(f"cland_fstart_in_{b}")
        out.append((ck,sel))
    return out+monitor_input_ports(P,tn,pins)


def monitor_input_ports(P,tn,pins=None):
    """QC-SEAMS 12-05: [(fclk_in_cland_dn_<i>, [cland_dn_ready_<i>, cland_dn_fault_<i>])] of the seam status monitor rings
    of tn, only under the plan opt-in clock.ring_hold.monitor_write_edge (clock_landings.ring_monitor_edge); else []."""
    import clock_landings as CL
    if CL.ring_monitor_edge({"clock":P.clock},tn) is None:return []
    if pins is None:pins={p["name"]:p for p in P.types[tn].get("clock",{}).get("landing_contract",{}).get("pins",[])}
    out=[]
    for ck,p in sorted(pins.items()):
        m=re.fullmatch(r"fclk_in_cland_dn_(\d+)",ck)
        if not m or p.get("kind")!="clock" or p.get("dir")!="in":continue
        sel=[f"cland_dn_{k}_{m[1]}" for k in ("ready","fault")]
        missing=[n for n in sel if pins.get(n,{}).get("dir")!="in"]
        if missing:raise ValueError(f"{tn}: monitor ring clock {ck} without input pins {missing}")
        out.append((ck,sel))
    return out


def ring_fall_clocks(P,tn):
    """S81-RINGHOLD-4 (a): forwarded ring clocks of tn that write on the falling fclk edge, i.e. every ring of tn when
    the plan sets clock.ring_hold.write_edge "fall" (and tn is in the optional write_fall_types): clock_landings adds
    WNEG=1 to the plain ot_dp_clk_landing rings and (HEAD-RINGHOLD-1) WFALL=1 to the count-aligned ones."""
    import clock_landings as CL
    mon={ck for ck,_sel in monitor_input_ports(P,tn)}
    data={ck for ck,_sel in ring_input_ports(P,tn)}-mon if CL.ring_write_fall({"clock":P.clock},tn) else set()
    return data|(mon if CL.ring_monitor_edge({"clock":P.clock},tn)=="fall" else set())


def ring_sender_ps(P,tn):
    """KV-PLAN-2 RINGHOLD-TYPES (COORD 11-10): the ring input sender min (ps) of receiver type tn under plan
    clock.ring_hold: sender_ps_types[tn] (a split copy "<base>__<suffix>" matches its base) when listed, else the
    die-wide sender_ps.  None when the plan has no ring_hold.  A per-type value is a measured sender guarantee for
    that receiver's ring senders; the real seam stays a parent obligation (io_hold NEEDS_PARENT)."""
    rh=P.clock.get("ring_hold")
    if rh is None:return None
    per=rh.get("sender_ps_types") or {}
    v=per.get(tn,per.get(tn.split("__")[0]))
    return float(rh["sender_ps"] if v is None else v)


def ring_input_sdc(P,tn):
    """DIE-HEAD-36 (COORD 10-29 21:11 ruling (3)): source-synchronous ring inputs are timed against the forwarded
    write clock that captures them, not the local virtual IO clock vclk.  The sender's fclk_out leaves from its clk
    leaf net beside the launching flops, so the sender insertion cancels; the same IO budget values (max: ft hop /
    IO budget + tap-window shift; min: the plan's seam-hold input min) are re-referenced to fclk_in_<b>.  OpenSTA
    replaces a port's input delays when set_input_delay names another clock without -add_delay, so these lines must
    come last.  The die STA prices the crossing itself (die_sta_related ca_ring writer clock)."""
    rows=ring_input_ports(P,tn)
    if not rows:return ""
    import gen_phys as G
    import gen_rtl
    per=G.t_lib(P.die["period_ps"])
    ft={gen_rtl.sv_id(sl["name"]+"_i") for sl in P.types[tn].get("ft_slots",[])}
    A=G.input_hold_min(P,tn)
    dd=G.die_sta_hold_demand(P,tn) or {}
    rh=P.clock.get("ring_hold")   # opt-in measured sender data-vs-fclk min at the sender port (S81-RINGHOLD-3)
    fall=ring_fall_clocks(P,tn)
    out=[]
    for ck,sel in rows:
        if any(s.split("[")[0] in (dd.get("inputs") or {}) for s in sel):
            raise ValueError(f"{tn}: forwarded ring input with die_sta per-bit hold demand (unsupported, fail closed)")
        if rh is not None and not out:out.append(f"{RING_MIN_TAG} {G.t_lib(ring_sender_ps(P,tn)):.4f}")
        out.append(f"{RING_INPUTS_TAG} {ck} {' '.join(sel)}")
        for s in sel:
            bus=s.split("[")[0]
            # no tap-window shift: the ring write clock carries no window (gen_phys.tap_window_ports, S81-RINGHOLD-3)
            mx=(1-G.ft_hop_in_share(P))*per if bus in ft else G.IO_BUDGET*per
            # DIE-QC-67/STM: ft-hop budget + falling writer = no eye (max + min spread above T/2 capture).  Opt-in sender
            # max on ft rings of fall types; rise types, non-ft rings and plans without the key are unchanged.
            if bus in ft and ck in fall and rh is not None and rh.get("ft_ring_max_ps") is not None:
                mx=float(rh["ft_ring_max_ps"])
            if bus in ft:mx=G._ft_in_max_ps(P,mx,port=bus,tn=tn)   # CBC registered-sender hop budget (245 ps at the 300-um cap; plan budgets.ft_in_budget_ps per port)
            # DH56-IOHP 11-03: NO T/2 shift for a falling-edge writer.  The sender launches on the forwarded RISE and
            # STA already captures at the fall T/2 later, so the max stays the IO budget (real internal budget T/2 -
            # budget).  The old 'mx -= T/2' restored full-cycle slack: HEAD hd_turn_a kit fstart -max -249.9 passed
            # locally while the real parent (tile_p tW0o10 -> turn_a) measured TT -55.8 (kit at +166.6: ~-50).
            mn=A[bus]["in_min_ps"] if bus in A else G.hold_in_min_ps(P, tn)
            if rh is not None:mn=ring_sender_ps(P,tn)   # measured sender guarantee (die-wide or per receiver type)
            out.append(f"set_input_delay -max {mx:.4f} -clock {ck} [get_ports {{{s}}}]")
            out.append(f"set_input_delay -min {G.t_lib(mn):.4f} -clock {ck} [get_ports {{{s}}}]")
    return ("# source-synchronous ring inputs (COORD 10-29 21:11): timed against their forwarded write clock, "
            "not vclk (landing_contract.ring_input_sdc)\n"+"\n".join(out)+"\n")


_VEC1=re.compile(r"^\s*(?:input|output|inout)\s+(?:wire\s+|logic\s+)?\[0:0\]\s+(\w+)",re.M)


def bit0_ports(wrapper_text):
    """Ports a kit wrapper declares as a one-bit VECTOR [0:0] (bind.py kit-rtl bound-only pins, e.g. kv3_sys_SD
    fclk_out_o_serdes_W_rx_flit): OpenROAD names their BTerm "<port>[0]", not "<port>" (KV-022 CTS 'clock landing
    export endpoint missing').  Scalar ports are not listed, so their findBTerm text stays byte-identical."""
    return frozenset(_VEC1.findall(wrapper_text))


def _bterm(n,bit0):
    return f"{n}[0]" if n in bit0 else n


def export_tcl(P,tn,bit0=frozenset()):
    """Attach a forwarded output to its declared real tap BEFORE CTS.

    The receiver builds the same local clock-latency contract under this
    forwarded root; data source and receiver write trees are measured in the
    physical gate. No fictional wire latency is added to STA.
    """
    pins=P.types[tn].get("clock",{}).get("landing_contract",{}).get("pins",[])
    if export_form(P,tn)=="fwd_buffer":return export_tcl_fwd(P,tn,bit0)
    out=["set cland_block [ord::get_db_block]"]
    for p in pins:
        if p["kind"]!="clock" or p["dir"]!="out":continue
        out += [f"set cland_dst [$cland_block findBTerm {{{_bterm(p['name'],bit0)}}}]",
                f"set cland_src [$cland_block findBTerm {{{_bterm(p['source_clock_port'],bit0)}}}]",
                'if {$cland_dst eq "NULL" || $cland_src eq "NULL"} { error "clock landing export endpoint missing" }',
                "set cland_net [$cland_src getNet]",
                'if {$cland_net eq "NULL"} { error "clock landing source tap has no physical net" }',
                "$cland_dst disconnect", "$cland_dst connect $cland_net", "$cland_net setSigType CLOCK",
                f"puts {{OT_CLAND_EXPORT {p['name']} <- {p['source_clock_port']}}}"]
    return "\n".join(out)+"\n"


FWD_BUFFER_MASTER="BUFx24_ASAP7_75t_R"
# KV-HUB-LEG405 11-26: optional per-pin export relays.  A forwarded-clock output pin whose source tap is farther than the
# 405 um reach from its face pin declares pin["export_relay_xy_um"] = [[x,y],...] (local um, source -> pin order); the fwd
# export then is  tap -> BUFx24 (at the tap) -> BUFx6f relay -> ... -> port, every leg <= 405 um (check_export_relays), the
# same one-input buffer chain repair_timing would otherwise insert on the long wire (prior native: BUFx6f wire buffers).
# Absent key = unchanged kits.  The relays never leave the source clock (no register, no second clock root).
FWD_RELAY_MASTER="BUFx6f_ASAP7_75t_R"


def export_form(P,tn):
    """clock.landing_export_form: "fwd_buffer" (DEFAULT since AUTOBUILD-PIPE-3 10-31, FLOW-GEN-2 CTS-0114 form) or
    "tie" (explicit legacy: the forwarded output BTerm joins the source tap net).

    Why the default moved: kit sdc() always declares a divide_by 1 generated clock on every exported port, and with
    the port tied onto the source tap net TritonCTS stops with CTS-0114 "overlaps a previous clock" on EVERY such kit
    (DIE-HEAD-14 hd_tile, DIE-KV-49 kv3_sys_SD, and all 3 S81 station wave kits that reached CTS 10-31: t23,
    t30__clcedefe91, t24__cleece78ec). 187/188 S81 plan types with a forwarded clock output did not set the opt-in, so
    the automatic wave could not reach route. A plan that really wants the tie text sets "tie" explicitly."""
    form=P.types[tn].get("clock",{}).get("landing_export_form","fwd_buffer")
    if form not in ("tie","fwd_buffer"):raise ValueError(f"{tn}: clock.landing_export_form {form!r}")
    return form


def _relay_firm_snap_tcl():
    """C-LEG405-FIRM (opt-in pin["export_relay_status"] = "FIRM"): seat the relay on the row / site grid (lower-left snapped
    to the site width and row pitch, row orientation) so DPL, which never moves a FIRM cell, keeps the plan site.  The plan sites
    are cell CENTRES: an even-CPP relay (BUFx6f, 6 CPP) then sits half a site off the grid and legalisation moved it 27 nm."""
    return ["set cland_site [[lindex [$cland_block getRows] 0] getSite]",
            "set cland_sw [$cland_site getWidth]; set cland_sh [$cland_site getHeight]",
            "set cland_rx [expr {[$cland_ca xMin] + int(round(double($cland_rx - [$cland_ca xMin]) / $cland_sw)) * $cland_sw}]",
            "set cland_ry [expr {[$cland_ca yMin] + int(round(double($cland_ry - [$cland_ca yMin]) / $cland_sh)) * $cland_sh}]",
            "set cland_rx [expr {min(max($cland_rx, [$cland_ca xMin]), [$cland_ca xMax] - [$cland_rm getWidth])}]",
            "set cland_ry [expr {min(max($cland_ry, [$cland_ca yMin]), [$cland_ca yMax] - [$cland_rm getHeight])}]",
            "foreach cland_row [$cland_block getRows] { set cland_rb [$cland_row getBBox]; if {[$cland_rb yMin] == $cland_ry} { $cland_ri setOrient [$cland_row getOrient]; break } }"]


def _relay_chain_tcl(n,rel,firm=False):
    """Tcl lines that hang BUFx6f relays (sites in um, clamped into the core like the export buffer) between the export
    buffer net $cland_fn and the port, one net per segment; leaves $cland_dst connected to the last segment."""
    out=["set cland_prev $cland_fn"]
    for j,(x,y) in enumerate(rel):
        rn,rnet=f"cland_rly_{n}_{j}",f"cland_rly_net_{n}_{j}"
        out+=[f"set cland_ri [odb::dbInst_create $cland_block $cland_rm {{{rn}}}]",
              f"set cland_rx [expr {{min(max(int(round({x!r} * $cland_dbu)) - [$cland_rm getWidth] / 2, [$cland_ca xMin]), [$cland_ca xMax] - [$cland_rm getWidth])}}]",
              f"set cland_ry [expr {{min(max(int(round({y!r} * $cland_dbu)) - [$cland_rm getHeight] / 2, [$cland_ca yMin]), [$cland_ca yMax] - [$cland_rm getHeight])}}]",
              *(_relay_firm_snap_tcl() if firm else []),
              "$cland_ri setLocation $cland_rx $cland_ry; $cland_ri setPlacementStatus "+("FIRM" if firm else "PLACED"),
              "[$cland_ri findITerm A] connect $cland_prev",
              f"set cland_rnet [odb::dbNet_create $cland_block {{{rnet}}}]",
              "[$cland_ri findITerm Y] connect $cland_rnet", "$cland_rnet setSigType CLOCK",
              "set cland_prev $cland_rnet"]
    out.append("$cland_dst connect $cland_prev")
    return out


def check_export_relays(P):
    """KV-HUB-LEG405: every pin that declares export_relay_xy_um: kind clock/out, finite sites inside the type outline, and
    the Manhattan legs tap -> relay0 -> ... -> pin all <= 405 um (limit pin.max_hop_um, never above 405).  Pins without
    the key are not checked (default plans unchanged)."""
    errors=[];legs=[]
    for tn,t in P.types.items():
        ck=t.get("clock",{});c=ck.get("landing_contract",{});w,h=t["outline_um"]
        taps=None
        for p in c.get("pins",[]):
            rel=p.get("export_relay_xy_um")
            if rel is None:continue
            nm=f"{tn}.{p.get('name')}"
            if p.get("kind")!="clock" or p.get("dir")!="out":errors.append(f"{nm}: export_relay_xy_um on a non forwarded-clock output");continue
            if not isinstance(rel,list) or not rel or any(not isinstance(r,list) or len(r)!=2 or not all(
                    isinstance(v,(int,float)) and math.isfinite(v) for v in r) for r in rel):
                errors.append(f"{nm}: export_relay_xy_um needs a non-empty list of finite [x,y]");continue
            if p.get("export_relay_status") not in (None,"PLACED","FIRM"):
                errors.append(f"{nm}: export_relay_status {p.get('export_relay_status')!r} (PLACED | FIRM)");continue
            if any(not(0<=r[0]<=w and 0<=r[1]<=h) for r in rel):
                errors.append(f"{nm}: export relay outside the type outline");continue
            if taps is None:
                import schema as _S
                taps={a:(b_,c_) for a,b_,c_ in _S.tap_grid(P,tn)}
                for a,b_,c_,*_ in _S.core_taps(P,tn):taps.setdefault(a,(b_,c_))
            src=taps.get(p.get("source_clock_tap") or p.get("source_clock_port"))
            if src is None:errors.append(f"{nm}: source tap has no planned site");continue
            pts=[tuple(src)]+[tuple(float(v) for v in r) for r in rel]+[tuple(p["xy_um"])]
            lim=min(405.0,float(p.get("max_hop_um",405)))
            for a,b in zip(pts,pts[1:]):
                d=abs(a[0]-b[0])+abs(a[1]-b[1]);legs.append((nm,round(d,3)))
                if d>lim+1e-6:errors.append(f"{nm}: export relay leg {d:.3f}um exceeds {lim:g}")
    return dict(errors=errors,legs=legs)


def export_tcl_fwd(P,tn,bit0=frozenset()):
    """FLOW-GEN-2 CTS-0114 (clock.landing_export_form = "fwd_buffer", the default; see export_form).

    The legacy form ties the forwarded output BTerm onto the source tap net. TritonCTS then sees the port's divide_by 1
    generated clock on the clk root net (CTS-0114 "overlaps a previous clock"), and the root net stretches to the far
    export pin: repair buffers it as a wire and tree roots / sinks along it (DIE-HEAD-15: 8 reset relay flops at
    290 ps, DIE-HEAD-17: the eB core branch root) end up outside the balanced tree. Here the output gets its OWN net,
    driven by one buffer placed at the source tap (clamped into the core; CTS DPL legalises it). Its input is a
    non-register load of the source net, which TritonCTS keeps at the root, so the source net stays local. The
    synthesized forward driver (assign fclk_out = clk -> BUF, ORFS output buffer) that drives nothing after the move is
    removed; a non-buffer driver fails closed. The SDC generated clock on the port is unchanged. The exported
    net and its buffer instance have distinct names so SPEF numeric internal nodes resolve on the net.

    FWDCLK-1 11-04: TritonCTS keys the sinks of a clock net by location (HTreeBuilder mapLocationToSink_) after it has
    disconnected every input on the net, so of several buffers at ONE location only the last is reconnected and the
    others keep .Y with no input: all exports on one source tap but one were dead.  The 2nd+ export of a source tap
    therefore sits k rows from the first, toward the core centre (stateless, so k distinct rows = k distinct sink
    locations by construction; DPL legalises as before). A tap with one export keeps its original location."""
    pins=P.types[tn].get("clock",{}).get("landing_contract",{}).get("pins",[])
    on_tap={}
    out=["set cland_block [ord::get_db_block]",
         "proc ot_cland_drop_orphan {net} {",
         "  while {$net ne \"NULL\" && ![llength [$net getBTerms]]} {",
         "    set loads 0; set drv {}",
         "    foreach it [$net getITerms] { if {[$it isOutputSignal]} {lappend drv $it} elseif {[$it isInputSignal]} {incr loads} }",
         "    if {$loads || [llength $drv] != 1} return",
         "    set inst [[lindex $drv 0] getInst]",
         "    if {![string match \"BUF*\" [[$inst getMaster] getName]]} { error \"OT_CLAND_EXPORT forwarded driver [$inst getName] is not a buffer\" }",
         "    set up \"NULL\"; foreach it [$inst getITerms] { if {[$it isInputSignal]} {set up [$it getNet]} }",
         "    puts \"OT_CLAND_EXPORT drop orphan forward driver [$inst getName] ([[$inst getMaster] getName])\"",
         "    odb::dbInst_destroy $inst; odb::dbNet_destroy $net",
         "    set net $up",
         "  }",
         "}",
         f"set cland_m [[ord::get_db] findMaster {{{FWD_BUFFER_MASTER}}}]",
         'if {$cland_m eq "NULL"} { error "OT_CLAND_EXPORT forward buffer master missing" }',
         "set cland_ca [$cland_block getCoreArea]"]
    # PLACE may already have materialized these exports before pre-CTS reloads
    # the checkpoint. Reuse only the exact dedicated one-buffer topology.
    out[1:1] = r"""proc ot_cland_existing {inst master src dst net_name} {
  set n [$inst getName]
  if {[[$inst getMaster] getName] ne [$master getName]} {error "OT_CLAND_EXPORT $n existing master mismatch"}
  set a [$inst findITerm A]; set y [$inst findITerm Y]
  if {$a eq "NULL" || $y eq "NULL" || ![$a isInputSignal] || ![$y isOutputSignal]} {error "OT_CLAND_EXPORT $n existing pin shape mismatch"}
  set yn [$y getNet]
  if {[$a getNet] ne $src || $yn eq "NULL" || [$dst getNet] ne $yn} {error "OT_CLAND_EXPORT $n existing connectivity mismatch"}
  if {[$yn getName] ni [list $n $net_name] || [$src getSigType] ne "CLOCK" || [$yn getSigType] ne "CLOCK"} {error "OT_CLAND_EXPORT $n existing net shape mismatch"}
  set ports [$yn getBTerms]; set terms [$yn getITerms]
  if {[llength $ports] != 1 || [[lindex $ports 0] getName] ne [$dst getName]} {error "OT_CLAND_EXPORT $n existing export sharing mismatch"}
  if {[llength $terms] != 1 || [[[lindex $terms 0] getInst] getName] ne $n || [[[lindex $terms 0] getMTerm] getName] ne "Y"} {error "OT_CLAND_EXPORT $n existing export loads mismatch"}
  if {[$yn getName] eq $n} {
    $yn rename $net_name
    if {[$yn getName] ne $net_name} {error "OT_CLAND_EXPORT $n unable to rename the existing net"}
  }
}""".splitlines()
    relay_pins=[p for p in pins if p["kind"]=="clock" and p["dir"]=="out" and p.get("export_relay_xy_um")]
    if relay_pins:
        out+=["set cland_rm [[ord::get_db] findMaster {%s}]"%FWD_RELAY_MASTER,
              'if {$cland_rm eq "NULL"} { error "OT_CLAND_EXPORT relay buffer master missing" }',
              "set cland_dbu [$cland_block getDbUnitsPerMicron]",
              # existing exact one-buffer-per-site relay chain: buffer fw -> rly0 -> ... -> rlyN -> port, nothing else
              r"""proc ot_cland_existing_head {inst master src net_name} {
  set n [$inst getName]
  if {[[$inst getMaster] getName] ne [$master getName]} {error "OT_CLAND_EXPORT $n existing master mismatch"}
  set a [$inst findITerm A]; set y [$inst findITerm Y]
  if {$a eq "NULL" || $y eq "NULL" || ![$a isInputSignal] || ![$y isOutputSignal]} {error "OT_CLAND_EXPORT $n existing pin shape mismatch"}
  set yn [$y getNet]
  if {[$a getNet] ne $src || $yn eq "NULL"} {error "OT_CLAND_EXPORT $n existing connectivity mismatch"}
  if {[$yn getName] ni [list $n $net_name] || [$src getSigType] ne "CLOCK" || [$yn getSigType] ne "CLOCK"} {error "OT_CLAND_EXPORT $n existing net shape mismatch"}
  if {[$yn getName] eq $n} {
    $yn rename $net_name
    if {[$yn getName] ne $net_name} {error "OT_CLAND_EXPORT $n unable to rename the existing net"}
  }
}
proc ot_cland_existing_relay {inst master src dst net_name rnames rmaster} {
  ot_cland_existing_head $inst $master $src $net_name
  set prev $inst
  foreach rn $rnames {
    set r [[ord::get_db_block] findInst $rn]
    if {$r eq "NULL"} {error "OT_CLAND_EXPORT $rn relay missing on a reused export"}
    if {[[$r getMaster] getName] ne [$rmaster getName]} {error "OT_CLAND_EXPORT $rn existing relay master mismatch"}
    set a [$r findITerm A]; set y [$r findITerm Y]
    set py [[$prev findITerm Y] getNet]
    if {$a eq "NULL" || $y eq "NULL" || [$a getNet] ne $py} {error "OT_CLAND_EXPORT $rn existing relay input mismatch"}
    if {[llength [$py getITerms]] != 2 || [llength [$py getBTerms]]} {error "OT_CLAND_EXPORT $rn existing relay upstream sharing mismatch"}
    set prev $r
  }
  set yn [[$prev findITerm Y] getNet]
  set ports [$yn getBTerms]
  if {[$dst getNet] ne $yn || [llength $ports] != 1 || [llength [$yn getITerms]] != 1} {error "OT_CLAND_EXPORT [$prev getName] existing relay output mismatch"}
}"""]
    for p in pins:
        if p["kind"]!="clock" or p["dir"]!="out":continue
        n,s=p["name"],p["source_clock_port"];fw="cland_fwd_"+n
        fw_net = "cland_fwd_net_" + n
        k=on_tap.get(s,0);on_tap[s]=k+1
        rel=[tuple(float(v) for v in r) for r in p.get("export_relay_xy_um") or []]
        out += [f"set cland_dst [$cland_block findBTerm {{{_bterm(n,bit0)}}}]",
                f"set cland_src [$cland_block findBTerm {{{_bterm(s,bit0)}}}]",
                'if {$cland_dst eq "NULL" || $cland_src eq "NULL"} { error "clock landing export endpoint missing" }',
                "set cland_net [$cland_src getNet]",
                'if {$cland_net eq "NULL"} { error "clock landing source tap has no physical net" }',
                f"set cland_i [$cland_block findInst {{{fw}}}]",
                'if {$cland_i ne "NULL"} {',
                *([f'  ot_cland_existing_relay $cland_i $cland_m $cland_net $cland_dst {{{fw_net}}} {{{" ".join(f"cland_rly_{n}_{j}" for j in range(len(rel)))}}} $cland_rm'] if rel else
                  [f'  ot_cland_existing $cland_i $cland_m $cland_net $cland_dst {{{fw_net}}}']),
                f"  puts {{OT_CLAND_EXPORT_REUSE {n} <- {s} via {fw}}}",
                '} else {',
                "set cland_old [$cland_dst getNet]",
                "$cland_dst disconnect",
                'if {$cland_old ne "NULL" && $cland_old ne $cland_net} { ot_cland_drop_orphan $cland_old }',
                f"set cland_i [odb::dbInst_create $cland_block $cland_m {{{fw}}}]",
                "set cland_bb [$cland_src getBBox]",
                "set cland_x [expr {min(max(([$cland_bb xMin] + [$cland_bb xMax]) / 2, [$cland_ca xMin]), [$cland_ca xMax] - [$cland_m getWidth])}]",
                "set cland_y [expr {min(max(([$cland_bb yMin] + [$cland_bb yMax]) / 2, [$cland_ca yMin]), [$cland_ca yMax] - [$cland_m getHeight])}]",
                *([f"set cland_y [expr {{$cland_y + {k} * [$cland_m getHeight] * (2 * $cland_y > [$cland_ca yMin] + [$cland_ca yMax] ? -1 : 1)}}]"] if k else []),
                "$cland_i setLocation $cland_x $cland_y; $cland_i setPlacementStatus PLACED",
                "[$cland_i findITerm A] connect $cland_net",
                f"set cland_fn [odb::dbNet_create $cland_block {{{fw_net}}}]",
                "[$cland_i findITerm Y] connect $cland_fn",
                *(_relay_chain_tcl(n,rel,p.get("export_relay_status")=="FIRM") if rel else ["$cland_dst connect $cland_fn"]),
                "$cland_net setSigType CLOCK; $cland_fn setSigType CLOCK",
                f"puts {{OT_CLAND_EXPORT {n} <- {s} via {fw} ({FWD_BUFFER_MASTER} at the source)"+(f" + {len(rel)} {FWD_RELAY_MASTER} relay(s)" if rel else "")+"}", "}"]
    return "\n".join(out)+"\n"


def export_check_tcl(P,tn,bit0=frozenset()):
    """FWDCLK-1 POST_CTS flow check (not a sign-off gate): every forwarded clock output must still reach an input port
    on a CLOCK net, through single-input cells only; else FAIL_POSTCTS + error, so the kit stops at CTS.  The SDC
    generated clock on the port lets kit STA see a clock with the port dead, so STA alone does not show it."""
    pins=P.types[tn].get("clock",{}).get("landing_contract",{}).get("pins",[])
    names=[_bterm(p["name"],bit0) for p in pins if p["kind"]=="clock" and p["dir"]=="out"]
    if not names:return ""
    return "\n".join([
        "proc ot_cland_export_trace {bt} {",
        "  set net [$bt getNet]",
        "  for {set hop 0} {$hop < 1000} {incr hop} {",
        '    if {$net eq "NULL"} { return "no net" }',
        "    foreach b [$net getBTerms] {",
        '      if {[$b getIoType] eq "INPUT"} {',
        '        if {[$net getSigType] eq "CLOCK"} { return "OK [$b getName]" }',
        '        return "input port [$b getName] is not on a clock net"',
        "      }",
        "    }",
        "    set drv {}; foreach it [$net getITerms] { if {[$it isOutputSignal]} {lappend drv $it} }",
        '    if {[llength $drv] != 1} { return "net [$net getName] has [llength $drv] drivers" }',
        "    set inst [[lindex $drv 0] getInst]",
        "    set ins {}; foreach it [$inst getITerms] { if {[$it isInputSignal]} {lappend ins $it} }",
        '    if {[llength $ins] != 1} { return "driver [$inst getName] has [llength $ins] signal inputs" }',
        "    set net [[lindex $ins 0] getNet]",
        '    if {$net eq "NULL"} { return "[$inst getName] input has no net" }',
        "  }",
        '  return "no input port within 1000 cells"',
        "}",
        "proc ot_cland_export_check {names} {",
        "  set block [ord::get_db_block]; set bad {}",
        "  foreach n $names {",
        "    set bt [$block findBTerm $n]",
        '    set r [expr {$bt eq "NULL" ? "port missing" : [ot_cland_export_trace $bt]}]',
        '    puts "OT_CLAND_EXPORT_CHECK $n: $r"',
        '    if {![string match "OK *" $r]} { lappend bad "$n: $r" }',
        "  }",
        '  puts "OT_CLAND_EXPORT_CHECK [llength $names] exports, [llength $bad] dead"',
        "  if {[llength $bad]} {",
        "    set fh [open /work/FAIL_POSTCTS a]",
        '    foreach b $bad { puts $fh "FAIL_POSTCTS forwarded clock output dead after CTS $b" }',
        "    close $fh",
        '    error "OT_CLAND_EXPORT_CHECK FAIL [llength $bad] dead forwarded clock output(s): [lindex $bad 0]"',
        "  }",
        "}",
        "ot_cland_export_check {"+" ".join("{"+n+"}" for n in names)+"}",
        ""])


# KV-SENDER-SKEW 11-24 (COORD ruling: leaf-tap export, pre-approved clock-landing change).  The fwd_buffer export hangs on
# the ROOT of its source tap (fclk ~115 ps at the port) while the ring's last-station flops launch from that tap's
# LEAVES (~400 ps): kv3_pv_v12 A5t5 CTS probe d = data - fclk max 186..370 ps on all 53 rings vs the 147 ps target.
# Plan clock.fwd_export.<type> = {"from": "leaf", "match_insertion": true} (key = exact type or 'prefix*', optional
# "ports" = the forwarded outputs it covers, default all): POST_CTS, every covered export buffer moves onto the clock net
# that drives the CLK pins of its ring's launch flops (majority, of the flops on the export's source tap), next to them,
# so CTS's leaf balance gives fclk the same insertion as the data launch.  Absent key / "from": "tap" = unchanged kits.
FWD_EXPORT_FROM = ("tap", "leaf")
# pad_ps -> BUFx4 cells in front of the leaf export buffer (BUFx4 TT stage on a one-load clock net: 19-22 ps, the
# kv3_pv_v12 clk_t* tb chains); the cell count is what the kit builds, the probe measures the delay it gives.
FWD_PAD_STAGE_PS = 22.0


def fwd_export_spec(P, tn):
    """clock.fwd_export.<type> (exact name, else the longest 'prefix*' key) or None; validated."""
    v = ((getattr(P, "raw", None) or {}).get("clock") or {}).get("fwd_export") or {}
    if tn in v:
        s = v[tn]
    else:
        hit = [b for b in v if b.endswith("*") and tn and str(tn).startswith(b[:-1])]
        s = v[max(hit, key=len)] if hit else None
    if s is None:
        return None
    if s.get("from", "tap") not in FWD_EXPORT_FROM:
        raise ValueError(f"{tn}: clock.fwd_export.from {s.get('from')!r}")
    if s.get("match_insertion", True) is not True:
        raise ValueError(f"{tn}: clock.fwd_export.match_insertion must be true (the leaf form is the insertion match)")
    return s


def export_leaf_rows(P, tn, bit0=frozenset()):
    """rows of /work/fwd_export_leaf.txt for a type with clock.fwd_export.from = leaf: `port src buffer npad base...` (port
    and src as BTerm names, buffer = the export_tcl_fwd instance, npad = BUFx4 pad cells for pad_ps, base = the ring's data port names: `<b>` and
    `cland_fstart_out_<b>` for fclk_out_<b>, as bits or scalars).  [] = no leaf export (kit unchanged)."""
    s = fwd_export_spec(P, tn)
    if not s or s.get("from", "tap") != "leaf":
        return []
    if export_form(P, tn) != "fwd_buffer":
        raise ValueError(f"{tn}: clock.fwd_export.from leaf needs clock.landing_export_form fwd_buffer")
    pins = [p for p in P.types[tn].get("clock", {}).get("landing_contract", {}).get("pins", [])
            if p["kind"] == "clock" and p["dir"] == "out"]
    want = s.get("ports")
    names = {p["name"] for p in pins}
    if want is not None and set(want) - names:
        raise ValueError(f"{tn}: clock.fwd_export.ports not forwarded outputs: {sorted(set(want) - names)}")
    pad = float(s.get("pad_ps", 0) or 0)
    if pad < 0:
        raise ValueError(f"{tn}: clock.fwd_export.pad_ps {pad} < 0")
    npad = int(math.ceil(pad / FWD_PAD_STAGE_PS - 1e-9)) if pad else 0
    rows = []
    for p in pins:
        n = p["name"]
        if want is not None and n not in want:
            continue
        if not n.startswith("fclk_out_"):
            raise ValueError(f"{tn}: leaf export {n}: ring data ports are named after fclk_out_<bus>")
        b = n[len("fclk_out_"):]
        rows.append(" ".join([_bterm(n, bit0), _bterm(p["source_clock_port"], bit0), "cland_fwd_" + n, str(npad),
                              b, "cland_fstart_out_" + b]))
    return rows


FWD_LEAF_HOOK = ("# KV-SENDER-SKEW clock.fwd_export leaf: forwarded-clock export buffers onto their ring's launch leaf\n"
                 "if {[file exists [file join $cp_dir fwd_export_leaf.tcl]]} {\n"
                 "  uplevel #0 [list source [file join $cp_dir fwd_export_leaf.tcl]]; fwd_export_leaf cts\n"
                 "}\n")
FWD_LEAF_AGAIN = ("if {[llength [info procs fwd_export_leaf]]} { fwd_export_leaf after_leaf_affinity }\n")
