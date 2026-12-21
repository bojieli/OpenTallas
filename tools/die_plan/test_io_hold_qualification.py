"""A standalone A-kit cannot silently become release SIGNED without actual parent evidence."""
import copy
import json
from pathlib import Path
import sys
import pytest
sys.path.insert(0,str(Path(__file__).resolve().parent))
import io_hold_parent as parent
import io_hold_qualification as Q
import signoff
from test_io_hold import _plan, _sta
from test_signoff import record


@pytest.mark.parametrize('field,value', [('period_ps',833.333),('unc_hold_ps',0),('unc_setup_ps',30),('spine','ideal')])
def test_parent_rejects_wrong_real_timing_contract(field,value):
    sta=_sta(3);sta[field]=value
    assert parent.check(_plan('sender_min'),sta)['verdict']=='INCOMPLETE'


@pytest.mark.parametrize('mutation', ['budget','bare','zero_paths','zero_pairs','nan_pair','missing_exit'])
def test_parent_never_qualifies_budget_or_untimed(mutation):
    sta=_sta(3)
    if mutation=='budget':sta['boundary_hold_contract']={'cells':['OT_BHOLD_40p0']}
    if mutation=='bare':
        for v in sta['view_evidence'].values():v['kind']='budget'
    if mutation=='zero_paths':
        for seam in sta['corners']['FF']['seams'].values():seam['min']['paths']=0
    if mutation=='zero_pairs':
        for ps in sta['corners']['FF']['pairskew'].values():ps['n']=0
    if mutation=='nan_pair':
        for ps in sta['corners']['FF']['pairskew'].values():ps['min_cppr']=float('nan')
    if mutation=='missing_exit':sta['corners']['FF'].pop('exit')
    assert parent.check(_plan('sender_min'),sta)['verdict']=='INCOMPLETE'


def a_record(tmp_path):
    r=record()
    v=tmp_path/'6_final.v';v.write_text('module blk; wire a; endmodule\n')
    sp=tmp_path/'6_final.spef';sp.write_text('*SPEF fixture\n')
    r['inputs']={'final_v':str(v),'spef':str(sp)}
    r['io_hold']=dict(mode='sender_min',die=_plan('sender_min').name,receiver_type='fb',input_ports=['x_i','z_i'],plan_sha256=Q.plan_digest(_plan('sender_min').raw))
    return r


def test_signoff_defers_only_A_and_keeps_actual_views_available(tmp_path):
    r=a_record(tmp_path)
    signoff.evaluate(r)
    # PARENT-HOLD-BUF: missing parent paper never withholds SIGNED; the contract stays on record
    assert r['local_verdict']=='SIGNED' and r['verdict']=='SIGNED' and r['release_qualified'] is False
    pq=r['parent_qualification']
    assert pq['provisional_views_allowed'] and pq['status']=='CONTRACT' and pq['blocks_closure'] is False
    assert pq['parent_hold_contract'].endswith('parent_hold_buf.py')
    legacy=record();signoff.evaluate(legacy)
    assert legacy['verdict']=='SIGNED' and 'parent_qualification' not in legacy


def receipt(r):
    sta = _sta(2)
    sender = sta['view_evidence'][sta['instances']['pfa']]
    sender.update(netlist_sha256='a'*64, spef_sha256='b'*64)
    receiver = sta['view_evidence'][sta['instances']['pfb']]
    receiver.update(netlist_sha256=Q.digest(r['inputs']['final_v']), spef_sha256=Q.digest(r['inputs']['spef']))
    return parent.check(_plan('sender_min'), sta)


