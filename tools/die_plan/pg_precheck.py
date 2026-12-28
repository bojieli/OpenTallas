#!/usr/bin/env python3
"""pg_precheck (PWR-PRECHECK 12-06): STATIC pre-launch check that every placed hard macro of a kit can be powered.

OWNER 12-06: powered macros stay a requirement; they are enforced BEFORE any placement / route job is admitted, so no long
build is spent on a block whose macros cannot be powered.  Judged on the kit alone (pdn.tcl, macro_place.tcl, config.mk,
macro LEFs, optional pg_publish.tcl / pg_macro_reach.json / pg_macro_reach_{floorplan,place}.json): no ODB, no placement.

Per placed macro, in order:
  measured   pg_macro_reach_floorplan|place.json of the kit (OT_PG_MACRO_REACH, STOP): its unconnected supply pins.
  finding    pg_macro_reach.json (gen_phys PG-MACRO-UNREACHABLE, generator judgement): the listed net(s).
  grid       the macro matches no pdn.tcl `define_pdn_grid -macro` grid that has an add_pdn_connect (and no pg_publish.tcl
             pattern): both supplies get no via.
  reach      gen_phys.core_pg_reach at the placement against the tile strap lattice of pdn.tcl: a supply with ZERO pin shapes
             a strap can via is unpowered; the unreached shapes are listed (some shapes only = PARTIAL, reported, not blocking:
             shapes of one LEF PORT are tied inside the macro and sign-off pg_connectivity judges islands).
Verdict per macro: POWERED | PARTIAL | UNPOWERED | ALLOWED_NO_PINS | UNJUDGED | AFTER_FLOORPLAN (master in OT_PG_BRIDGE).  Kit verdict: FAIL when any macro is UNPOWERED,
PASS otherwise (NA: no hard macro; NOT_RUN: macros cannot be resolved to LEF/placement, reason shown; never blocks).
ALLOWED_NO_PINS = a master of the allowed-empty families (ot_rom_, ot_sram_, d2d_sram_, ot_qkvd_ucie_, ot_s81_pma_) whose LEF has no
VDD/VSS pin at all (nothing to power).  The empty-GDS allowance (merged DRC) is about layout content, not power: a family macro WITH
supply pins is judged like any other (sign-off pg_connectivity has no exemption either).

  pg_precheck.py KIT [--plan PLAN.json] [--out F]       exit 0 PASS/NA/NOT_RUN, 21 FAIL
"""
import argparse
import json
import re
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
SCHEMA = "opentallas.pg_precheck.v1"
FAIL_RC = 21
ALLOWED_EMPTY = re.compile(r"^(ot_rom_|ot_sram_|d2d_sram_|ot_qkvd_ucie_|ot_s81_pma_)")
_PLACE = re.compile(r"place_macro\s+-macro_name\s+(\{[^}]*\}|\S+)\s+-location\s+\{\s*([-\d.eE+]+)\s+([-\d.eE+]+)\s*\}"
                    r"(?:\s+-orientation\s+(\S+))?")


def _gp():
    sys.path.insert(0, str(HERE))
    import gen_phys
    return gen_phys


def _cfg(kit):
    import kit_contract as KC
    return KC._mk(kit), KC


def lef_masters(kit, cfg, KC):
    """{master: (lef file, text of that MACRO block)} of the kit's staged non-platform LEFs"""
    files = sorted((Path(kit)/'macros').glob('*.lef')) if (Path(kit)/'macros').is_dir() else []
    for w in (cfg.get('ADDITIONAL_LEFS') or '').split():
        f = KC._kfile(kit, w)
        if f is not None and f.is_file() and f not in files:
            files.append(f)
    out = {}
    for f in files:
        text = f.read_text(errors='replace')
        for m in re.finditer(r'^MACRO\s+(\S+)(.*?)^END\s+\1\s*$', text, re.M | re.S):
            out[m.group(1)] = (f, m.group(0), len(re.findall(r'^MACRO\s', text, re.M)))
    return out


