"""Optional Gunit BF supply jog planner. Inputs are integer ASAP7 nanometers.

Use export OT_GUNIT_BF_PG = 1 in the D3 Gunit kit config.mk only.
A wide strap cannot cross the BF signal field. Find a single track M6 path
per missing via, preserving the existing special wires and direct landings.
The caller passes native obstacles, pins, straps and vias after pdngen.
"""
import hashlib
import sys
from bisect import bisect_left
from collections import Counter, defaultdict

MASTER = 'dsdv_gunit_l1f_bf'
RAILS = ('VDD', 'VSS')
WIDTH, HEIGHT = 432000, 216000
PITCH = 64
MARGINS = (120, 96, 80, 72)


def require(value, message):
    if not value:
        raise ValueError(message)


def blocked_rows(obstacles, paths, phase, margin):
    """One bit per distinct horizontal span. A set bit blocks a track.

    For each obstacle intersect the sets of paths starting before its
    right edge and ending after its left edge. Expand in y by clearance
    plus half the 32 nm wire width. A gap exactly at the limit is legal.
    """
    def prefixes(edge, sign):
        keys, masks = [], [0]
        for x, i in sorted((sign * span[edge], i) for i, span in enumerate(paths)):
            keys.append(x)
            masks.append(masks[-1] | (1 << i))
        return keys, masks

    left, lm = prefixes(0, 1)
    right, rm = prefixes(1, -1)
    rows = [0] * (HEIGHT // PITCH + 1)
    for x, y, X, Y in obstacles:
        mask = lm[bisect_left(left, X + margin)] & rm[bisect_left(right, margin - x)]
        if mask:
            start = (y - 16 - margin - phase) // PITCH + 1
            end = (Y + 16 + margin - phase - 1) // PITCH
            for k in range(max(0, start), min(len(rows), end + 1)):
                rows[k] |= mask
    return rows


def site(paths, margin, rows, indices, stripes, origin, pin):
    ox, oy = origin
    phase = (32 - oy) % PITCH
    _, net, x, y, X, Y = pin
    # Nearest M5 track on the D3 BF pin. The M5 via pad stays inside the pin.
    cx = (x + X) // 2 + 12
    require(cx % 48 == 24 and x <= cx - 12 and cx + 12 <= X, 'unexpected M5 pin phase')
    for sx, low, high, a, b in paths:
        mask = 1 << indices[a - ox, b - ox]
        bottom = max(low + 27, y + 400)
        top = min(high - 27, Y - 400)
        lo = (bottom - oy - phase + PITCH - 1) // PITCH
        hi = (top - oy - phase) // PITCH
        stops = sorted((v - margin - 16, V + margin + 16)
                       for u, v, U, V in stripes if U > a - margin and u < b + margin)
        j = 0
        for k in range(lo, hi + 1):
            if rows[k] & mask:
                continue
            center = oy + phase + k * PITCH
            while j < len(stops) and stops[j][1] <= center:
                j += 1
            if j < len(stops) and stops[j][0] < center:
                continue
            return net, cx, center, sx, a, b
    return None


def solve(missing, locations, m7, m6, obstacles, cuts):
    candidates, indices = {}, {}
    for pin in missing:
        inst, net, x, y, X, Y = pin
        ox, oy = locations[inst]
        cx = (x + X) // 2 + 12
        paths = candidates[pin] = []
        for sx, low, high in sorted(m7[net], key=lambda s: (abs(s[0] - cx), s))[:4]:
            a, b = min(cx - 23, sx - 27), max(cx + 23, sx + 27)
            if abs(sx - cx) < 132 or a < ox + 120 or b > ox + WIDTH - 120:
                continue
            indices.setdefault((a - ox, b - ox), len(indices))
            paths.append((sx, low, high, a, b))
    # Include V5 cuts as obstacles too. The cut projection is contained
    # in the M6 path, so a single clearance test protects both layers.
    blocked = obstacles + cuts
    stripes, plan, pending = m6.copy(), [], list(missing)
    for margin in MARGINS:
        if not pending:
            break
        per_phase = {}
        for pin in pending.copy():
            origin = locations[pin[0]]
            phase = (32 - origin[1]) % PITCH
            if phase not in per_phase:
                per_phase[phase] = blocked_rows(blocked, indices, phase, margin)
            route = site(candidates[pin], margin, per_phase[phase], indices, stripes, origin, pin)
            if route:
                _, _, center, _, a, b = route
                stripes.append((a, center - 16, b, center + 16))
                plan.append(route)
                pending.remove(pin)
    require(not pending, f'{len(pending)} BF rectangles have no clear jog')
    return plan


def geometry(lines):
    locations, obs, cuts, pins, m6 = {}, [], [], [], []
    m7, vias = defaultdict(list), defaultdict(list)
    identities = []
    done = False
    for line in lines:
        tag, *v = line.split()
        require(not done, 'extra data after END')
        if tag == 'BF':
            name, x, y = v
            require(name not in locations, 'duplicate BF')
            locations[name] = int(x), int(y)
        elif tag in ('OBS', 'CUT'):
            x, y, X, Y = map(int, v)
            require(0 <= x < X <= WIDTH and 0 <= y < Y <= HEIGHT, 'bad obstruction')
            (obs if tag == 'OBS' else cuts).append((x, y, X, Y))
        elif tag == 'I':
            identities.append(line.rstrip())
        elif tag == 'M':
            net, inst, master, term, disconnected, _, layer, *r = v
            if master == MASTER:
                identities.append(line.rstrip())
                require(inst in locations and layer == 'M5' and disconnected == '0'
                        and term == net and net in RAILS, 'wrong BF supply binding')
                ox, oy = locations[inst]
                x, y, X, Y = map(int, r)
                require(ox <= x < X <= ox + WIDTH and X - x == 120
                        and oy <= y < Y <= oy + HEIGHT, 'bad BF supply shape')
                pins.append((inst, net, x, y, X, Y))
        elif tag in ('W', 'V'):
            net, layer, *r = v
            require(net in RAILS, 'unexpected supply')
            if tag == 'V':
                upper = r.pop(0)
            x, y, X, Y = map(int, r)
            if tag == 'W' and layer == 'M7' and X - x >= 288 and Y - y >= 20000:
                center = (X + x) // 2
                if center % PITCH == 32:
                    m7[net].append((center, y, Y))
            if layer == 'M6' or (tag == 'V' and upper == 'M6'):
                if tag == 'V' and layer == 'M5':
                    vias[net, (x + X) // 2].append((x, y, X, Y))
                # Conservatively include the enclosing via box even where
                # the actual M6 pad is narrower. Drop distant vias to keep
                # candidate queries local to the four BF footprints.
                if tag == 'W' or any(x <= a + WIDTH and X >= a and y <= b + HEIGHT and Y >= b
                                     for a, b in locations.values()):
                    m6.append((x, y, X, Y))
        elif tag == 'END':
            done = True
        elif tag != 'T':
            raise ValueError(f'unexpected {tag}')
    require(done and len(locations) == 4 and len(set(locations.values())) == 4, 'expected four BF macros')
    require(len(obs) == 114820 and len(cuts) == 494, 'wrong BF obstruction counts')
    # Names, masters, supply-pin rectangles and net bindings in the native
    # dump. A different generated kit requires its own layout review.
    identity = hashlib.sha256('\n'.join(sorted(identities)).encode()).hexdigest()
    require(identity == '43be6cbf880edaea3b4a35fd8036d48f902e1395fadc863f66fbcadd4711be2d',
            'unreviewed Gunit instances or pin geometry')
    # Bind the trial to the reviewed active M6 obstructions and cut set.
    shapes = [' '.join((tag, *map(str, r))) for tag, group in (('OBS', obs), ('CUT', cuts)) for r in group]
    digest = hashlib.sha256('\n'.join(sorted(shapes)).encode()).hexdigest()
    require(digest == '7c3be56554a1ed9764950075c22326ca9f2311c325e8535c50d6569ba6895e96',
            'unreviewed BF geometry')
    require(set(locations.values()) == {(207468, 190092), (17388, 855228), (466668, 855228), (915948, 855228)},
            'unreviewed BF placement')
    counts = Counter((p[0], p[1]) for p in pins)
    require(len(set(pins)) == 784 and len(pins) == 784 and len(counts) == 8
            and set(counts.values()) == {98}, 'expected 98 independent M5 pins on each BF rail')
    require(m6 and all(m7[n] for n in RAILS), 'missing upper PG stripes')
    missing = []
    for pin in pins:
        inst, net, x, y, X, Y = pin
        if not any(x <= u and v >= y and U <= X and V <= Y
                   for offset in (0, 12)
                   for u, v, U, V in vias[net, (x + X) // 2 + offset]):
            missing.append(pin)
    return missing, locations, m7, m6, obs, cuts


def run(lines, verify):
    data = geometry(lines)
    if verify:
        require(not data[0], f'{len(data[0])} BF rectangles still need vias')
        print('VERIFIED 784')
        return
    require(len(data[0]) == 648, 'unreviewed initial BF landing count')
    jobs = solve(*data)
    for route in jobs:
        print(*route)
    print('END', len(jobs))


if __name__ == '__main__':
    require(sys.argv[1:] in (['plan'], ['verify']), 'expected plan or verify')
    run(sys.stdin, sys.argv[1] == 'verify')
