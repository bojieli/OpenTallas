"""Source-qualified V-CTL injection timing shared by compiler and replay.
Unversioned historical programmes retain six edges. XR2 adds its registered
classify stage; a new programme must name a qualified RTL SHA, also checked
against the reused simulator source inventory before a replay can PASS.
"""
import hashlib
import os
from pathlib import Path
from types import SimpleNamespace

XR_PATH = "rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xr.sv"
QUALIFIED = {"cc31c2d1607af9e0ac41357d3afaf19e6665b4f94ce4911e2dcaf078ec1167c3": 7,
             # TOK-FUNC-S81 (10-21): main 039ab4cbc xr.sv = cc31c2 (c977ce092) + XR5/XR6/XR7/SMWIRE/S81MERGE/S81POST/XR1F-PIN,
             # every one "0 data cycles" (XR6 adds +1 FAULT visibility only); the token-pass replays assert the 7 edges
             "e51bcf9e2cd5178ac5524865eecb9a8089cf20a7da919cbb49f342193181a9d2": 7}

XRT_PATH = 'rtl/dsrom_sys/s81_dv/slice/ot_s81sl_xrt.sv'
# Source model only: the necessary selected-XRT HOST/control cut is still
# running. This is not an entry in QUALIFIED and cannot pass check_run_source.
XRT_MODEL = {'cfc3feb9b99bf96dada241b4f6323c116e888eddd25d0ad504f5cde0ba170b64': 7,
             # TOK-DS NORM-DESKEW 10-25: cfc3feb9 + the static per-leaf partial deskew (PDSK, claude/s81-norm-deskew-1025);
             # the change is on the leaf-partial path only, V-CTL injection is unchanged (7 edges)
             'ec43bbd4be16faa8428c107e7db613f21f0b760ed79711da31f068879c7d6282': 7,
             # Current FACE_LAND/PDSK/QREL source: real rstop -> XRT -> rstop V-CTL
             # component measured 7 edges for both HB variants and all 16 sids.
             # Leaf landing/partial deskew/release do not add a V-CTL edge.
             # HOST/control entry runtime proof remains mandatory below.
             'd09cf3f6fc8045f0078769604bee1abca6b4d0bd5cbd4b6dbf3debd9334e97d3': 7,
             # TOK-DS-7 10-27: d09cf3f6 (c71b81ad0f) + 844ead2a8b cores-kits lint only (loop indices scoped per loop,
             # `integer k, i` removed); the diff normalised for loop-variable declarations is empty -> same 7 edges
             '59a53960b2c66851b14fbfcc615e451d380774ac483f2987a5f806abeb0cffa9': 7,
             # S81-PLAN-1 11-10: main d2a543e4 (6871075225 RF-B + b6e0e0efcf RF-J) adds opt-in landing forms.  7 edges
             # ONLY for RING_LAND 2, the RF-J form every bound S81 slice uses (XRT_FORMS): bench tools/s81_slice/xrt_rfj_eq.sh, REF_REV 844ead2a8b
             # (= 59a53960), RL 2 / FL 2 / OL 1, PDC 0, HB 0+1, seeds 1+2, every output every cycle PASS; mutants
             # rfj_rpos / rfj_fpos / olat_pos FAIL (receipt epyc7 s81-plan-1/xrtq).  RING_LAND 1 (+1 edge) and 0 (not benched here) stay unqualified.
             'd2a543e4fd9f25b13ccece85058652ecb9ccae366353738b6da20346e9c030a9': 7,
             # S81-RTL-MAIN 12-25: main since 1259fd8b5aa = d2a543e4 plus the option OT_S81SL_LI_NORM_JOIN, off by default.  Same bench,
             # same reference 844ead2a8b, RL 2 / FL 2 / OL 1, PDC 0, HB 0+1, seeds 1+2, 20,000 cycles: every output equal in every cycle;
             # rfj_rpos / rfj_fpos / olat_pos FAIL for both HB.  Only RING_LAND 2 and only without the option (XRT_OFF).
             '7f104a20954860bf650a5e8c43b319ce1249d135937f1948e3ebf6cbfe328573': 7,
             # XS4-COMPILE 12-28: main since c4d59058ed3 = 7f104a20 plus the option OT_RD_SLICE (SWPACE), off by default.  Same bench,
             # same reference 844ead2a8b, RL 2 / FL 2 / OL 1, PDC 0, HB 0+1, seeds 1+2, 20,000 cycles: every output equal in every cycle;
             # rfj_rpos / rfj_fpos / olat_pos FAIL for both HB.  Only RING_LAND 2 and neither option (XRT_OFF).
             '12f8add7e8bf5f6bc0f5b750a5eea426efb6090d949b471ddff9a8ba7ef63b98': 7}