def placed(kit, cfg, KC, plan):
    """-> ([(inst, x, y, orient)], problem): static place_macro lines of the kit's MACRO_PLACEMENT_TCL"""
    mp = KC._kfile(kit, cfg.get('MACRO_PLACEMENT_TCL', '') or '/')
    if not cfg.get('MACRO_PLACEMENT_TCL') or mp is None or not mp.is_file():
        return [], None
    txt = mp.read_text(errors='replace')
    out = [(m[1].strip('{}').replace('\\[', '[').replace('\\]', ']'), float(m[2]), float(m[3]), m[4] or 'R0')
           for m in _PLACE.finditer(txt)]
    for vars_, body in KC._foreach_lists(txt):            # foreach {inst master x y orient} {...}: instance rows
        if 'inst' in vars_ and 'x' in vars_ and 'y' in vars_:
            vals, n = KC._tcl_list(body), len(vars_)
            for k in range(0, len(vals) - n + 1, n):
                r = dict(zip(vars_, vals[k:k + n]))
                out.append((r['inst'].replace('\\[', '[').replace('\\]', ']'), float(r['x']), float(r['y']),
                            r.get('orient', 'R0'), r.get('master')))
    if not out and re.search(r'\bforeach\b', txt):
        sites = []
        boxes, problem = KC.macro_boxes(kit, plan, sites)
        if boxes is None:
            return [], problem
        return [(f'{mst}#{i}', x, y, o, mst) for i, (mst, x, y, o) in enumerate(sites)], None
    return out, None


def inst_masters(kit, plan, names, masters):
    """{inst: master}: the plan's contents/hard_cores entry (module / physical_master), else the only staged master"""
    import kit_contract as KC
    out = {}
    try:
        ent = KC._plan_contents(kit, KC._MacroPlan(kit, plan, directory=Path(plan).is_dir())) if plan else None
    except (OSError, ValueError, KeyError):
        ent = None
    for n in names:
        e = (ent or {}).get(n)
        if e and e.get('module'):
            out[n] = e['module']
    if len(masters) == 1:
        for n in names:
            out.setdefault(n, next(iter(masters)))
    return out


def grid_patterns(kit):
    """regexes of the macro grids that carry a connect rule (pdn.tcl) + pg_publish.tcl patterns"""
    pdn = (Path(kit)/'pdn.tcl').read_text(errors='replace')
    wired = set(re.findall(r'^add_pdn_connect -grid \{(\S+?)\} ', pdn, re.M))
    pats = [p for m in re.finditer(r'^define_pdn_grid .*?-macro -name \{(\S+?)\} -instances \{(.*?)\} -voltage_domains', pdn, re.M)
            if m[1] in wired for p in re.findall(r'\{(\^.*?\$)\}', m[2])]
    pub = Path(kit)/'pg_publish.tcl'
    published = re.findall(r'^pgp_publish \{(\^.*?\$)\}', pub.read_text(errors='replace'), re.M) if pub.is_file() else []
    default = any(m[1] in wired for m in re.finditer(r'^define_pdn_grid\s+-macro\s+-default\s+-name \{(\S+?)\}', pdn, re.M))
    esc = lambda n: re.sub(r'(?<!\\)([\[\]])', r'\\\1', n)
    return pdn, (lambda n: default or any(re.match(p, esc(n)) for p in pats)), (lambda n: any(re.match(p, esc(n)) for p in published))


def region_grids(pdn):
    """[(pattern, connect layers, grid name)] of the PHY supply-region macro grids (voltage domain other than CORE, gen_phys PHY PG hook:
    `define_pdn_grid -macro -name {ot_phy_pg_K_macro} -instances {...} -voltage_domains {ot_phy_pg_K}` + add_pdn_connect): the macro is powered by
    the region's own VDDPHY straps, not by the tile grid, so its tile-strap reach / lane cuts are irrelevant (PHY views obstruct M1-M5)."""
    out = []
    for m in re.finditer(r'^define_pdn_grid\s+-macro\s+-name \{(\S+?)\}\s+-instances \{(.*?)\}\s+-voltage_domains \{(\S+?)\}', pdn, re.M):
        if m[3] == 'CORE':
            continue
        lay = set()
        for c in re.finditer(r'^add_pdn_connect -grid \{' + re.escape(m[1]) + r'\} -layers \{([^}]*)\}', pdn, re.M):
            lay |= set(c[1].split())
        if lay:
            out += [(re.compile(q), lay, m[1]) for q in re.findall(r'\{(\^.*?\$)\}', m[2])]
    return out


