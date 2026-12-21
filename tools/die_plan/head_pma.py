"""Add the C147 HEAD digital PMA boundary to a private plan.

Set OT_DIE_SPOTS_DIR to the private EI24 reservations.
Run after head_wave_root.py with INPUT OUTPUT next to one another. Use
the resulting plan only for an hd_serdes trial. Retain INPUT to revert.
The analog body beyond the digital pads is outside this model.
"""
import argparse
import copy
import hashlib
import json
from pathlib import Path

import die_bays
import gen_phys
import pad_clock
import schema

TYPE = 'hd_serdes'
REPO = Path(__file__).resolve().parents[2]
RTL = {
    'rtl/dsrom_sys/s81_head/ot_s81hd_serdes_link.sv':
        '3660ee05cc705888850e758bf5637abf21a352f4a448f907647dfb5a7b69067f',
    'rtl/dsrom_sys/s81_link/ot_pdie_serdes.sv':
        'a4c5b004473800fa61989b05044080c69a23542323d76a72eb4d5eaee0cbfe37',
}
# M7 rectangles in nm shared by the two signed DEFs hd_serdes__ax_3c080a4803
# and hd_serdes__ax_e1f049cb58. The lock pad in those revisions has no C147
# RTL port. Never delete a declared lock or drive it with a constant.
TX = (1148000, 1150048, 1152096, 1154144, 1156192, 1158240, 1160288, 1162528, 1164576,
      1166880, 1168928, 1171168, 1173216, 1175520, 1177568, 1179808, 1181856)
RX = (2084000, 2081760, 2079712, 2077472, 2075424, 2073120, 2071072, 2068832, 2066784,
      2064480, 2062432, 2060192, 2058144, 2055840, 2053792, 2051552, 2049504)
ROWS = (104400,) + tuple(107280 + 4320 * (i // 2) + 1440 * (i % 2) for i in range(32))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def validate_pg(plan, sites):
    """Static PG screen only. Routed PG connectivity still needs the final ODB."""
    domains = gen_phys.phy_pg_domains(plan, TYPE)
    require(len(domains) == 1 and domains[0][1:] ==
            ('VDDPHY', 'VSS', [0.0, 150.0, 2885.76, 1226.88], []), 'unexpected PHY domain')
    t = plan.types[TYPE]
    area = gen_phys.kit_core_area(t)
    require(t.get('pg_die_phase') is True and area[0] == 4.32, 'unexpected CORE grid origin')
    pdn = gen_phys.pdn_die_phase(gen_phys.phy_pg_pdn(plan, TYPE, domains, []), area)
    stripe = '-layer {M7} -width {0.288} -spacing {0.096} -pitch {8.64} -offset {8.448}'
    require(pdn.count(stripe) == 2, 'changed M7 PG grid')
    # pdngen offsets the CORE stripes from x=4.32 and the PHY stripes
    # from x=0. The 8.448 offset gives distinct phases in the two domains.
    for x, y, half_width, half_height in sites:
        require(abs(y - 150000) > half_height, 'pad crosses supply boundary')
        origin = 4320 if y < 150000 else 0
        gap = min(abs((x - origin - center + 4320) % 8640 - 4320)
                  for center in (8448, 8832)) - 144 - half_width
        require(gap >= 88, f'M7 pad too close to supply at {x} nm')


def build(doc, path):
    result = copy.deepcopy(doc)
    t = result['partition_types'][TYPE]
    require(result['die']['name'] == 's81_head' and result['die']['period_ps'] == 833,
            'expected 833 ps HEAD')
    require(all(p['name'] != 'pma_lock' for p in t['pads']), 'incompatible PMA lock interface')
    encoded = json.dumps(t, sort_keys=True, separators=(',', ':')).encode()
    require(hashlib.sha256(encoded).hexdigest() ==
            '67edbb266861ed9d693716bfc68b5bce62ec9444554081895c040b67795cdc10',
            'expected original C147 SerDes mapping')
    for file, expected in RTL.items():
        require(hashlib.sha256((REPO / file).read_bytes()).hexdigest() == expected,
                f'unreviewed clock or reset RTL in {file}')

    t['pg_die_phase'] = True
    t['die_spots_sha256'] = '034dbda97871b8cbe56ee996b249780bc37df8ed3b6776399ceb4ec9f3686062'
    t['phy_pg_offmodel'] = ('Digital interface at PMA pads. Retain the VDDPHY region, straps and '
                            'blockage. Analog circuitry beyond the pad boundary is excluded.')
    pads = {p['name']: p for p in t['pads']}
    for name, xs, ys in [('pma_rx', RX, ROWS[1:]), ('pma_tx', TX, ROWS[:-1])]:
        pads[name].update(layer='M7', sites_um=[[x / 1000, y / 1000] for y in ys for x in xs])

    rx = ('ot_pdie_serdes.sv captures pma_rx in u_prx on pma_rck. The eight-entry u_rm FIFO '
          'synchronizes Gray pointers across domains. lk_s and uf_s synchronize status. '
          'rs_r releases receive reset on the recovered clock.')
    tx = 'ot_pdie_serdes.sv clocks u_ptx from clk and assigns pma_tck directly from clk.'
    t['clock']['pad_clock'] = {'pins': [
        dict(name='pma_rck', dir='in', period_ps=833, layer='M7', xy_um=[2090.976, 148.32],
             source='HEAD l48sd recovered PMA clock at the nominal die period',
             cdc='synchronized', cdc_evidence=rx,
             data_inputs=[dict(port='pma_rx', max_ps=166.6, min_ps=-90,
                               evidence=rx + ' HEAD source-clock budget per c5dcefaa8a.')]),
        dict(name='pma_tck', dir='out', period_ps=833, layer='M7', xy_um=[1114.656, 148.32],
             source=tx, source_clock_port='clk',
             data_outputs=[dict(port='pma_tx', max_ps=166.6, min_ps=0,
                                evidence=tx + ' Preserve C147 output delays.')]),
    ]}
    plan = schema.Plan(result, str(path))
    actual = gen_phys.signal_pad_sites(plan, TYPE)
    require(len(actual) == 1088, 'incomplete data pad placement')
    sites = []
    for name, i, _, x, y in actual:
        require([x, y] == pads[name]['sites_um'][i], 'off-track data pad')
        sites.append((round(x * 1000), round(y * 1000), 24, 240))
    pad_clock.io_tcl(plan, TYPE)  # Check clock roles, source, periods and exact tracks.
    for pin in t['clock']['pad_clock']['pins']:
        x, y = pin['xy_um']
        sites.append((round(x * 1000), round(y * 1000), 96, 96))
    validate_pg(plan, sites)
    return result


def write(plan, output):
    require(plan.resolve().parent == output.parent.resolve(), 'keep the source plan directory')
    if output.exists():
        raise FileExistsError(output)
    trial = build(json.loads(plan.read_text()), plan.resolve())
    gen_phys.check_die_spots(trial['partition_types'][TYPE], die_bays.spot_list('s81_head', TYPE))
    data = json.dumps(trial, indent=2)
    out = output.open('x')
    try:
        with out:
            out.write(data + '\n')
    except BaseException:
        output.unlink(missing_ok=True)
        raise


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('plan', type=Path)
    parser.add_argument('output', type=Path)
    args = parser.parse_args()
    write(args.plan, args.output)
