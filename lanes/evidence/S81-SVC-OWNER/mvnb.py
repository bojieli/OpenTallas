"""mvnb.py BASE_GROWN OUT TYPE : minimal north cascade of partitions overlapped by the grown TYPE slot; die.outline_um height grown by the max top increase.
Read-only on the base; writes OUT and OUT.diff.json (exact partition position diff)."""
import json, sys
base, out, typ = sys.argv[1:4]
p = json.load(open(base)); pt = p['partition_types']; P = p['partitions']
def box(q, y=None):
    x, y0 = q['origin_um'][:2]
    if y is not None: y0 = y
    w, h = pt[q['type']]['outline_um'][:2]
    if q.get('orient', 'R0') in ('R90', 'R270', 'MXR90', 'MYR90'): w, h = h, w
    return [x, y0, x + w, y0 + h]
EPS = 1e-6
ov = lambda a, b: a[0] < b[2]-EPS and b[0] < a[2]-EPS and a[1] < b[3]-EPS and b[1] < a[3]-EPS
grown = [q for q in P if q['type'] == typ]
fixed = [box(q) for q in grown]
ynew = {}
others = sorted([q for q in P if q['type'] != typ], key=lambda q: q['origin_um'][1])
# anything already placed (not overlapping the grown slot) stays; process by y, push north when overlapping a final box
final = []  # (name, box)
for q in others:
    b = box(q); moved = False
    while True:
        hit = [f for f in fixed if ov(b, f)] + [f for n, f in final if ov(b, f)]
        if not hit: break
        top = max(f[3] for f in hit)
        d = top - b[1]; b = [b[0], b[1]+d, b[2], b[3]+d]; moved = True
    final.append((q['name'], b))
    if moved: ynew[q['name']] = b[1]
diff = []
byname = {q['name']: q for q in P}
for n, y in ynew.items():
    q = byname[n]; old = q['origin_um'][1]
    diff.append({'name': n, 'type': q['type'], 'x': q['origin_um'][0], 'y_old': old, 'y_new': round(y, 4), 'dy': round(y-old, 4)})
    q['origin_um'][1] = round(y, 4)
maxtop_old = max(box(q)[3] for q in json.load(open(base))['partitions'])
maxtop_new = max(box(q)[3] for q in P)
dh = maxtop_new - maxtop_old
o = p['die']['outline_um']
if dh > EPS: o[1] = round(o[1] + dh, 4)
json.dump(p, open(out, 'w'), separators=(',', ':'))
json.dump({'type': typ, 'moved': diff, 'maxtop_old': maxtop_old, 'maxtop_new': round(maxtop_new, 4), 'die_outline_new': o}, open(out + '.diff.json', 'w'), indent=1)
final_boxes = [b for n, b in final] + fixed
bad = sum(1 for i in range(len(final_boxes)) for j in range(i) if ov(final_boxes[i], final_boxes[j]))
print(typ, 'moved', len(diff), 'maxtop', maxtop_old, '->', round(maxtop_new, 4), 'die', o, 'overlaps', bad)