def pin_layers(block):
    out = set()
    for pin in ('VDD', 'VSS'):
        b = re.search(r'\bPIN\s+' + pin + r'\b(.*?)\bEND\s+' + pin + r'\b', block, re.S)
        out |= set(re.findall(r'\bLAYER\s+(M\d+)\s*;', b[1])) if b else set()
    return out


def measured(kit):
    """{inst: [pin strings]} of the kit's own OT_PG_MACRO_REACH STOP records (measured on a floorplan/place DB)"""
    out = {}
    for stage in ('floorplan', 'place'):
        f = Path(kit)/f'pg_macro_reach_{stage}.json'
        if not f.is_file():
            continue
        try:
            r = json.loads(f.read_text())
        except ValueError:
            continue
        for b in r.get('unconnected', []):
            out.setdefault(b['inst'], []).append(f"{b['pin']} net={b.get('net')} {b['unconnected']}/{b['pin_shapes']} shapes ({stage}, measured)")
    return out


JOG_ORIENTS = ('R0', 'MX', 'MY', 'R180')


def jog_orients(kit):
    """orientations the staged pg_macro_jog.tcl handles.  DSDV-PG 12-06: the tool maps master rects through the instance orientation
    (proc ot_pgj_map: R0 / MX / MY / R180); a kit that still carries the older copy jogs R0 macros only.  kit None = plan stage: the
    generated kit stages the tool beside this file."""
    f = (Path(kit) if kit is not None else HERE)/'pg_macro_jog.tcl'
    try:
        return JOG_ORIENTS if 'proc ot_pgj_map' in f.read_text(errors='replace') else ('R0',)
    except OSError:
        return ('R0',)


def corridor_verdict(block, orient, kit):
    """pg_reach_audit corridor judgement of one LEF MACRO block: every tile strap lane cut by strap-layer OBS (xrt1: 0 of 46 pins viad
    although gen_phys.core_pg_reach said 46/46).  UNREACHABLE and no jog -> UNPOWERED; UNREACHABLE + pg_macro_jog applies (R0, M5-only pins,
    staged, OT_PG_JOG not 0) -> JOG (powered by the floorplan jog); MARGINAL with < 2 free lanes -> UNPOWERED (xrt3: VDD 0), 2-3 -> MARGINAL
    (reported)."""
    import pg_reach_audit as A
    v = A.audit_view(A.parse_lef(block))
    verdict = v.get('verdict')
    if verdict not in ('UNREACHABLE', 'MARGINAL'):
        return dict(verdict='OK', audit=verdict)
    detail = f"{v['strap_layer']} OBS {v['obs_on_strap_layer']}, free full-width lanes {v.get('free_lanes')}"
    staged = kit is None or (Path(kit)/'pg_macro_jog.tcl').is_file()       # kit None = plan stage: the generated kit stages the jog
    off = kit is not None and (Path(kit)/'config.mk').is_file() and re.search(
        r'^\s*export\s+OT_PG_JOG\s*[:?]?=\s*0\s*$', (Path(kit)/'config.mk').read_text(errors='replace'), re.M)
    handled = jog_orients(kit)
    jog_ok = v.get('jog') == 'applies' and orient in handled and staged and not off
    if jog_ok:
        return dict(verdict='JOG', why=f'strap lanes cut ({detail}); powered by the floorplan pg_macro_jog (measured 47/47 on lepw_mu_C)')
    if verdict == 'UNREACHABLE' or (v.get('free_lanes') or 0) < 2:
        return dict(verdict='UNPOWERED', why=f"{verdict}: every tile strap lane cut by macro OBS ({detail}); jog {v.get('jog')}"
                    f"{'' if orient in handled else ', orient ' + orient + ' (jog handles ' + '/'.join(handled) + ' only)'}")
    return dict(verdict='MARGINAL', why=f'MARGINAL: few free strap lanes ({detail}); VDD/VSS reach not guaranteed')


def has_supply_pins(block):
    return all(re.search(r'\bPIN\s+' + p + r'\b', block) for p in ('VDD', 'VSS'))