@pytest.mark.parametrize('mutation',[None,'stale','stale_rc','stale_plan','missing_port','wrong_die','old_schema','missing_setup','negative_setup'])
def test_matching_parent_receipt_is_required(tmp_path,mutation):
    r=a_record(tmp_path);r['io_hold_parent_receipt']=receipt(r);proof=r['io_hold_parent_receipt']
    proof['ports'].sort(key=lambda row: row['dst_type'] != 'fb')
    if mutation=='stale':proof['ports'][0]['receiver_netlist_sha256']='old'
    if mutation=='missing_setup':proof['ports'][0].pop('setup_tt_ps')
    if mutation=='negative_setup':proof['ports'][0]['setup_tt_ps']=-1
    if mutation=='stale_rc':proof['ports'][0]['receiver_spef_sha256']='old'
    if mutation=='stale_plan':proof['plan_sha256']='old'
    if mutation=='missing_port':proof['ports'].pop(0)
    if mutation=='wrong_die':proof['plan']='other'
    if mutation=='old_schema':proof['schema']='opentallas.io_hold_parent.v1'
    signoff.evaluate(r)
    # a stale / partial / failing parent RECEIPT is paper (parent_hold_buf.py closes it); only a measured negative
    # parent TT setup on the kit's own ports still holds the verdict
    assert (r.get('legacy_strict_verdict', r['verdict']) == 'SIGNED') == (mutation != 'negative_setup')
    assert r['release_qualified'] == (mutation is None)
    assert r['parent_qualification']['blocks_closure'] == (mutation=='negative_setup')


def test_budget_netlist_detection_requires_no_caller_flag(tmp_path):
    (tmp_path/'6_final.v').write_text('module b;\n DFFHQNx1_ASAP7_75t_R f0 (.D(a),.QN(q));\n endmodule\n')
    (tmp_path/'6_final.spef').write_text('*SPEF "IEEE 1481-1998"\n')
    assert Q.view_snapshot(tmp_path)['kind']=='budget'
    # Marker handles all future stand-ins, including a minimal marker-only fixture.
    (tmp_path/'6_final.v').write_text('// OPENTALLAS_BUDGET_STANDIN\nmodule b; endmodule\n')
    assert Q.view_snapshot(tmp_path)['kind']=='budget'


@pytest.mark.parametrize("unc_setup", [0, 60])
def test_parent_accepts_nominal_and_existing_legacy_setup(unc_setup):
    sta = _sta(3)
    sta["unc_setup_ps"] = unc_setup
    assert parent.check(_plan("sender_min"), sta)["verdict"] == "PASS"


@pytest.mark.parametrize("case,blocks", [
    ("setup", True), ("neg_count", True), ("hold", False), ("other_type", False),
    ("other_bus", False), ("wrong_die", False), ("stale_plan", False),
    ("stale_netlist", False), ("stale_spef", False), ("untimed", False),
])
@pytest.mark.parametrize("profile", ["legacy", "minimal"])
def test_native_failed_parent_setup_is_scoped(tmp_path, case, blocks, profile, monkeypatch):
    monkeypatch.setenv("OT_SIGNOFF_PROFILE", profile)
    plan = _plan('sender_min')
    r = a_record(tmp_path)
    sta = _sta(-3.0 if case == "hold" else 3.0)
    receiver = sta['view_evidence'][sta['instances']['pfb']]
    receiver.update(netlist_sha256=Q.digest(r['inputs']['final_v']),
                    spef_sha256=Q.digest(r['inputs']['spef']))
    seam = "pfb->pfa/r_i" if case == "other_type" else "pfa->pfb/x_i"
    if case != "hold":
        sta['corners']['TT']['seams'][seam]['max'].update(
            worst=1 if case == "neg_count" else -1, neg=1)
    if case == "untimed":
        sta['corners']['FF'].pop('exit')
    proof = parent.check(plan, sta)
    assert proof['verdict'] == ('INCOMPLETE' if case == "untimed" else 'FAIL')
    r['io_hold'].update(die=proof['plan'], plan_sha256=proof['plan_sha256'])
    if case == "other_bus":
        r['io_hold']['input_ports'] = ['z_i']
    if case == "wrong_die":
        r['io_hold']['die'] = 'other'
    if case == "stale_plan":
        r['io_hold']['plan_sha256'] = 'old'
    if case == "stale_netlist":
        Path(r['inputs']['final_v']).write_text('module newer; endmodule\n')
    if case == "stale_spef":
        Path(r['inputs']['spef']).write_text('*SPEF newer\n')
    r['io_hold_parent_receipt'] = proof
    signoff.evaluate(r)
    assert r['local_verdict'] == 'SIGNED'
    expected = 'LOCAL_PASS_NEEDS_PARENT' if blocks else 'SIGNED'
    assert r['verdict'] == (expected if profile == 'legacy' else 'SIGNED')
    if profile == 'minimal':
        assert r['legacy_strict_verdict'] == expected
    assert r['parent_qualification']['status'] == ('NEEDS_PARENT' if blocks else 'CONTRACT')
    assert r['parent_qualification']['blocks_closure'] is blocks
    assert r['checks']['io_hold_parent']['verdict'] == ('FAIL' if blocks else 'NOT RUN')
    assert r['release_qualified'] is False


