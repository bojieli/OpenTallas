"""Host words pass a die only while no job runs there: checked on the order in which the head sends, not on arrival dates.

A die sends a host frame on through the merge in front of its link sender (s_0N, pair A).  The merge has no queue, a ring word in the same clock
destroys both.  The clocks of two dies can differ, so no date tells when a frame arrives; but all frames of a rank leave the head in one stream.

What can meet a host frame at the merge of a die (link plan S81-LINK5, dv_mu_calendar.CIRCUITS): pair A of s_0N is a fixed circuit to the next
stage and carries the h messages of that die's own jobs, of every user.  Words of other dies end at pair B.  So all jobs of the die have to be over.

A job (user, position) is over when the head has sent its RESULT frame (type 9 with user and position, ot_s81hd_ctl_hsf0_static): the logits
need the h message of every stage and rank, so each has left its merge before.  This is an argument from the data flow, not a simulation.
  Every job that reaches the head gives one RESULT: positions of the prompt are passed on untouched, positions behind a rejected draft are held and
  sent later (ot_dsrom_mtp_seq).
  The host has to look at the word inside the frame: a DRAFT word leaves in the same frame type 9, with the position after the closed one, and ends
  no job.  RESULT has type 2 in bits [19:16] of the word, DRAFT 4.
  The RESULT carries the real position of the token, a booking only its index 0..5 in the programme: the host has to translate.
  A position split into several native jobs on a stage has one RESULT for all of them.  The same job booked twice is refused by pipeline_boot.py;
  a position that runs again after a rejected draft can therefore not be booked in one programme.
  With a fault a RESULT proves nothing (the sequencer sends a wrong position on and raises its fault).  The rule holds only while no fault bit is
  set, and loading has to stop when one is.  The head does not do that: hf_pop, which sends a host frame on, does not look at the faults, they only
  go to the host in the STATUS frame on another lane.

Rules, per rank, edges in the clock of the head of this rank (each rank has its own head die, so edges of two ranks are never compared):
  1  a frame for a farther die leaves the head only when every job started on a die it passes is over
  2  it leaves before the next KS of these dies (a KS starts the job there): the farthest die is started first
  3  the end of a job is stated, never derived from dates: after_results of a booking = [[user, position_index], ...] whose RESULT the host has
     waited for before the first frame of this booking.  Not stated, or stated without a job that still runs = stop
  4  a die passes nothing on before its first record set is complete (dsdv_hbc1_loader_id, item 4): the first COMMIT of every die on the way goes first
  5  one host word every 16 clocks: the body 4 after its header, 12 to the next frame.  The same holds between any two frames of a rank (LOAD,
     COMMIT, word, KS)
  6  the host sends KS behind the last host word of its job, in the same stream.  ks_slots['sent'] = 'behind_last_host_word' states it; a KS that is
     only a clock of the receiving die is no order = stop

No rule compares a date with a ring word: a host word that arrives a clock later than booked finds the merge as empty as one in time.

Measured by S81-RTL-MAIN over one hop at +-300 ppm, all frames equally far apart (s81-host-order-1226.tgz, sha256 ba40e42c4506, on the evidence hub):
the order is always kept, frames sent every 16 clocks arrive 15 apart or more, every 4 clocks 2 or more.  Not simulated: a body 4 clocks after its
header at the seqhost input (gap), more than one hop (gap for every die behind another one).  Nothing stops the loading on a fault: always a gap."""
import re

BODY_CAUSE = 'host_order_body_4_after_its_header_not_simulated_at_seqhost'
HOPS_CAUSE = 'host_order_frame_gap_after_more_than_one_hop_not_measured'
FAULT_CAUSE = 'host_order_no_stop_of_loading_on_a_fault'
FRAME, BODY = 16, 4                         # clocks from frame to frame, from a header to its body
KS_SENT = 'behind_last_host_word'


def _int(x):
    return type(x) is int and x >= 0