def bridge_masters(kit):
    """masters the floorplan feeds by itself (OT_PG_BRIDGE in config.mk + the staged pg_macro_bridge.tcl, S81-GUNIT 12-26): that hook puts M6 bridges on
    every supply pin and stops the floorplan if one is missing.  Without the staged hook the names say nothing."""
    kit = Path(kit)
    if not (kit/'pg_macro_bridge.tcl').is_file() or not (kit/'config.mk').is_file():
        return set()
    v = re.findall(r'^\s*export\s+OT_PG_BRIDGE\s*[:?]?=\s*(.*?)\s*$', (kit/'config.mk').read_text(errors='replace'), re.M)
    return set(v[-1].split()) if v else set()


def judge_kit(kit, plan=None):
    kit = Path(kit)
    rec = dict(schema=SCHEMA, kit=str(kit), verdict='NA', macros=[], reason='')
    # DSDV-PG 12-06: a kit carries its own plan copy (kit_plan.json, with bound_macro_paths.json for bound instance names); without it the
    # 47 macros of a dsdv_slice kit were UNJUDGED (NOT_RUN) whenever the preflight was called without --plan
    if plan is None and (kit/'kit_plan.json').is_file() and (kit/'budget.json').is_file():
        plan = kit/'kit_plan.json'
    if not (kit/'pdn.tcl').is_file():
        rec.update(verdict='NOT_RUN', reason='no pdn.tcl in the kit')
        return rec
    cfg, KC = _cfg(kit)
    masters = lef_masters(kit, cfg, KC)
    sites, problem = placed(kit, cfg, KC, plan)
    if problem:
        rec.update(verdict='NOT_RUN', reason=problem)
        return rec
    if not sites:
        rec['reason'] = 'no statically placed hard macro'
        return rec
    sites = [tuple(s) + (None,) * (5 - len(s)) for s in sites]
    names = [s[0] for s in sites]
    im = inst_masters(kit, plan, names, masters)
    im.update({s[0]: s[4] for s in sites if s[4]})
    pdn, has_grid, is_pub = grid_patterns(kit)
    regions = region_grids(pdn)
    GP = _gp()
    stripes = GP.pg_top_stripes(pdn)
    ca = re.findall(r'[-\d.]+', cfg.get('CORE_AREA', ''))
    core_ll = (float(ca[0]), float(ca[1])) if len(ca) >= 2 else (0.0, 0.0)
    meas = measured(kit)
    finds = {}
    pr = kit/'pg_macro_reach.json'
    if pr.is_file():
        try:
            finds = {f['macro']: f for f in json.loads(pr.read_text()).get('findings', [])}
        except (ValueError, KeyError):
            pass
    unresolved = []
    bridged = bridge_masters(kit)
    for inst, x, y, o, _mst in sites:
        m = dict(inst=inst, master=im.get(inst), x=x, y=y, orient=o, verdict='UNJUDGED', pins_missing=[], why=[])
        rec['macros'].append(m)
        mst = m['master']
        if mst not in masters:
            m['why'].append('master not resolvable to a staged LEF' if mst else 'no master for the instance (pass --plan)')
            if inst in meas:
                m.update(verdict='UNPOWERED', pins_missing=meas[inst], why=['measured'])
            elif inst in finds:
                m.update(verdict='UNPOWERED', why=[f"finding net={finds[inst]['net']}: {finds[inst]['reason']}"])
            else:
                unresolved.append(inst)
            continue
        lefpath, block, nmac = masters[mst]
        fam = bool(ALLOWED_EMPTY.match(mst))
        m['allowed_empty_family'] = fam
        if not has_supply_pins(block):
            m['verdict'] = 'ALLOWED_NO_PINS' if fam else 'UNJUDGED'
            m['why'].append('LEF has no VDD/VSS pin' + ('' if fam else ' (not an allowed-empty family: nothing judged)'))
            continue
        if inst in meas:
            m.update(verdict='UNPOWERED', pins_missing=meas[inst], why=['measured OT_PG_MACRO_REACH STOP'])
            continue
        if mst in bridged:
            m.update(verdict='AFTER_FLOORPLAN', why=['judged after floorplan: OT_PG_BRIDGE (pg_macro_bridge.tcl) feeds it there and stops if a pin stays open'])
            continue
        if inst in finds:
            m.update(verdict='UNPOWERED', why=[f"generator finding net={finds[inst]['net']}: {finds[inst]['reason']}"])
            continue
        esc = re.sub(r'(?<!\\)([\[\]])', r'\\\1', inst)
        reg = next((r for r in regions if r[0].match(esc)), None)
        if reg:                                    # PHY supply-region grid: own straps; judged by its connect layers vs the LEF pin layers
            pl = pin_layers(block)
            if pl & reg[1]:
                m.update(verdict='POWERED', why=[f'PHY supply-region grid {reg[2]} (connect {" ".join(sorted(reg[1]))}, pins {" ".join(sorted(pl))})'])
            else:
                m.update(verdict='UNPOWERED', pins_missing=['VDD/VSS ' + '/'.join(sorted(pl))],
                         why=[f'region grid {reg[2]} connects {" ".join(sorted(reg[1]))}, the LEF supply pins are on {" ".join(sorted(pl))}'])
            continue
        try:
            with tempfile.TemporaryDirectory() as td:
                lf = lefpath
                if nmac > 1:                       # gen_phys reads PIN blocks of a whole file: slice the one macro
                    lf = Path(td)/'one.lef'
                    lf.write_text(block + '\n')
                mode = GP.core_pg_mode(lf)[0]
                if mode == 'publish':
                    if is_pub(inst):
                        m.update(verdict='POWERED', why=['M7 publish (pg_publish.tcl) lands it on the die grid'])
                    else:
                        m.update(verdict='UNPOWERED', pins_missing=['VDD/VSS M7 (no pg_publish.tcl pattern)'],
                                 why=['M7-top view, not published'])
                    continue
                if not has_grid(inst):
                    m.update(verdict='UNPOWERED', pins_missing=['VDD/VSS (no macro grid with add_pdn_connect in pdn.tcl)'],
                             why=['no macro grid'])
                    continue
                miss = []
                got = GP.core_pg_reach(lf, x, y, o, core_ll, stripes, missed=miss)
        except ValueError as e:
            m.update(verdict='UNPOWERED', pins_missing=['VDD/VSS (no connectable PG pin layer)'], why=[str(e)[:200]])
            continue
        if got is None:
            m['why'].append('tile grid has no strap on the connect layer: reach not judged')
            m['verdict'] = 'POWERED'
            continue
        dead = [n for n, (k, t) in sorted(got.items()) if t and k == 0]
        cv = corridor_verdict(block, o, kit)               # strap-layer OBS cutting every lane: what core_pg_reach cannot see
        m['corridor'] = cv
        if cv['verdict'] == 'UNPOWERED' and not dead:
            dead = ['VDD', 'VSS']
        part = [n for n, (k, t) in sorted(got.items()) if t and 0 < k < t]
        m['reach'] = {n: f'{k}/{t}' for n, (k, t) in sorted(got.items())}
        m['pins_missing'] = [f'{n} {tuple(round(v, 3) for v in r)}' for n, r in miss[:12]]
        if len(miss) > 12:
            m['pins_missing'].append(f'... {len(miss) - 12} more')
        if dead:
            m.update(verdict='UNPOWERED', why=[cv['why'] if cv['verdict'] == 'UNPOWERED' and set(dead) == {'VDD', 'VSS'}
                                               else f"no tile strap vias any {'/'.join(dead)} pin shape"])
        elif part or cv['verdict'] in ('JOG', 'MARGINAL'):
            if cv['verdict'] == 'JOG':
                m['why'].append(cv['why'])
            if cv['verdict'] == 'MARGINAL':
                m['why'].append(cv['why'])
            m.update(verdict='PARTIAL', why=['some pin shapes unreached (reported; sign-off PSM judges islands)'])
        else:
            m['verdict'] = 'POWERED'
    bad = [m for m in rec['macros'] if m['verdict'] == 'UNPOWERED']
    cnt = {}
    for m in rec['macros']:
        cnt[m['verdict']] = cnt.get(m['verdict'], 0) + 1
    rec['counts'] = cnt
    if bad:
        rec['verdict'] = 'FAIL'
    elif unresolved and not any(m['verdict'] in ('POWERED', 'PARTIAL') for m in rec['macros']):
        rec.update(verdict='NOT_RUN', reason=f'{len(unresolved)} macro(s) not resolvable: ' + ' '.join(unresolved[:4]))
    else:
        rec['verdict'] = 'PASS'
        if unresolved:
            rec['reason'] = f'{len(unresolved)} macro(s) not resolvable (not judged): ' + ' '.join(unresolved[:4])
        if cnt.get('AFTER_FLOORPLAN'):
            rec['reason'] = '; '.join(filter(None, [rec['reason'], f"{cnt['AFTER_FLOORPLAN']} macro(s) judged after floorplan (OT_PG_BRIDGE)"]))
    return rec