@pytest.mark.parametrize('field,bad', [
    ('hold_ff_ps', None), ('hold_ff_ps', -1), ('hold_ff_ps', False),
    ('hold_ff_ps', float('inf')), ('hold_ff_ps', float('nan')),
    ('neg', None), ('neg', 1), ('neg', False), ('neg', -1), ('neg', 0.0),
    ('setup_neg', False), ('setup_tt_ps', True), ('tns_ps', -2), ('setup_tns_ps', None),
    ('pair_hold_skew_cppr_FF', None), ('pair_setup_skew_cppr_TT', float('nan')),
    ('status', 'NOT_TIMED'),
])
def test_parent_pass_must_agree_with_measured_rows(tmp_path, field, bad):
    r = a_record(tmp_path)
    proof = r['io_hold_parent_receipt'] = receipt(r)
    row = next(x for x in proof['ports'] if x['dst_type'] == 'fb')
    if bad is None:
        row.pop(field)
    else:
        row[field] = bad
    signoff.evaluate(r)
    assert r['local_verdict'] == r['verdict'] == 'SIGNED'
    assert r['parent_qualification']['status'] == 'CONTRACT'
    assert r['release_qualified'] is False


@pytest.mark.parametrize('mutation', ['stale', 'omitted', 'report', 'counts', 'mode', 'complete', 'ok'])
def test_current_kit_replay(tmp_path, mutation):
    r = a_record(tmp_path)
    proof = r['io_hold_parent_receipt'] = receipt(r)
    policy = r['io_hold']
    budget = dict(type='fb', die=policy['die'], io_hold=dict(
        plan_sha256=policy['plan_sha256'], mode='sender_min', requires_parent=True))
    ctx = tmp_path / 'sdc_lint.json'
    ctx.write_text(json.dumps(dict(hold_in_min_ports_ps={'x_i': 12.5, 'z_i': 12.5})))
    (tmp_path / 'budget.json').write_text(json.dumps(budget))
    r['inputs'].update(kit=str(tmp_path), sdc_lint_ctx=str(ctx))
    if mutation == 'stale':
        policy['plan_sha256'] = proof['plan_sha256'] = 'b' * 64
    if mutation == 'omitted':
        policy['input_ports'].remove('z_i')
    if mutation == 'report':
        proof['report_only'] = True
    if mutation == 'mode':
        proof['mode'] = 'etm'
    if mutation == 'counts':
        proof['counts']['fail'] = False
    if mutation == 'complete':
        proof['qualification']['complete'] = 'false'
    r.update(verdict='SIGNED', reasons=[])
    Q.apply_obligation(r)
    assert r['release_qualified'] == (mutation == 'ok')
    assert r['verdict'] == 'SIGNED'


@pytest.mark.parametrize('corner,side', [('TT', 'max'), ('FF', 'min')])
@pytest.mark.parametrize('field,value', [
    ('worst', True), ('neg', False), ('neg', -1), ('neg', None), ('tns', -2),
    ('tns', float('nan')), ('crpr_hold', None), ('crpr_setup', False), ('max_cppr', 29),
])
def test_producer_rejects_unmeasured_or_inconsistent_timing(corner, side, field, value):
    sta = _sta(2)
    c = sta['corners'][corner]
    group = 'pfa->pfb/x_i'
    data = c['pairskew'][group] if 'pr' in field else c['seams'][group][side]
    if value is None:
        data.pop(field)
    else:
        data[field] = value
    assert parent.check(_plan('sender_min'), sta)['verdict'] == 'INCOMPLETE'


