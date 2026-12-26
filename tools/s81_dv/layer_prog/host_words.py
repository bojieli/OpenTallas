"""Host words that must not reach a die twice.

check(items) takes what one die gets, in the order it is sent, from its reset on:
  int                                 host word {class 2, data 512, valid 1} (dv_layer_compile.host_word)
  ('KS', descriptor[, job])           start of a job; job names it for RESULT, default the descriptor
  ('RESULT', job)                     the host has seen the RESULT of this job (type 2 in the word, see host_order.py)
  ('RESULT', None)                    nobody states which RESULTs the host has seen: refused as soon as a load word meets a started job
  ('LOAD' | 'BODY' | 'COMMIT', id)    the three frames of an identity set
A row number, template number or length that seqhost does not hold is refused as well.  Refused words raise ValueError; what nobody has measured comes back as a gap.

What a second word does was simulated by S81-RTL-MAIN on the seqhost source, 26 Dec 2026 (T29 switches, second word 2 clocks later):
  SEAL (0x10, part 3, bit 25)     the programme is never accepted, sticky fault code 1                   refused
  data header (class 1)           one data block is missing, no fault                                    refused by count
  data (class 2)                  most of the load is lost, fault                                        refused by count
  KS                              the job starts twice (read, not simulated)                             refused
  G unit row (0x14)               passed on twice, effect unknown                                        refused
  length 0x11, BEGIN and rows 0x10, templates 0x13    nothing                                            allowed
  load word while a job runs      programme: later starts give no commands, sticky fault; template: the running job issues
                                  wrong commands; G unit row and length: fault (read)                    refused
  SEAL alone after all jobs       sealed again, next start right, no fault                               refused: never needed
  whole programme after all jobs  accepted, no fault, commands right (3 seeds)                           allowed
  16 templates, one row, SEAL     accepted, no fault, commands right (3 seeds)                           allowed: no BEGIN needed, it would drop all rows
  template missing or old         wrong commands, no fault: a start for another job needs every template its rows name, sent since the start before
Record: S81-RTL-MAIN/s81-second-programme-1226.tgz, sha256 89926e51423f, on the evidence hub.  He ran seqhost alone.
A second identity set without a reset was measured on the loader chain of three dies, without seqhost and slices (s81-host-order-1226.tgz,
ba40e42c4506): taken once the counter of the die has passed the PREV date of the old set + 3 and no job runs, refused with a loader fault before.
A second slot table was not measured.
Row numbers above 127, simulated on the seqhost source, 3 seeds: 128, 256 and 896 overwrite row 0, 6 of 6 jobs get a wrong command, no fault.
Full layer programmes do not run from seqhost yet: L0, L2, L14 and L20 have 925 to 1,245 rows, seqhost holds 128.  split_jobs cuts them into parts but
keeps the old dates, so each part starts before the one before it has ended, and a load word during a job is fault code 1.
A job is over when the host has seen its RESULT.  That proves that its h messages have left, not that seqhost has issued its last row: gap.  The parts
of a split position share one RESULT, so nothing shows the end of a part before the next part is loaded: gap.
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
ROWS = 128                                              # rows and templates seqhost holds
TEMPLATE_ENGINES = (0, 1, 2)                            # N, S, G unit: arg[6:0] of the row names the template
SECOND_IDENTITY = 'host_words_second_identity_set_not_measured_with_seqhost'
G_ROW_AGAIN = 'host_words_g_unit_row_set_again_after_a_start_not_measured'
SPLIT = 'host_words_end_of_a_part_of_a_split_position_not_observable'
LAST_ROW = 'host_words_last_row_issued_before_the_result_not_shown'
NO_RULE = 'host_words_repeated_word_without_a_rule'


def check(items):
    items = list(items)
    gaps = []
    coming, job = [], None                                  # the job started next, per item
    for x in reversed(items):
        if type(x) is tuple and x and x[0] == 'KS':
            job = x[-1]
        coming.append(job)
    coming.reverse()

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
    def load(i):
        if not started:
            return
        rest = running - {coming[i]}
        if rest:
            stop(i, f'load word while {len(rest)} started jobs are not over' + ('' if stated else ', no RESULT stated'))
        gap(SPLIT if coming[i] in running else LAST_ROW, i)
    part, ident = 0, None                                   # identity set: next frame expected, identity of the last set
    sealed, started, last_ks = False, False, None           # since the last KS / ever / since the last SEAL
    rows, old_rows, other = set(), set(), set()
    valid, length = False, None                             # a sealed programme is there / last length word
    mu = []                                                 # 0x15 and 0x16 words before the first start
    over = set()
    cells, fresh, held = {}, set(), set()                   # row parts in the die / templates sent since the last start / for the running job
    running, stated, begun = set(), True, False             # jobs without RESULT / RESULTs are stated / BEGIN or row since the last SEAL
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
                    gap(SECOND_IDENTITY, i)
                ident = x[1]
            part = (part + 1) % 3
            continue
        if part:
            stop(i, f'identity set is interrupted, {SET[part]} expected')
        if type(x) is tuple and len(x) == 2 and x[0] == 'RESULT':
            if x[1] is None:
                stated = False
            elif x[1] not in running and x[1] not in over:
                stop(i, 'RESULT of a job that was not started')
            else:
                running.discard(x[1])
                over.add(x[1])
            continue
        if type(x) is tuple and len(x) in (2, 3) and x[0] == 'KS':
            if waiting:
                stop(i, f'job starts while {sum(waiting)} data words of {len(waiting)} headers are missing')
            if not valid:
                stop(i, 'job starts without a sealed programme')
            if mu and not started:
                slots(i)
            if last_ks is not None and x[1] in last_ks:
                stop(i, 'the same job is started twice')
            held = held | fresh if x[-1] in running else fresh      # a part of the same job keeps the templates of the parts before
            fresh = set()
            named = {cells[r, 0] & 127 for r in range(length or 0)
                     if (r, 0) in cells and (cells[r, 0] >> 24 & 3 | (cells.get((r, 1), 0) & 3) << 2) in TEMPLATE_ENGINES}
            if named - held:
                stop(i, f'job starts without its templates {sorted(named - held)[:16]}, not sent since the job before')
            last_ks = (last_ks or set()) | {x[1]}
            started, sealed = True, False
            stated = True
            running.add(x[-1])
            over.discard(x[-1])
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
            if op in (0x10, 0x11, 0x13, 0x14):
                load(i)
            if op == 0x10 and data >> 96 >= ROWS or op == 0x13 and data >> 8 & 255 >= ROWS:
                stop(i, f'seqhost holds {ROWS} rows and templates, a higher number overwrites another one')
            if op == 0x11 and not 0 < data >> 32 <= ROWS:
                stop(i, f'programme of {data >> 32} rows, seqhost holds {ROWS}')
            if op == 0x10 and (data >> 57) & 7 == 7:        # value [27:26] = 3 and bit 25: SEAL
                if sealed:
                    stop(i, 'second SEAL, the programme would never be accepted')
                if started and not begun:
                    stop(i, 'SEAL without a new BEGIN or row')
                sealed, valid, begun, last_ks = True, True, False, None
            elif op == 0x10:
                if sealed:
                    stop(i, 'BEGIN or row after the SEAL takes the seal away')
                valid = False
                begun = True
                if (data >> 58) & 3 != 3:
                    cells[data >> 96, data >> 58 & 3] = data >> 32 & (1 << 26) - 1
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
            elif op == 0x13:
                fresh.add(data >> 8 & 127)
            else:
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
