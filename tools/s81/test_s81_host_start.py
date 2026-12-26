#!/usr/bin/env python3
"""tools/s81/s81_host_start.py against two model dies (tb_dsdv_host_two_dies.sv).  Skipped without a verilator >= 5."""
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
from s81_host_start import HBC, HBE, SEQHOST_IGNORE, START_MARGIN, WORD_GAP, Host, HostError, Refused, Times, check_ring_words  # noqa: E402

UNIT = ROOT / "rtl/dsrom_sys/s81_dv/unit/test/tb_dsdv_host_two_dies.sv"
MUX = ROOT / "physical/die_plan/s81/bind/source_modules/portfix178/dsdv_hostb_seqhost_mux.sv"
RELAY = ROOT / "rtl/lib/ot_rst_relay.sv"
FIRST = {0: [1], 1: [1]}


def job(x):
    return 1 | 0x20 << 1 | x << 9


class Dies:
    def __init__(self, exe, *plus):
        self.p = subprocess.Popen([str(exe), *plus], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, bufsize=1)

    def _put(self, s):
        self.p.stdin.write(s + "\n")

    def reset(self, level):
        self._put(f"R {level}")

    def send(self, die, word):
        self._put(f"W {die} {word:x}")

    def advance(self, n):
        self._put(f"N {n}")
        self.p.stdin.flush()
        ev = []
        for line in self.p.stdout:
            f = line.split()
            if f and f[0] == "K":
                return ev
            assert f and f[0] == "S", line
            ev.append((int(f[1]), int(f[3], 16)))
        raise AssertionError("bench ended")

    def fault(self, die, ring=False):
        self._put(f"{'G' if ring else 'F'} {die}")

    def close(self):
        self.p.stdin.close()
        self.p.wait(20)


@pytest.fixture(scope="module")
def build(tmp_path_factory):
    v = os.environ.get("VERILATOR") or shutil.which("verilator")
    if not v or "Verilator 5" not in subprocess.run([v, "--version"], capture_output=True, text=True).stdout:
        pytest.skip("no verilator 5")
    d = tmp_path_factory.mktemp("twodies")

    def one(name, *flags):
        subprocess.run([v, "--binary", "--timing", "-Wno-fatal", "-Wno-lint", "-Wno-style", "--top-module", "tb", *flags, "-Mdir", str(d / name),
                        str(UNIT), str(MUX), str(RELAY)], check=True, capture_output=True)
        return d / name / "Vtb"
    return {"host": one("host", "+define+OT_S81_STATUS_HOLD_HOST"), "off": one("off")}


@pytest.fixture
def dies(build):
    made = []

    def make(kind="host", *plus):
        made.append(Dies(build[kind], *plus))
        return made[-1]
    yield make
    for m in made:
        m.close()


def test_host_and_dies_start_together_and_the_token_is_taken(dies):
    h = Host(dies(), (0, 1))
    h.start(FIRST)
    assert h.run(0, job(41)) == (0, 42)
    assert h.run(1, job(7)) == (1, 8)


def test_a_host_that_waits_for_the_die_first_never_starts(dies):
    d = dies()
    seen = []
    for level, n in ((0, 2600), (1, 7000), (0, 2600), (1, 40000)):
        d.reset(level)
        seen += d.advance(n)
    assert seen == []                               # the old host waits for the alive word: it would wait for ever


def test_without_the_hold_a_die_speaks_by_itself(dies):
    d = dies("off")
    d.reset(0), d.advance(2600), d.reset(1)
    assert [x >> 76 for _, x in d.advance(9000)] == [1, 1]
    h = Host(d, (0, 1))
    h.start(FIRST)                                  # the host works with such dies too
    assert h.run(0, job(1)) == (0, 2)


def unchecked(**kw):
    """Times with values the check refuses, to show what they would do"""
    t = Times()
    for k, v in kw.items():
        object.__setattr__(t, k, v)
    return t


@pytest.mark.parametrize("first_word", [3500, 7600])
def test_a_first_word_that_comes_too_early_is_lost(dies, first_word):
    with pytest.raises(HostError, match="no status"):       # 3,500: before the die's START; 7,600: arrives about 300 clocks later, seqhost still ignores it
        Host(dies(), (0, 1), unchecked(first_word=first_word)).start(FIRST)


@pytest.mark.parametrize("bad", [dict(high=7500), dict(high=8000), dict(high=6599), dict(high=3500), dict(first_word=8000), dict(first_word=3500),
                                 dict(first_word=8001, last_start=4000), dict(first_word=8999), dict(first_word=9000, last_start=6101)])
def test_wrong_times_are_refused(bad):
    with pytest.raises(ValueError, match=next(iter(bad))):
        Times(**bad)


def test_times_just_inside_the_limits_are_accepted():
    Times(high=7499, first_word=9000)
    Times(high=6600, first_word=9001, last_start=6101)
    assert 6100 + START_MARGIN == 9000


def test_the_limit_is_the_one_in_seqhost():
    assert re.findall(r"\.ARM\((\d+)\)", MUX.read_text()) == [str(SEQHOST_IGNORE)]


