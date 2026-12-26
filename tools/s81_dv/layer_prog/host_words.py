"""Host words that must not reach a die twice.

check(items) takes what one die gets, in the order it is sent, from its reset on:
  int                                 host word {class 2, data 512, valid 1} (dv_layer_compile.host_word)
  ('KS', descriptor)                  start of a job
  ('LOAD' | 'BODY' | 'COMMIT', id)    the three frames of an identity set
Refused words raise ValueError; what nobody has measured comes back as a gap.

What a second word does was simulated by S81-RTL-MAIN on the seqhost source, 26 Dec 2026 (T29 switches, second word 2 clocks later):
  SEAL (0x10, part 3, bit 25)     the programme is never accepted, no fault                              refused
  data header (class 1)           one data block is missing, no fault                                    refused by count
  data (class 2)                  most of the load is lost, fault                                        refused by count
  KS                              the job starts twice (read, not simulated)                             refused
  G unit row (0x14)               passed on twice, effect unknown                                        refused
  length 0x11, BEGIN and rows 0x10, templates 0x13    nothing                                            allowed
Data is counted, never compared: two blocks can be equal.  A header states its data words in bits [255:240]; up to 4 headers may wait for their data
(ot_hdc_kv_ingest, DQ).  A header that is sent again with all its data is a new load.

Read in the source, not simulated:
  BEGIN or a row after the SEAL   takes the seal away again; a job that starts then is refused (ot_dsdv_walk_issue)                refused
  another length after the SEAL   the same                                                                                       refused
  slot gap (0x15, bit 24 = 0)     every word adds a slot, all later slots shift, no fault as long as at most 47 are there          refused by count
  return time (0x15, bit 24 = 1)  nothing if equal                                                                               refused
  event words (0x16)              nothing directly after the first; later they change the event selected last                      refused
  0x15, 0x16 after the first start    ignored, fault                                                                               refused
Equal slot gaps are normal, so the table is judged as a whole: native_mu_calendar.decode_initialization wants every slot to have its attributes."""
from collections import deque

from layer_prog.native_mu_calendar import decode_initialization

SET = ('LOAD', 'BODY', 'COMMIT')
HEADERS_AHEAD = 4
SECOND_PROGRAMME = 'host_words_second_programme_without_reset_not_measured'
G_ROW_AGAIN = 'host_words_g_unit_row_set_again_after_a_start_not_measured'
NO_RULE = 'host_words_repeated_word_without_a_rule'


def check(items):
    gaps = []

    def stop(i, text):
        raise ValueError(f'HOST_WORDS: item {i}: {text}')

    def gap(cause, i):
        if cause not in {g['cause'] for g in gaps}:
            gaps.append(dict(cause=cause, item=i))
    def slots(i):
        try:
            decode_initialization(mu)
        except ValueError as e:
            stop(i, f'slot table: {e}')
    part, ident = 0, None                                   # identity set: next frame expected, identity of the last set
    sealed, started, last_ks = False, False, None           # since the last KS / ever / since the last SEAL
    rows, old_rows, other = set(), set(), set()
    valid, length = False, None                             # a sealed programme is there / last length word
    mu = []                                                 # 0x15 and 0x16 words before the first start
    waiting = deque()                                       # data words still to come, per header
    n = 0
    for i, x in enumerate(items):
        n = i + 1
        if type(x) is tuple and len(x) == 2 and x[0] in SET:
            if x[0] != SET[part] or (part and x[1] != ident):
                stop(i, f'{x[0]} outside a whole identity set LOAD, BODY, COMMIT')
            if part == 0:
                if ident is not None and x[1] != ident:
                    if not started:
                        stop(i, 'second identity before the first programme was started')
                    gap(SECOND_PROGRAMME, i)
                ident = x[1]
            part = (part + 1) % 3
            continue
        if part:
            stop(i, f'identity set is interrupted, {SET[part]} expected')
        if type(x) is tuple and len(x) == 2 and x[0] == 'KS':
            if waiting:
                stop(i, f'job starts while {sum(waiting)} data words of {len(waiting)} headers are missing')
            if not valid:
                stop(i, 'job starts without a sealed programme')
            if mu and not started:
                slots(i)
            if last_ks is not None and x[1] in last_ks:
                stop(i, 'the same job is started twice')
            last_ks = (last_ks or set()) | {x[1]}
            started, sealed = True, False
            old_rows |= rows
            rows = set()
            continue
        if type(x) is not int or not 0 <= x < 1 << 515 or not x & 1:
            stop(i, 'no valid host word')
        cls, data = x >> 513, (x >> 1) & ((1 << 512) - 1)
        if cls == 1:
            mode, count = data & 15, (data >> 240) & 0xffff
            if mode not in (0, 2, 3) or not count:
                stop(i, f'data header with mode {mode} and {count} data words')
            if len(waiting) == HEADERS_AHEAD:
                stop(i, f'more than {HEADERS_AHEAD} data headers wait for their data')
            waiting.append(count)
        elif cls == 2:
            if not waiting:
                stop(i, 'more data words than the headers state')
            waiting[0] -= 1
            if not waiting[0]:
                waiting.popleft()
        elif cls == 3:
            stop(i, 'host word of class 3')
        else:
            op = data & 255
            if op == 0x10 and (data >> 57) & 7 == 7:        # value [27:26] = 3 and bit 25: SEAL
                if sealed:
                    stop(i, 'second SEAL, the programme would never be accepted')
                if started:
                    gap(SECOND_PROGRAMME, i)
                sealed, valid, last_ks = True, True, None
            elif op == 0x10:
                if sealed:
                    stop(i, 'BEGIN or row after the SEAL takes the seal away')
                valid = False
            elif op == 0x11:
                if (data >> 32) & 255 != length:
                    if sealed:
                        stop(i, 'other length after the SEAL')
                    valid, length = False, (data >> 32) & 255
            elif op in (0x15, 0x16):
                if started:
                    stop(i, f'0x{op:02x} after the first start')
                mu.append(x)
            elif op == 0x14:
                row = (data >> 8) & 1023
                if row in rows:
                    stop(i, f'G unit row {row} is sent twice')
                if row in old_rows:
                    gap(G_ROW_AGAIN, i)
                rows.add(row)
            elif op != 0x13:
                if x in other:
                    gap(NO_RULE, i)
                other.add(x)
    if part:
        stop(n, f'identity set ends before {SET[part]}')
    if waiting:
        stop(n, f'{sum(waiting)} data words of {len(waiting)} headers are missing')
    if mu and not started:
        slots(n)
    return gaps
