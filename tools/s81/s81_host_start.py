#!/usr/bin/env python3
"""Host side of the S81 start and of token acceptance.

  start()  resets every die twice, all together, waits, sends each die its first word WITHOUT waiting for a word from the die
           (dies built with OT_S81_STATUS_HOLD_HOST stay silent until the host has spoken), then needs a clean, alive status
           from every die.
  run()    sends a job and returns its token only if the last status of EVERY die is clean.  A fault is reported only by the
           die it happened on, so the die that sent the token proves nothing about the others.  After a refusal nothing runs
           until start() has been done again.

Times are die clocks.  LOW1 / HIGH / LOW2 are the S81 values of the host contract (rules 3, 4 of 2026-12-25).
seqhost ignores host words for SEQHOST_IGNORE clocks after every reset release (parameter ARM of dsdv_hostb_seqhost_mux): HIGH has to
stay below it, else a random power-up word can release the status between the two resets, and FIRST_WORD has to lie above it.
FIRST_WORD_MIN: last START of any block (up to about 6,100 clocks after the last release) plus margin.  A word that reaches a block
before its START is lost or taken in the wrong clock, without a fault.
STATUS_WAIT has to cover the longest way of a status frame from a die to the host, else a fault can arrive after the token was taken.

The port gives:  reset(level) for all dies, send(die, word), advance(n) -> [(die, status word of 77 bits), ...] in arrival order.
Status word: alive [76], fault [75], fault bits [74:71], step counter [70:65], token valid [64], token [63:0].
"""
from dataclasses import dataclass

ALIVE, FAULT, TOKEN = 1 << 76, 0x1F << 71, 1 << 64
SEQHOST_IGNORE = 8000           # must equal ARM in dsdv_hostb_seqhost_mux.sv (the test compares them)
HIGH_LIMIT = SEQHOST_IGNORE - 500
FIRST_WORD_MIN = 9000


@dataclass(frozen=True)
class Times:
    low1: int = 2600
    high: int = 3500
    low2: int = 2600
    first_word: int = 9000      # after the last release; the die's START comes about 5,900 clocks after it
    alive_wait: int = 4000
    token_wait: int = 20000
    status_wait: int = 4000

    def __post_init__(self):
        if self.high >= HIGH_LIMIT:
            raise ValueError(f"high {self.high}: the time between the two resets must be below {HIGH_LIMIT} clocks")
        if self.first_word <= SEQHOST_IGNORE:
            raise ValueError(f"first_word {self.first_word}: seqhost ignores host words up to clock {SEQHOST_IGNORE} after the reset")
        if self.first_word < FIRST_WORD_MIN:
            raise ValueError(f"first_word {self.first_word}: not before clock {FIRST_WORD_MIN}, the last START plus margin")


class HostError(RuntimeError):
    """no usable answer; the dies have to be reset"""


class Refused(HostError):
    """a token came but at least one die reports a fault or has no valid status"""


class Host:
    def __init__(self, port, dies, times=Times()):
        self.port, self.dies, self.t = port, tuple(dies), times
        if not self.dies or len(set(self.dies)) != len(self.dies):
            raise ValueError("every die once, at least one")
        self.status, self.tokens, self.ready = {}, [], False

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
        self.ready = False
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

    def run(self, die, word):
        """one job word to one die, one token back"""
        if not self.ready:
            raise HostError("not started, or stopped by a fault; reset all dies")
        if self.tokens:
            self._stop(Refused, "a token nobody asked for is waiting")
        self.port.send(die, word)
        if not self._advance(self.t.token_wait, until=lambda: self.tokens):
            self._stop(HostError, f"no token: {self.not_clean() or 'all dies clean'}")
        self._advance(self.t.status_wait)           # let every status frame arrive that was sent up to the token
        if self.not_clean():
            self._stop(Refused, f"token refused: {self.not_clean()}")
        if len(self.tokens) != 1:
            self._stop(Refused, f"{len(self.tokens)} tokens for one job")
        return self.tokens.pop()