@pytest.mark.parametrize("ring", [False, True])
@pytest.mark.parametrize("when", ["before the job", "while it runs", "with the token"])
def test_fault_on_one_die_token_from_the_other_is_refused(dies, ring, when):
    # the faulty die's status needs 2,500 clocks longer than the token: with the token it arrives after it
    d = dies("host", "+UP1=2800")
    h = Host(d, (0, 1))
    h.start(FIRST)
    if when == "before the job":
        d.fault(1, ring)
        d_adv = h._advance
        d_adv(3000)
    elif when == "while it runs":
        d.fault(1, ring)
    else:
        real = d.advance
        n = [0]

        def adv(k):
            n[0] += k
            if n[0] == 500:                         # job 300 clocks down, token 200 later
                d.fault(1, ring)
            return real(k)
        d.advance = adv
    with pytest.raises(Refused, match="1: 'fault bits"):
        h.run(0, job(41))
    assert h.tokens and h.tokens[0] == (0, 42)      # the token itself was there and right
    with pytest.raises(HostError, match="reset all dies"):
        h.run(0, job(41))
    h.start(FIRST)
    assert h.run(0, job(41)) == (0, 42)


def test_control_checking_only_the_sending_die_takes_the_token(dies, monkeypatch):
    real = Host.not_clean
    d = dies()
    h = Host(d, (0, 1))
    h.start(FIRST)
    monkeypatch.setattr(Host, "not_clean", lambda self: {k: v for k, v in real(self).items() if k == 0})
    d.fault(1)
    assert h.run(0, job(41)) == (0, 42)


def test_control_without_the_wait_a_late_fault_is_missed(dies):
    d = dies("host", "+UP1=2800")
    h = Host(d, (0, 1), Times(status_wait=0))
    h.start(FIRST)
    d.fault(1)
    assert h.run(0, job(41)) == (0, 42)


def test_a_die_without_status_stops_the_start(dies):
    d = dies()
    send = d.send
    d.send = lambda die, w: send(die, w) if die == 0 else None
    with pytest.raises(HostError, match="1: 'no status'"):
        Host(d, (0, 1)).start(FIRST)


def test_a_first_word_for_every_die_is_asked_for(dies):
    with pytest.raises(ValueError):
        Host(dies(), (0, 1)).start({0: [1]})


# ---- the rules of the host program itself, with a recording port in place of the dies (no Verilator needed)
OK = 1 << 76


class Port:
    """records every call; answers[n] = [(clocks after the n-th send, die, status word), ...]"""
    def __init__(self, *answers):
        self.t, self.calls, self.answers, self.due = 0, [], list(answers), []

    def reset(self, level):
        self.calls.append(("reset", level, self.t))

    def send(self, die, word):
        self.calls.append(("send", die, self.t))
        if self.answers:
            self.due += [(self.t + dt, die_, w) for dt, die_, w in self.answers.pop(0)]

    def advance(self, n):
        self.t += n
        now = sorted(x for x in self.due if x[0] <= self.t)
        self.due = [x for x in self.due if x[0] > self.t]
        return [(d, w) for _, d, w in now]


ALIVE2 = [[(300, 0, OK)], [(300, 1, OK)]]           # answers to the two first words


def token(x):
    return OK | 1 << 64 | x


def started(*answers):
    p = Port(*ALIVE2, *answers)
    h = Host(p, (0, 1))
    h.start(FIRST)
    return h, p


def test_two_resets_with_the_times_of_the_contract():
    _, p = started()
    assert p.calls[:6] == [("reset", 0, 0), ("reset", 1, 2600), ("reset", 0, 9600), ("reset", 1, 12200),
                           ("send", 0, 21200), ("send", 1, 21200)]


@pytest.mark.parametrize("bit", range(71, 76))
def test_every_fault_bit_refuses_the_token(bit):
    h, _ = started([(100, 0, token(5)), (200, 1, OK | 1 << bit)])
    with pytest.raises(Refused, match="1: 'fault bits"):
        h.run(0, 1)


@pytest.mark.parametrize("bit", range(71, 76))
def test_a_later_clean_frame_does_not_delete_a_fault(bit):
    h, _ = started([(100, 0, token(5)), (200, 1, OK | 1 << bit), (900, 1, OK)])
    with pytest.raises(Refused, match="1: 'fault bits"):
        h.run(0, 1)


def test_a_die_that_is_not_alive_refuses_the_token():
    h, _ = started([(100, 0, token(5)), (200, 1, 0)])
    with pytest.raises(Refused, match="1: 'not alive"):
        h.run(0, 1)


def test_a_die_that_is_not_alive_stops_the_start():
    with pytest.raises(HostError, match="1: 'not alive"):
        Host(Port([(300, 0, OK)], [(300, 1, 0)]), (0, 1)).start(FIRST)


