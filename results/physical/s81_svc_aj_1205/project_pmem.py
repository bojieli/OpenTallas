"""Project dual read-hold skid slots onto a private, unsynthesized t1 kit."""
from pathlib import Path
import argparse
import hashlib
import json

HERE = Path(__file__).resolve().parent
ROW = 'svc_hi_dsdv_svc_rs__t1'
PARENT = 'u_bound.g_u_rsv_u_att_u_a_pmem_capture'


def project(kit):
    if list(kit.glob('run/results/asap7/*/base/1_*.odb')):
        raise ValueError('projection requires a new input kit')
    helper = kit / 'rtl/ot_t7_pmem_capture_v2.sv'
    if hashlib.sha256(helper.read_bytes()).hexdigest() != '131c60c4ca103062b592459c14b57c7716e87536f4d91897f250c6c7e3eaed97':
        raise ValueError('source memory integration differs from the pinned t1 kit')
    plan_path = kit / 'kit_plan.json'
    plan = json.loads(plan_path.read_text())
    form = plan['partition_types'][ROW]
    assert form['outline_um'] == [898.56, 2911.68]
    placement = (kit / 'macro_place.tcl').read_text()
    pdn = (kit / 'pdn.tcl').read_text()
    children = []
    changed = []
    for child in form['contents']:
        old = child['inst']
        if not old.startswith(PARENT + '.'):
            children.append(child)
            continue
        assert child['module'] == 'ot_sram_1r1w_256x256_m1_r0c0' and child['orient'] == 'R0'
        bank, slc = [int(x.split('[')[1][:-1]) for x in old.split('.')[-3:-1]]
        old_place = old.replace('[', r'\[').replace(']', r'\]')
        old_pdn = old_place.replace('.', r'\.').replace(r'\[', r'\\\[').replace(r'\]', r'\\\]')
        line, = [l for l in placement.splitlines() if '-macro_name {' + old_place + '}' in l]
        pdn_token = '{^' + old_pdn + '$}'
        assert pdn.count(pdn_token) == 1
        new_lines, new_pdn = [], []
        for slot in (0, 1):
            index = 2 * (2 * bank + slc) + slot
            name = f'{PARENT}.g_slot[{slot}].g_bank[{bank}].g_slice[{slc}].ram'
            x, y = round(43.2 + 103.68 * index, 4), 2844.732
            escaped = name.replace('[', r'\[').replace(']', r'\]')
            regex = escaped.replace('.', r'\.').replace(r'\[', r'\\\[').replace(r'\]', r'\\\]')
            children.append(dict(child, inst=name, origin_um=[x, y]))
            changed.append((name, x, y, *child['outline_um']))
            new_lines.append(f'place_macro -macro_name {{{escaped}}} -location {{{x:.4f} {y:.4f}}} -orientation R0 -exact')
            new_pdn.append('{^' + regex + '$}')
        placement = placement.replace(line, '\n'.join(new_lines))
        pdn = pdn.replace(pdn_token, ' '.join(new_pdn))
    assert len(changed) == 8 and len(children) == len(form['contents']) + 4
    for name, x, y, w, h in changed:
        assert 0 < x < x + w < form['outline_um'][0] and 0 < y < y + h < form['outline_um'][1]
        for c in children + form['hard_cores']:
            if c['inst'] == name:
                continue
            (a,b), (cw,ch) = c['origin_um'], c['outline_um']
            assert x+w <= a or a+cw <= x or y+h <= b or b+ch <= y, (name,c['inst'])
    form['contents'] = children
    rtl = (HERE / 'ot_t7_pmem_slots.sv').read_text().replace('module ot_t7_pmem_slots (','module ot_t7_pmem_capture_v2 (')
    for path, text in [(helper, rtl), (kit/'macro_place.tcl',placement), (kit/'pdn.tcl',pdn),
                       (plan_path, json.dumps(plan, separators=(',', ':'))+'\n')]:
        temp = path.with_suffix(path.suffix + '.aj_new')
        temp.write_text(text)
        temp.replace(path)
    return changed


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('kit', type=Path)
    print(json.dumps(project(p.parse_args().kit), indent=2))