# sha -> the RING_LAND forms its XRT_MODEL age was measured for (absent = form-independent, the pre-RF-B sources)
XRT_FORMS = {'d2a543e4fd9f25b13ccece85058652ecb9ccae366353738b6da20346e9c030a9': {2},
             '7f104a20954860bf650a5e8c43b319ce1249d135937f1948e3ebf6cbfe328573': {2},
             '12f8add7e8bf5f6bc0f5b750a5eea426efb6090d949b471ddff9a8ba7ef63b98': {2}}
# sha -> options of that source the age was NOT measured with (LI_NORM_JOIN moves the norm partials by one edge: outputs differ in the bench)
XRT_OFF = {'7f104a20954860bf650a5e8c43b319ce1249d135937f1948e3ebf6cbfe328573': {'OT_S81SL_LI_NORM_JOIN'},
           '12f8add7e8bf5f6bc0f5b750a5eea426efb6090d949b471ddff9a8ba7ef63b98': {'OT_S81SL_LI_NORM_JOIN', 'OT_RD_SLICE', 'OT_S81SL_SWPACE_DEF'}}


def set_options(name, root):
    """bare names of every define set for one slice: OT_S81_SELECTED_DEFINES, the selected manifest, the slice's plan row"""
    import json
    import re
    from layer_prog.slice_source import bind_defines, bound_type_defines
    got = set(bind_defines()) | set(bound_type_defines(name))
    manifest = os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST')
    if manifest:
        got |= set(json.loads((Path(root) / manifest).read_text()).get('defines', []))
    return {re.sub(r'^(?:-D|\+define\+)', '', d).split('=')[0] for d in got}


def bound_xrt_ring_land(rtl_dir):
    """S81-PLAN-1 11-10: the XRT landing form of a strict bind's OWN emitted RTL (<bind>/rtl/*.sv): every ot_s81sl_xrt*
    instance must name RING_LAND explicitly and all must agree, else raise; returns (value, instance count)"""
    import re
    vals, n = set(), 0
    for f in sorted(Path(rtl_dir).glob('*.sv')):
        for m in re.finditer(r'\bot_s81sl_xrt\w*\s*#\s*\(([^;]*?)\)\s*\w+\s*\(', f.read_text()):
            n += 1
            v = re.findall(r'\.RING_LAND\s*\(\s*(\d+)\s*\)', m.group(1))
            if len(v) != 1:
                raise ValueError(f'bound XRT instance in {f.name} without one explicit RING_LAND')
            vals.add(int(v[0]))
    if n == 0 or len(vals) != 1:
        raise ValueError(f'bound XRT landing forms {sorted(vals)} over {n} instances: need exactly one')
    return vals.pop(), n


def source_contract(tree, fallback, instances=None, xrt_ring_land=None):
    if instances is not None:
        from layer_prog.slice_source import resolve
        root = Path(os.environ.get('OT_S81_SELECTED_SOURCE_ROOT') or tree)
        if not (root/'rtl/dsrom_sys/s81_dv/slice').exists() and not os.environ.get('OT_S81_SELECTED_ASBUILT_MANIFEST'):
            root = Path(fallback)
        die = SimpleNamespace(inst=instances)
        selected = {}
        pins = {}
        for name, inst in instances.items():
            if not inst['master'].startswith('ot_s81sl_slice'):
                continue
            r = resolve(die, name, root)
            path = r['xr_source_path']; sha = r['source_sha256'][path]
            family = 'XRT' if r['xr'].startswith('ot_s81sl_xrt') else 'XR'
            known = XRT_MODEL if family == 'XRT' else QUALIFIED
            if sha not in known:
                raise ValueError('unqualified selected '+family+' source model '+sha)
            form = xrt_ring_land if xrt_ring_land is not None else r.get('xr_ring_land')
            if family == 'XRT' and sha in XRT_FORMS and form not in XRT_FORMS[sha]:
                raise ValueError(f'unqualified selected XRT landing form RING_LAND {form} of {sha}')
            off = XRT_OFF.get(sha, set()) & set_options(name, root) if family == 'XRT' else ()
            if off:
                raise ValueError(f'selected XRT source {sha[:12]} was not measured with ' + ', '.join(sorted(off)))
            if pins.setdefault(path, sha) != sha:
                raise ValueError('selected transports disagree on source '+path)
            selected[name] = dict(master=r['xr'], family=family, source_path=path, source_sha256=sha,
                                  wrapper_chain=r['wrapper_chain'], ring_land=form if family == 'XRT' else None)
            if r.get('selected_asbuilt_manifest'):
                selected[name].update(selected_asbuilt_manifest=r['selected_asbuilt_manifest'],
                                      selected_source_sha256=r['source_sha256'],
                                      resolved_module_sources=r['resolved_module_sources'])
        if not selected:
            raise ValueError('actual die has no selected slice transport')
        ages = {(XRT_MODEL if p['family'] == 'XRT' else QUALIFIED)[p['source_sha256']]
                for p in selected.values()}
        if len(ages) != 1:
            raise ValueError('mixed selected transport ages require per-path lowering')
        return dict(schema='opentallas.s81.selected_transport_timing.v2', v_ctl_inject=ages.pop(),
                    selected_transports=selected, transport_sources=pins,
                    source_root=str(root),
                    runtime_qualification='PENDING_SELECTED_XRT' if any(p['family']=='XRT' for p in selected.values()) else 'PASS_LEGACY_XR_COMPONENT',
                    basis='selected module source model; XRT runtime proof remains required')
    p = Path(tree) / XR_PATH
    if not p.exists(): p = Path(fallback) / XR_PATH
    sha = hashlib.sha256(p.read_bytes()).hexdigest()
    if sha not in QUALIFIED:
        raise ValueError("unqualified XR injection timing for RTL SHA " + sha)
    return dict(xr_source_sha256=sha, v_ctl_inject=QUALIFIED[sha],
                basis="rstop iv/dl_vb -> xr vb/classify/ci_r -> rstop ci_q/ro: 7 registered edges")