@pytest.mark.parametrize('profile', ['legacy', 'minimal'])
@pytest.mark.parametrize('wns,count', [(-3, 1), (None, 0), (-0.0, 1)])
def test_parent_pass_cannot_override_failed_or_incomplete_local_census(tmp_path, monkeypatch, profile, wns, count):
    monkeypatch.setenv('OT_SIGNOFF_PROFILE', profile)
    r = a_record(tmp_path)
    r['io_hold_parent_receipt'] = receipt(r)
    r['corners']['ff']['std_min_start'] = dict(core_wns=wns, core_n=count, err=0, trunc=0)
    signoff.evaluate(r)
    assert r['parent_qualification']['status'] == 'PASS'
    assert r['release_qualified'] is r['parent_qualification']['release_qualified'] is False


@pytest.mark.parametrize('case', ['absent', 'stale', 'dangling', 'deleted', 'invalid', 'parent', 'reevaluate'])
def test_declared_context_cannot_be_bypassed(tmp_path, case):
    r = a_record(tmp_path)
    proof = r['io_hold_parent_receipt'] = receipt(r)
    policy = r['io_hold']
    (tmp_path / 'budget.json').write_text(json.dumps(dict(type='fb', die=policy['die'], io_hold=dict(
        plan_sha256=policy['plan_sha256'], mode='sender_min', requires_parent=True))))
    ctx = tmp_path / 'sdc_lint.json'
    ctx.write_text(json.dumps(dict(hold_in_min_ports_ps={'x_i': 12.5, 'z_i': 12.5})))
    r['inputs']['kit'] = str(tmp_path)
    signoff.evaluate(r)
    assert r['release_qualified'] is True
    policy['input_ports'].remove('z_i')
    proof['ports'] = [row for row in proof['ports'] if row['bus'] != 'z_i']
    proof['counts']['a_ports'] = proof['counts']['pass'] = len(proof['ports'])
    if case in ('stale', 'dangling'):
        old = tmp_path / 'old.json'
        r['inputs']['sdc_lint_ctx'] = str(old)
        if case == 'stale':
            old.write_text(json.dumps(dict(hold_in_min_ports_ps={'x_i': 12.5})))
    elif case == 'parent':
        donor = tmp_path / 'donor'
        donor.mkdir()
        ctx.rename(donor / ctx.name)
        r['inputs']['kit_ctx_parent'] = str(donor)
    elif case == 'invalid':
        ctx.write_text('[]')
    elif case in ('deleted', 'reevaluate'):
        ctx.unlink()
        if case == 'reevaluate':
            del r['io_hold'], r['io_hold_parent_receipt']
    signoff.evaluate(r)
    assert r['verdict'] == 'SIGNED' and not r['release_qualified']


@pytest.mark.parametrize('field,bad', [
    ('hold_ff_ps', 1e42), ('sender_netlist_sha256', '0'*64), ('pin_sha256_TT', 'e'*64),
    ('worst_from', True), ('setup_worst_to', None), ('src', ''), ('dst', ' '),
])
def test_receipt_view_endpoints_and_pins_are_evidence(tmp_path, field, bad):
    r = a_record(tmp_path)
    proof = r['io_hold_parent_receipt'] = receipt(r)
    proof['ports'][0][field] = bad
    signoff.evaluate(r)
    assert r['verdict'] == 'SIGNED' and not r['release_qualified']


def test_aggregate_tns_can_exceed_the_single_path_infinity_cutoff():
    sta = _sta(2)
    sta['corners']['TT']['seams']['pfa->pfb/x_i']['max'].update(worst=-30000, tns=-1100000, neg=277)
    assert parent.check(_plan('sender_min'), sta)['verdict'] == 'FAIL'