def judge_plan(plan_path, root=None, types=None):
    """PLAN-stage variant (no kit yet): {type: dict(verdict PASS|FAIL|NA|NOT_RUN, macros=[{inst, master, orient, verdict, why}])} from the die
    plan alone: every placed macro's LEF corridor verdict + gen_phys.core_pg_reach against the tile strap lattice of the type's PDN.
    No macro-grid / measured evidence exists yet, so only geometry-driven UNPOWERED is reported (the kit-stage check adds the grid test)."""
    import cores as C
    import schema as S
    GP = _gp()
    P = S.Plan(json.loads(Path(plan_path).read_text()), Path(plan_path))
    out, cache = {}, {}
    for tn in sorted(P.types):
        if types and tn not in types:
            continue
        rec = dict(verdict='NA', macros=[], reason='')
        out[tn] = rec
        try:
            macros = GP.type_macros(P, tn)
        except (ValueError, KeyError, TypeError) as e:
            rec.update(verdict='NOT_RUN', reason=f'type_macros: {type(e).__name__}: {str(e)[:120]}')
            continue
        try:
            phy = {i for d in GP.phy_pg_domains(P, tn) for i in d[4]}
        except (ValueError, KeyError, TypeError) as e:       # a PHY region that cannot be built is not "no region": never judge such a type
            rec.update(verdict='NOT_RUN', reason=f'phy_pg_domains: {type(e).__name__}: {str(e)[:120]}')
            continue
        try:
            pdn, core_ll = GP.core_pg_tile_pdn(P.types[tn])
            stripes = GP.pg_top_stripes(pdn)
        except Exception:
            stripes, core_ll = {}, (0.0, 0.0)
        for inst, mod, lef, _lib, x, y, orient in macros:
            if inst in phy:                        # on its VDDPHY region grid (gen_phys PHY PG hook): powered by the region, not the tile grid
                rec['macros'].append(dict(inst=inst, master=mod, orient=orient, verdict='POWERED', pins_missing=[],
                                          why=['PHY supply-region domain (die.pg.domains)']))
                continue
            f = None
            ov_why, ov_stop = [], False
            try:                                   # the kit takes the gen-time LEF correction (lef_overrides/), so judge that view
                import lef_override
                # type_macros already returned the corrected path, so this second select sees a non-base plan LEF: that "not applied" line is
                # expected noise; every other advisory (view absent, fallback) is kept
                lef = lef_override.select(lef, lambda l: C.resolve(l, root),
                                          log=lambda s: None if "plan LEF is not the base" in s else ov_why.append(s))
            except ImportError:
                pass
            except (ValueError, OSError) as e:     # a corrupt/absent-in-strict view must not silently judge the OLD view
                ov_why.append(f'lef_override stopped: {type(e).__name__}: {str(e)[:160]}')
                ov_stop = True
            for cand in (C.resolve(lef, root), Path(plan_path).parent / lef):
                if Path(cand).is_file():
                    f = Path(cand)
                    break
            m = dict(inst=inst, master=mod, orient=orient, verdict='UNJUDGED', why=[], pins_missing=[])
            rec['macros'].append(m)
            m['why'].extend(ov_why)                # OT_LEF_OVERRIDE advisories (applied / not applied) stay visible in the record
            if ov_stop:
                m['why'].append('UNJUDGED: the kit-gen LEF correction could not be taken, the plan view is not judged in its place')
                continue
            if f is None:
                m['why'].append(f'LEF {lef} not resolvable')
                continue
            if str(f) not in cache:
                text = f.read_text(errors='replace')
                has = has_supply_pins(text)
                try:
                    mode = GP.core_pg_mode(f)[0] if has else 'none'
                except ValueError:
                    mode = 'none'
                cache[str(f)] = (has, mode, corridor_verdict(text, 'R0', None), corridor_verdict(text, 'MX', None))
            has, mode, cv0, cvx = cache[str(f)]
            fam = bool(ALLOWED_EMPTY.match(mod or ''))
            if not has:
                m['verdict'] = 'ALLOWED_NO_PINS' if fam else 'UNJUDGED'
                continue
            if mode == 'publish':
                m['verdict'] = 'POWERED'
                m['why'].append('M7 publish')
                continue
            cv = cv0 if orient == 'R0' else cvx
            miss, dead = [], []
            if stripes:
                try:
                    got = GP.core_pg_reach(f, x, y, orient, core_ll, stripes, missed=miss)
                    dead = [n for n, (k, t) in sorted((got or {}).items()) if t and k == 0]
                except ValueError as e:
                    dead = ['VDD', 'VSS']
                    m['why'].append(str(e)[:160])
            if cv['verdict'] == 'UNPOWERED' or dead:
                m.update(verdict='UNPOWERED', why=m['why'] + [cv['why'] if cv['verdict'] == 'UNPOWERED' else f"no tile strap vias any {'/'.join(dead)} pin shape"],
                         pins_missing=[f'{n} {tuple(round(v, 3) for v in r)}' for n, r in miss[:6]])
            elif cv['verdict'] in ('JOG', 'MARGINAL') or miss:
                m.update(verdict='PARTIAL', why=m['why'] + ([cv['why']] if cv['verdict'] != 'OK' else ['some pin shapes unreached']))
            else:
                m['verdict'] = 'POWERED'
        verdicts = [m['verdict'] for m in rec['macros']]
        rec['verdict'] = 'NA' if not verdicts else 'FAIL' if 'UNPOWERED' in verdicts else 'PASS'
    return out