def _job(index, b, copy):
    """what the check needs of one booking, or the name of what is missing"""
    stage = re.fullmatch(r'S(\d{3})', str(b.get('stage')))
    load, ks = b.get('load_head_edges'), b['ks_slots'].get('head_edge')
    words = [e for s in b['host_slots'] for e in (s.get('head_header_edge'), s.get('head_body_edge'))]
    if b['ks_slots'].get('sent') != KS_SENT:
        raise ValueError(f'HOST_ORDER: job {index} does not state that the host sends KS behind the last host word (ks_slots sent = {KS_SENT})')
    if not stage:
        return 'stage_unknown'
    if not isinstance(load, (list, tuple)) or len(load) != 3 or not all(_int(e) for e in [*load, *words, ks]):
        return 'head_edges_missing'
    edges = [*load, *words, ks]
    if any(b2 <= a for a, b2 in zip(edges, edges[1:])):
        raise ValueError(f'HOST_ORDER: frames of job {index} do not leave the head in the order LOAD, body, COMMIT, host words, KS')
    pairs = [load[:2], *zip(words[::2], words[1::2])]
    if any(body - header != BODY for header, body in pairs):
        raise ValueError(f'HOST_ORDER: a body of job {index} does not leave the head {BODY} clocks after its header')
    done = b.get('after_results')
    if done is not None and (not isinstance(done, list) or not all(isinstance(x, (list, tuple)) and len(x) == 2 and all(_int(v) for v in x) for x in done)):
        raise ValueError(f'HOST_ORDER: after_results of job {index} is no list of [user, position_index]')
    return dict(index=index, stage=int(stage[1]), rank=b['context']['rank'], key=(b['user'], b['position_index']), copy=copy, edges=edges, frames=[load[0], load[2], *words[::2], ks], first=load[0],
                commit=load[2], ks=ks, done=None if done is None else {tuple(x) for x in done})


def check(jobs, copy_of=lambda user, stage: 'A'):
    """gaps of a whole boot programme; raises where the order is stated and wrong"""
    if not jobs:
        return []
    gaps = [dict(cause=BODY_CAUSE), dict(cause=FAULT_CAUSE)]
    if any(b.get('stage') != 'S000' for b in jobs):
        gaps.append(dict(cause=HOPS_CAUSE))
    J = []
    for i, b in enumerate(jobs):
        j = _job(i, b, copy_of(b['user'], b['stage']))
        if isinstance(j, str):
            gaps.append(dict(cause='host_order_' + j, job=i))
        else:
            J.append(j)
    if len(J) != len(jobs):
        return gaps                                         # one unknown stream part makes every order unknown
    seen = {}
    for j in J:
        for e in j['edges']:
            if seen.setdefault((j['rank'], e), j['index']) != j['index']:
                raise ValueError(f'HOST_ORDER: jobs {seen[j["rank"], e]} and {j["index"]} both send at edge {e} of the head')
    for j in J:                                             # a RESULT needs the job on every stage
        for key in j['done'] or ():
            same = [x for x in J if x['rank'] == j['rank'] and x['key'] == key]
            late = [x['index'] for x in same if x['ks'] >= j['first']]
            if late or not same:
                raise ValueError(f'HOST_ORDER: job {j["index"]} waits for the RESULT of user {key[0]} position {key[1]}, '
                                 + (f'which jobs {late} start only later' if late else 'which nothing starts'))
    for j in J:
        chain = [x for x in J if x['rank'] == j['rank'] and x['copy'] == 'A' and x['stage'] < j['stage']]
        absent = sorted(set(range(j['stage'])) - {x['stage'] for x in chain})
        if absent:
            gaps.append(dict(cause='host_order_passed_die_not_booked', job=j['index'], stages=absent[:4], count=len(absent)))
        for s in {x['stage'] for x in chain}:
            commit = min(x['commit'] for x in chain if x['stage'] == s)
            if j['first'] <= commit:
                raise ValueError(f'HOST_ORDER: a frame for S{j["stage"]:03d} (job {j["index"]}) leaves before S{s:03d} has its first record set, S{s:03d} would not pass it on')
        for x in chain:
            passing = [e for e in j['edges'] if e > x['ks']]
            if not passing:
                continue
            over = [w for w in J if w['rank'] == j['rank'] and w['done'] and x['key'] in w['done'] and w['first'] <= passing[0]]
            if over:
                continue
            raise ValueError(f'HOST_ORDER: a frame for S{j["stage"]:03d} (job {j["index"]}) passes S{x["stage"]:03d} while user {x["key"][0]} position {x["key"][1]} runs there'
                             + (', no after_results stated' if j['done'] is None else ''))
    for rank in sorted({j['rank'] for j in J}):
        sent = sorted((e, j['index']) for j in J if j['rank'] == rank for e in j['frames'])
        for (a, i), (e, k) in zip(sent, sent[1:]):
            if e - a < FRAME:
                raise ValueError(f'HOST_ORDER: frames of job {i} and {k} leave the head at {a} and {e}, less than {FRAME} clocks apart')
    return gaps
