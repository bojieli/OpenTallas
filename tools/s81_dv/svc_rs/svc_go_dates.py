#!/usr/bin/env python3
"""SVC-SCHED (12-03): send dates that make the two svc entries' q words (GO included) arrive together, from bind data.

usage: svc_go_dates.py BIND_DIR [--json OUT]
The compiler (lower_svc) dates every q word once, at BOTH entries' q pins.  The producers are slice sends: u_s_3S -> u_rsv_05 (W)
and u_s_4S -> u_rsv_11 (E).  Per half: lane = landed stages of the q word in bus_groups.json; split = 1 when the lane starts at a
dsdv_idx_bsplit (u_bs.o_s, one registered stage between the slice's xr bo flop and the lane).  A q word that must be at the entry
q pin at date t leaves the producer's xr bo flop at t - lane - split (+ constants common to both).  NOT covered: each slice's own
CTL delivery age and CTL -> bo latency; the producer programme that places those sends does not exist yet (QF_PRODUCER_GAP).
This is NOT the authenticated GO receipt svc_arrival_check asks for."""
import argparse
import json
import re
import sys
from pathlib import Path

ENTRY = {'W': ('u_rsv_05', 'u_s_3S'), 'E': ('u_rsv_11', 'u_s_4S')}


def q_paths(bus):
    got = {h: set() for h in ENTRY}
    for g in bus['landing']:
        for h, (entry, prod) in ENTRY.items():
            if not g['sink'].startswith(entry + '.') or not g['sink'].endswith('u_program'):
                continue
            for m in g['members']:
                if m['source'].startswith('u_s_'):
                    if not m['source'].startswith(prod + '.'):
                        raise ValueError(f"{entry}: q driven by {m['source']}, expected {prod}")
                    got[h].add((m['landed_stages'], 1 if re.search(r'\.u_bs\.o_s$', m['source']) else 0, m['source']))
    out = {}
    for h, s in got.items():
        if len(s) != 1:
            raise ValueError(f'{h} q word missing or torn: {sorted(s)}')
        lane, split, src = s.pop()
        out[h] = dict(lane=lane, split=split, source=src)
    return out


def send_offsets(paths):
    """cycles BEFORE the common q-pin date at which each producer's xr bo flop must launch (common terms dropped)"""
    return {h: p['lane'] + p['split'] for h, p in paths.items()}


def arrivals(paths, send):
    return {h: send[h] + paths[h]['split'] + paths[h]['lane'] for h in paths}


def report(bus):
    p = q_paths(bus)
    off = send_offsets(p)
    return dict(paths=p, send_before_q_pin=off, w_send_after_e=off['E'] - off['W'],
                lane_only_w_after_e=p['E']['lane'] - p['W']['lane'],
                not_covered=['per-producer CTL delivery age', 'per-producer CTL -> xr bo latency', 'producer programme'])


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('bind_dir', type=Path)
    ap.add_argument('--json', type=Path)
    a = ap.parse_args(argv)
    r = report(json.loads((a.bind_dir / 'bus_groups.json').read_text()))
    if a.json:
        a.json.write_text(json.dumps(r, indent=1) + '\n')
    print(json.dumps(r))
    return 0


if __name__ == '__main__':
    sys.exit(main())
