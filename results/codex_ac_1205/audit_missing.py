from pathlib import Path
import re
def net_names(src):
    names, nets={},set()
    with Path(src).open() as f:
        for line in f:
            if line.startswith('*D_NET '):
                token=line.split()[1]
                nets.add(names.get(token,token).replace('\\',''))
            elif re.match(r'^\*\d+\s',line):
                key,name=line.strip().split(None,1)
                names[key]=name
    return nets
retained={x.replace('\\','') for x in Path('physically_routed.txt').read_text().splitlines()}
missing=net_names('seed_extracted.spef')-retained-net_names('guide_estimate.spef')
expected={r.split('\t')[1].replace('\\','') for r in Path('../exwide/failed_pins.tsv').read_text().splitlines()}
print('disconnected_only',len(missing),'candidate_singletons',len(expected),'unexpected',len(missing-expected),'extra',len(expected-missing))
assert missing==expected
