"""S81 first start after reset: a boot programme is refused if its first word or first job can reach a block that is not ready.

Blocks leave reset at different clocks, and a word that crosses the die before the START wave has passed is lost without a
fault.  After START the lanes still give out power-up values until they have run empty.  The dates come from a record made
for the selected physical plan:
  schema 'opentallas.s81.first_start.v1', physical_plan_fingerprint,
  clocks after the release of the die's reset pin: host_release (block with the boot loader), last_release (last block to
  leave reset), last_start (last block the START wave reaches), and ring_empty: clocks from START until the lanes are empty,
  sources [{file, sha256}, ..]: the reset / START trace and the lane measurement, paths relative to the record.
The loader counts its dates from its own release: boot header at boot_header_edge, body 4 later, and there its epoch counter
is set to local_epoch_at_config_body_capture; the KS header comes at KS edge of that counter."""
import hashlib
import json
from pathlib import Path

SCHEMA = 'opentallas.s81.first_start.v1'
CLOCKS = ('host_release', 'last_release', 'last_start', 'ring_empty')
RESET_MARGIN = 10       # an index reader needs 6 clocks between its own release and a job header at its port, 8 with RSX 2 without stages (all stages of t2: 6)
FIRST_WORD = 9000       # COORD 12-26: no word from the host side before this clock, and none before the last START + AFTER_START;
AFTER_START = 2900      # the last START comes up to about 6,100 clocks after the reset pin release
EDGE = 1                # the loader's own reset synchroniser is not simulated against the trace: one clock either way


def load(path, fingerprint):
    """the record as dict; ValueError if it is missing, incomplete or belongs to another plan"""
    if not path:
        raise ValueError('first_start_record missing: without the START dates of the bound plan no first start can be checked')
    path = Path(path)
    try:
        r = json.loads(path.read_text())
    except (OSError, ValueError) as e:
        raise ValueError(f'first start record not readable: {e}')
    if not isinstance(r, dict) or r.get('schema') != SCHEMA:
        raise ValueError(f'{path}: no record of schema {SCHEMA}')
    if not fingerprint or r.get('physical_plan_fingerprint') != fingerprint:
        raise ValueError(f'{path}: made for plan {r.get("physical_plan_fingerprint")}, selected is {fingerprint}')
    for k in CLOCKS:
        if type(r.get(k)) is not int or r[k] < 1:
            raise ValueError(f'{path}: {k} {r.get(k)!r} is not a clock count')
    if not r['host_release'] <= r['last_release'] <= r['last_start']:
        raise ValueError(f'{path}: needs host_release <= last_release <= last_start')
    src = r.get('sources')
    if not isinstance(src, list) or not src:
        raise ValueError(f'{path}: no sources')
    for s in src:
        f = path.parent / str(s.get('file')) if isinstance(s, dict) else path.parent / 'nix'
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest() != s.get('sha256'):
            raise ValueError(f'{path}: source {s!r} missing or changed')
    return r


def check(r, booking):
    """dates of one job's boot frame, HOST words and start against the record; ValueError if one is too early"""
    try:
        book = booking['hbc_book']
        h, epoch = book['boot_header_edge'], book['local_epoch_at_config_body_capture']
        ks = booking['ks_slots']['receiver_edge']
        host = [s['receiver_header_edge'] for s in booking.get('host_slots', [])]
    except (KeyError, TypeError) as e:
        raise ValueError(f'first start: booking without boot, KS or HOST date ({e})')
    if any(type(x) is not int or x < 0 for x in (h, epoch, ks, *host)):
        raise ValueError('first start: boot, KS and HOST dates must be clock counts')
    body = r['host_release'] + h + 4
    dates = dict(boot_header=r['host_release'] + h, start=body + ks - epoch)
    if host:
        dates['first_host_word'] = body + min(host) - epoch
    empty = r['last_start'] + r['ring_empty']
    word = max(FIRST_WORD, r['last_start'] + AFTER_START)
    need = dict(boot_header=word, first_host_word=word, start=max(empty, r['last_release'] + RESET_MARGIN) + EDGE)
    for k, d in dates.items():
        if d < need[k]:
            raise ValueError(f'{k} at clock {d} after the reset pin release, earliest allowed {need[k]} '
                             f'(last START {r["last_start"]}, lanes empty {empty}, last reset release {r["last_release"]})')
    return dict(dates, earliest={k: need[k] for k in dates})