def inject_cycles(schedule):
    c = schedule.get("timing_contract")
    if c is None: return 6   # byte-compatible interpretation of archived programmes
    if c.get('schema') == 'opentallas.s81.selected_transport_timing.v2':
        selected = c.get('selected_transports') or {}
        if not selected:
            raise ValueError('selected transport source contract is empty')
        for p in selected.values():
            known = XRT_MODEL if p['family'] == 'XRT' else QUALIFIED
            if known.get(p['source_sha256']) != c.get('v_ctl_inject') \
                    or c['transport_sources'].get(p['source_path']) != p['source_sha256']:
                raise ValueError('selected transport source model mismatch')
        return c['v_ctl_inject']
    sha = c.get("xr_source_sha256")
    if sha not in QUALIFIED or c.get("v_ctl_inject") != QUALIFIED[sha]:
        raise ValueError("unqualified or inconsistent XR timing contract")
    return c["v_ctl_inject"]

ENTRY_SCHEMA = 'opentallas.s81_tokfunc.entry_replay.v1'
SELF_ENTRY = 'self-entry'


def xrt_runtime_proof(proof, contract):
    """The selected-XRT HOST/control runtime proof (TOKi-S81E 10-23).  `proof` is either SELF_ENTRY -- the caller is
    the native entry replay (run_entry_replay.py) on the HOST/control cut, i.e. this run IS the proof and its own entry
    verdict (bench fault 0, line bit-exact, every job) carries it -- or the path of a terminal entry_replay.json with
    verdict PASS_CUT_COMPONENT whose recorded transport sources equal the contract's.  Returns the proof basis string;
    anything else raises (the PENDING guard of 28ae20d13 stands)."""
    if not proof:
        raise ValueError('selected XRT source pinned, but current HOST/control runtime proof remains PENDING')
    if proof == SELF_ENTRY:
        return SELF_ENTRY
    import json
    d = json.loads(Path(proof).read_text())
    if d.get('schema') != ENTRY_SCHEMA or d.get('verdict') != 'PASS_CUT_COMPONENT':
        raise ValueError('XRT runtime proof is not a PASS_CUT_COMPONENT entry replay: ' + str(proof))
    got = d.get('xrt_transport_sources') or {}
    for path, sha in contract['transport_sources'].items():
        if got.get(path) != sha:
            raise ValueError('XRT runtime proof covers other transport source: ' + path + ' ' + str(got.get(path)))
    return 'ENTRY ' + str(proof)


def check_run_source(contract, run, runtime_proof=None):
    if contract is None: return
    inject_cycles({'timing_contract': contract})
    p = Path(run) / "sources.sha256"
    inventory = [line.split() for line in p.read_text().splitlines()]
    if contract.get('schema') == 'opentallas.s81.selected_transport_timing.v2':
        for path, sha in contract['transport_sources'].items():
            actual = {parts[0] for parts in inventory if len(parts)==2 and parts[1].endswith(path)}
            if actual != {sha}:
                raise ValueError('selected transport does not match simulator source: '+path+' '+str(actual))
        if any(p['family']=='XRT' for p in contract['selected_transports'].values()):
            return xrt_runtime_proof(runtime_proof, contract)
        return
    if any(len(parts)==2 and parts[1].endswith(XRT_PATH) for parts in inventory):
        raise ValueError('legacy XR-only contract cannot qualify an XRT-containing kit; selected-wrapper contract required')
    actual = {parts[0] for parts in inventory if len(parts) == 2 and parts[1].endswith(XR_PATH)}
    if actual != {contract["xr_source_sha256"]}:
        raise ValueError("replay XR timing contract does not match simulator sources: " + str(actual))
