#!/usr/bin/env python3
"""Host side of the S81 start and of token acceptance.

  start()  resets every die twice, all together, waits, sends each die its first word WITHOUT waiting for a word from the die
           (dies built with OT_S81_STATUS_HOLD_HOST stay silent until the host has spoken), then needs a clean, alive status
           from every die.
  run()    sends a job and returns its token only if the last status of EVERY die is clean.  A fault is reported only by the
           die it happened on, so the die that sent the token proves nothing about the others.  After a refusal nothing runs
           until start() has been done again.
  load()   sends load records and job words over the ring to the stage dies, before the head calendar and never while users run.
           check_ring_words() refuses what the first system must not send (the list is there).

Times are die clocks.  LOW1 / HIGH / LOW2 are the S81 values of the host contract (rules 3, 4 of 2026-12-25).
seqhost ignores host words for SEQHOST_IGNORE clocks after every reset release (parameter ARM of dsdv_hostb_seqhost_mux): HIGH has to
stay below it, else a random power-up word can release the status between the two resets, and FIRST_WORD has to lie above it.
HIGH has to be at least HIGH_MIN: random power-up contents need that long to leave the blocks before the second reset.
FIRST_WORD has to be FIRST_WORD_MIN or later and lie START_MARGIN behind LAST_START, the last START of any block: a word that reaches a block before its START is
lost or taken in the wrong clock, without a fault.  This also keeps the rule of the index engines (dsdv_idx_rg3, u_irg_00 to u_irg_07):
the first job header may reach one at the earliest 6 clock edges after its reset is released.
STATUS_WAIT has to cover the longest way of a status frame from a die to the host, else a fault can arrive after the token was taken.

The port gives:  reset(level) for all dies, send(die, word), advance(n) -> [(die, status word of 77 bits), ...] in arrival order.
Status word: alive [76], fault [75], fault bits [74:71], step counter [70:65], token valid [64], token [63:0].
"""
from dataclasses import dataclass

ALIVE, FAULT, TOKEN = 1 << 76, 0x1F << 71, 1 << 64
SEQHOST_IGNORE = 8000           # must equal ARM in dsdv_hostb_seqhost_mux.sv (the test compares them)
HIGH_LIMIT = SEQHOST_IGNORE - 500
HIGH_MIN = 6600
FIRST_WORD_MIN = 9000
START_MARGIN = 2900             # the last START can come up to about 6,100 clocks after the last release
LAST_START = 5905               # T29, clocks after the last release; take it from the trace of the release that is built

HBC, HBE = 0x31434248, 0x31454248       # load record / job word (dsdv_hbc1_loader, dsdv_hostb_rx)
LOAD, COMMIT = 0, 1
WORD_GAP = 8                    # clocks between two ring words before the calendar runs
HEAD = "head"                   # the head die's own load record: stage 0, rank of the next ring, distance 0


@dataclass(frozen=True)
class Times:
    low1: int = 2600
    high: int = 7000
    low2: int = 2600
    first_word: int = 9000      # after the last release; the die's START comes about 5,900 clocks after it
    alive_wait: int = 4000
    token_wait: int = 20000
    status_wait: int = 4000
    last_start: int = LAST_START

    def __post_init__(self):
        if self.high >= HIGH_LIMIT:
            raise ValueError(f"high {self.high}: the time between the two resets must be below {HIGH_LIMIT} clocks")
        if self.high < HIGH_MIN:
            raise ValueError(f"high {self.high}: the blocks need at least {HIGH_MIN} clocks between the two resets")
        if self.first_word <= SEQHOST_IGNORE:
            raise ValueError(f"first_word {self.first_word}: seqhost ignores host words up to clock {SEQHOST_IGNORE} after the reset")
        if self.first_word < FIRST_WORD_MIN:
            raise ValueError(f"first_word {self.first_word}: not before clock {FIRST_WORD_MIN}, the last START plus margin")
        if self.first_word < self.last_start + START_MARGIN:
            raise ValueError(f"first_word {self.first_word}: earlier than the last START {self.last_start} + {START_MARGIN} clocks")


class HostError(RuntimeError):
    """no usable answer; the dies have to be reset"""


class Refused(HostError):
    """a token came but at least one die reports a fault or has no valid status"""


def bits(w, hi, lo):
    return w >> lo & (1 << hi - lo + 1) - 1


