"""Check that both raw reset taps come from the same source at the same depth."""
import json
import re
from pathlib import Path

rtl = Path('source_r.sv').read_text()
relay = re.compile(r'ot_dp_rrelay (u_rrl_\d+) \(\.clk\(clk\), '
                   r'\.d\((\w+)\), \.q\((\w+)\)\);')
drivers = {sink: (instance, source) for instance, source, sink in relay.findall(rtl)}

def trace(net):
    path = []
    while net in drivers:
        instance, net = drivers[net]
        if instance in path:
            raise ValueError('reset relay cycle')
        path.append(instance)
    return net, path

old = 'rst_rl_5'
new = 'rst_rl_125'
old_root, old_path = trace(old)
new_root, new_path = trace(new)
assert old_root == new_root == 'rst_root_n'
assert len(old_path) == len(new_path) == 6
src = f'u_cland_origin_rst (.clk(clk), .d({old}), .q(cland_origin_reset))'
dst = f'u_cland_origin_rst (.clk(clk), .d({new}), .q(cland_origin_reset))'
assert rtl.count(src) == 1
Path('candidate_r.sv').write_text(rtl.replace(src, dst))
result = {'source': old_root, 'cycles': len(old_path),
          'original_relays': old_path, 'candidate_relays': new_path,
          'sink': 'u_cland_origin_rst'}
Path('reset_witness.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(result))
