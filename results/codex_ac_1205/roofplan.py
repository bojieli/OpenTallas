from pathlib import Path
import collections
import hashlib
plans = []
regions = collections.Counter()
for line in Path('xmacro.tsv').read_text().splitlines():
    pin, net, driver, load, base = line.split('\t')
    x1, y1 = map(int, driver.split())
    x2, y2 = map(int, load.split())
    salt = int.from_bytes(hashlib.sha256(pin.encode()).digest()[:4], 'little')
    offset = 1500 + (salt % 12000)
    x = min((73440-offset, 289440+offset), key=lambda x: abs(x1-x)+abs(x2-x))
    # Spread the repeaters over a legal side bay. Avoid assigning all bits the same row.
    shift = ((salt >> 16) % 6001)-3000
    coords = [(x, round(y1+(y2-y1)*t)+shift) for t in (.27,.73)]
    plans.append((pin,net,' '.join(f'{x} {y}' for x,y in coords)))
    regions[int(base), x < 73440] += 1
assert len(plans) == len({p[0] for p in plans})
Path('roof.tsv').write_text(''.join('\t'.join(p)+'\n' for p in plans))
print(len(plans), sorted(regions.items()))