@pytest.mark.parametrize("die", [0, 1])
def test_two_tokens_for_one_job_are_refused(die):
    h, _ = started([(100, 0, token(5)), (400, die, token(5))])
    with pytest.raises(Refused, match="2 tokens for one job"):
        h.run(0, 1)


def test_a_token_nobody_asked_for_stops_the_next_job():
    h, p = started([(100, 0, token(5))], [(100, 0, token(6))])
    p.due.append((p.t + 10, 1, token(9)))
    h._advance(50)
    sends = len([c for c in p.calls if c[0] == "send"])
    with pytest.raises(Refused, match="nobody asked for"):
        h.run(0, 1)
    assert len([c for c in p.calls if c[0] == "send"]) == sends         # the job was not sent


@pytest.mark.parametrize("answer", [[(100, 0, token(5)), (200, 1, OK | 1 << 75)], [(100, 0, token(5)), (400, 0, token(5))], []])
def test_after_a_refusal_nothing_runs_until_a_new_start(answer):
    h, p = started(answer)
    with pytest.raises(HostError):
        h.run(0, 1)
    h.tokens.clear()                                                    # only the state "stopped" is left to hold it
    with pytest.raises(HostError, match="not started"):
        h.run(0, 1)
    p.answers = [*ALIVE2, [(100, 1, token(7))]]
    h.start(FIRST)
    assert h.run(1, 1) == (1, 7)


# ---- words for the stage dies
SEED = 100


def record(stage, rank=1, dist=None, sample=0, send=1):
    h = HBC | 1 << 32 | stage << 40 | rank << 48 | (stage + 1 if dist is None else dist) << 290
    return [h, SEED << 164 | sample << 394 | send << 442, h | 1 << 36]


def job_word(stage, date, rank=1):
    return [HBE | 2 << 32 | stage << 40 | rank << 48 | 7 << 130 | date << 162, 5]


def ring(*w, **kw):
    return check_ring_words(sum(w, []), 1, range(3), **kw)


HEADSET = record(0, rank=2, dist=0)


def test_the_words_of_the_first_system_are_accepted():
    keys = ring(HEADSET, record(0), record(1), record(1), record(2), job_word(0, 10), job_word(0, 26), job_word(2, 10))
    assert len(keys) == 3 and ring(job_word(1, 10), sent=keys) > keys
    ring(record(0, sample=SEED - 1, send=SEED))                         # the last date that is over


@pytest.mark.parametrize("words,why", [
    ((record(0, send=SEED + 1),), "not in the past"), ((record(0, sample=5000, send=5001),), "not in the past"),
    ((record(0, sample=0, send=0),), "the smaller one"), ((record(0, sample=7, send=6),), "the smaller one"),
    ((record(3),), "does not exist"), ((record(1, dist=1),), "distance is not 2"), ((record(1, dist=3),), "distance is not 2"),
    ((record(0, rank=0),), "no such die"), ((record(0, rank=1, dist=0),), "no such die"), ((record(1, rank=2, dist=0),), "no such die"),
    ((record(1), record(0)), "wrong order"), ((record(0), HEADSET), "wrong order"), ((job_word(0, 1), record(1)), "after a job word"),
    ((job_word(3, 1),), "no such die"), ((job_word(0, 1, rank=2),), "no such die"),
    ((job_word(0, 1), job_word(0, 1)), "sent twice"), ((record(0)[:1],), "without its body"), ((job_word(0, 1)[:1],), "without its body"),
    (([HBC | 3 << 36, 0],), "not a load record"), (([1],), "not a load record")])
def test_words_that_harm_the_ring_are_refused(words, why):
    with pytest.raises(ValueError, match=why):
        ring(*words)


def test_no_host_program_may_address_copy_b():
    with pytest.raises(ValueError, match="copy B"):
        ring(record(0), copy="B")


def test_load_sends_all_words_with_the_gap_or_none():
    h, p = started()
    n, w = len(p.calls), record(0) + job_word(0, 10)
    h.load(0, w, 1, range(3))
    t = [c[2] for c in p.calls[n:]]
    assert len(t) == len(w) and {b - a for a, b in zip(t, t[1:])} == {WORD_GAP}
    n = len(p.calls)
    for bad in (job_word(1, 5) + job_word(0, 10), record(0) + record(1, send=9999)):        # the first: sent before, in an earlier call
        with pytest.raises(ValueError):
            h.load(0, bad, 1, range(3))
    assert len(p.calls) == n
    h.load(0, job_word(1, 5), 1, range(3))                              # nothing was booked by the refused call


def test_no_word_passes_a_stage_while_users_run():
    h, p = started([(100, 0, token(5))])
    adv, seen = p.advance, []

    def during(n):
        if not seen:
            seen.append(1)
            with pytest.raises(ValueError, match="while users run"):
                h.load(0, record(0), 1, range(3))
        return adv(n)
    p.advance = during
    assert h.run(0, 1) == (0, 5) and seen
    h.load(0, record(0), 1, range(3))


def test_load_needs_a_start():
    with pytest.raises(HostError, match="not started"):
        Host(Port(), (0, 1)).load(0, record(0), 1, range(3))


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