def lines(rec, first=20):
    c = rec.get('counts', {})
    head = f"PWR-PRECHECK {rec['verdict']}: {len(rec['macros'])} placed macro(s) " + ' '.join(f'{k}={v}' for k, v in sorted(c.items()))
    out = [head + (f" ({rec['reason']})" if rec.get('reason') else '')]
    for m in [m for m in rec['macros'] if m['verdict'] == 'UNPOWERED'][:first]:
        out.append(f"PWR-PRECHECK   UNPOWERED {m['inst']} ({m['master']}) {'; '.join(m['why'])}; pins: " + ' | '.join(m['pins_missing'][:4]))
    return out


def block_lines(rec):
    """issue strings for kit_preflight (FAIL only)"""
    return [f"PWR-PRECHECK UNPOWERED macro={m['inst']} master={m['master']} {'; '.join(m['why'])}; unconnected: "
            + ' | '.join(m['pins_missing'][:3]) for m in rec['macros'] if m['verdict'] == 'UNPOWERED'] if rec['verdict'] == 'FAIL' else []


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('kit', type=Path, help='kit directory; with --plan-stage: the die plan JSON')
    ap.add_argument('--plan-stage', action='store_true', help='judge a die plan (types) instead of a kit')
    ap.add_argument('--root', type=Path, help='plan tree root resolving macro LEFs (plan-stage)')
    ap.add_argument('--types', help='comma list of types (plan-stage)')
    ap.add_argument('--plan', type=Path, help='die_plan.json (instance -> master) or its directory')
    ap.add_argument('--out', type=Path)
    a = ap.parse_args(argv)
    plan = a.plan
    if a.plan_stage:
        res = judge_plan(a.kit, a.root, set(a.types.split(',')) if a.types else None)
        for tn, r in res.items():
            bad = [m for m in r['macros'] if m['verdict'] == 'UNPOWERED']
            print(f"PWR-PRECHECK PLAN {r['verdict']} {tn}: {len(r['macros'])} macro(s), {len(bad)} UNPOWERED" + (f" ({r['reason']})" if r['reason'] else ''))
            for m in bad[:10]:
                print(f"PWR-PRECHECK   UNPOWERED {m['inst']} ({m['master']} {m['orient']}) {'; '.join(m['why'])}")
        if a.out:
            a.out.write_text(json.dumps(res, indent=1) + '\n')
        return FAIL_RC if any(r['verdict'] == 'FAIL' for r in res.values()) else 0
    rec = judge_kit(a.kit, plan)
    print('\n'.join(lines(rec)))
    if a.out:
        a.out.write_text(json.dumps(rec, indent=1) + '\n')
    return FAIL_RC if rec['verdict'] == 'FAIL' else 0


if __name__ == '__main__':
    sys.exit(main())