def check_ring_words(words, rank, stages, sent=frozenset(), copy="A"):
    """The 512-bit payloads for the ring behind the head die of ring `rank`, in the order they are sent; `stages` = the stages that exist.
    Raises ValueError, or returns the keys of the job words, to be passed as `sent` the next time.  Refused:
      copy B              no die lets host words through to a copy B die, and its twin would take them
      unknown target      a word nobody takes circles for ever; so does one with the wrong rank or distance
      RETURN not past     load records must carry RETURN dates that are already over when the record takes effect: a RETURN frame has no
                          taker on the ring, circles for ever and collides with user words (a user word lost, a stage faulted)
      RETURN dates equal  (or in the wrong order): the die refuses the whole record
      wrong order         head's own record, then the stages by rising distance, then job words
      job word twice      it is taken twice, without a fault; load records may be repeated
    """
    if copy != "A":
        raise ValueError(f"copy {copy}: no host program may address copy B, no die passes host words to it")
    words, keys, last = list(words), set(sent), -1
    jobs = False
    while words:
        h = words.pop(0)
        magic, op, stage, r = bits(h, 31, 0), bits(h, 39, 36), bits(h, 47, 40), bits(h, 49, 48)
        if magic == HBC and op in (LOAD, COMMIT):
            dist = bits(h, 297, 290)
            head = dist == 0
            if (stage, r) != ((0, (rank + 1) % 4) if head else (stage, rank)):
                raise ValueError(f"load record for stage {stage} rank {r} distance {dist}: no such die on the ring of rank {rank}")
            if not head and (stage not in stages or dist != stage + 1):
                raise ValueError(f"load record for stage {stage} distance {dist}: the stage does not exist or its distance is not {stage + 1}")
            if jobs or dist < last:
                raise ValueError(f"load record for distance {dist} after {'a job word' if jobs else f'distance {last}'}: wrong order")
            last = dist
            if op == LOAD:
                if not words:
                    raise ValueError(f"load record for stage {stage} without its body")
                b = words.pop(0)
                seed, sample, send = bits(b, 211, 164), bits(b, 441, 394), bits(b, 489, 442)
                if sample >= send:
                    raise ValueError(f"load record for stage {stage}: RETURN dates {sample}, {send}: the first must be the smaller one")
                if send > seed:         # the die's clock starts behind seed when the record takes effect
                    raise ValueError(f"load record for stage {stage}: RETURN date {send} is not in the past (start {seed})")
        elif magic == HBE:
            if stage not in stages or r != rank:
                raise ValueError(f"job word for stage {stage} rank {r}: no such die")
            if not words:
                raise ValueError(f"job word for stage {stage} without its body")
            words.pop(0)
            jobs = True
            key = (stage, r, bits(h, 161, 130), bits(h, 209, 162), bits(h, 273, 210))      # epoch, date, programme
            if key in keys:
                raise ValueError(f"job word for stage {stage} date {key[3]} sent twice")
            keys.add(key)
        else:
            raise ValueError(f"not a load record or job word: {h & 0xFFFFFFFFFF:#x}")
    return keys


class Host:
    def __init__(self, port, dies, times=Times()):
        self.port, self.dies, self.t = port, tuple(dies), times
        if not self.dies or len(set(self.dies)) != len(self.dies):
            raise ValueError("every die once, at least one")
        self.status, self.tokens, self.ready = {}, [], False
        self.users, self.job_words = False, set()

    def _advance(self, n, step=50, until=None):
        while n > 0:
            k = min(step, n)
            for die, w in self.port.advance(k):
                if die not in self.dies:
                    raise HostError(f"status from unknown die {die}")
                # a fault stays until the reset: an older frame's fault is never overwritten by a later clean one
                self.status[die] = w | (self.status.get(die, 0) & FAULT)
                if w & TOKEN:
                    self.tokens.append((die, w & (TOKEN - 1)))
            n -= k
            if until and until():
                return True
        return bool(until and until())

    def not_clean(self):
        """{die: reason} for every die that does not allow a token"""
        bad = {}
        for d in self.dies:
            s = self.status.get(d)
            if s is None:
                bad[d] = "no status"
            elif s & FAULT:
                bad[d] = "fault bits %02x" % (s >> 71 & 0x1F)
            elif not s & ALIVE:
                bad[d] = "not alive"
        return bad

    def _stop(self, kind, text):
        self.ready = False
        raise kind(text + "; reset all dies")

    def start(self, first_words):
        """first_words: {die: [words]}, at least one word a die; returns when all dies are alive and clean"""
        if set(first_words) != set(self.dies) or not all(first_words.values()):
            raise ValueError("a first word is needed for every die")
        self.ready, self.users, self.job_words = False, False, set()
        for level, n in ((0, self.t.low1), (1, self.t.high), (0, self.t.low2)):
            self.port.reset(level)
            self._advance(n)
        self.status, self.tokens = {}, []           # whatever came before the last release does not count
        self.port.reset(1)
        self._advance(self.t.first_word)
        if self.not_clean() and any(s & FAULT for s in self.status.values()):
            self._stop(HostError, f"fault before the first word: {self.not_clean()}")
        for i in range(max(map(len, first_words.values()))):
            for d in self.dies:
                if i < len(first_words[d]):
                    self.port.send(d, first_words[d][i])
            self._advance(1)
        if not self._advance(self.t.alive_wait, until=lambda: not self.not_clean()):
            self._stop(HostError, f"start failed: {self.not_clean()}")
        self.ready = True

    def load(self, die, words, rank, stages, copy="A"):
        """load records and job words for the stage dies, sent through head die `die`; nothing is sent when one of them is refused"""
        if not self.ready:
            raise HostError("not started, or stopped by a fault; reset all dies")
        if self.users:
            raise ValueError("no load record or job word may pass a stage while users run")
        words = list(words)
        self.job_words = check_ring_words(words, rank, stages, self.job_words, copy)
        for w in words:
            self.port.send(die, w)
            self._advance(WORD_GAP)

    def run(self, die, word):
        """one job word to one die, one token back"""
        if not self.ready:
            raise HostError("not started, or stopped by a fault; reset all dies")
        if self.tokens:
            self._stop(Refused, "a token nobody asked for is waiting")
        self.users = True                           # until the token is accepted; after a refusal only start() ends it
        self.port.send(die, word)
        if not self._advance(self.t.token_wait, until=lambda: self.tokens):
            self._stop(HostError, f"no token: {self.not_clean() or 'all dies clean'}")
        self._advance(self.t.status_wait)           # let every status frame arrive that was sent up to the token
        if self.not_clean():
            self._stop(Refused, f"token refused: {self.not_clean()}")
        if len(self.tokens) != 1:
            self._stop(Refused, f"{len(self.tokens)} tokens for one job")
        self.users = False
        return self.tokens.pop()
