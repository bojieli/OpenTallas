"""The plan names a SIGNED record credits: the counter's rule, in one place.

release_tree_plan.py (the counter), autopilot/ownership.py, autopilot/auto_resign.py and die_plan/core_shape.py all
match a sign-off record to plan types / hard cores by these keys.  They kept four copies; the three outside the counter
lacked the top-less run-name rules below, so a record the counter credits was "unsigned" to them.  Import this module
(tools/fleet on sys.path) instead of copying the rule.

rec_keys(top, name) -> set of keys:
  - top and name themselves;
  - for a dp_<m> / kr_<m> name: <m>, and <m> without a trailing _lfp / _r<N> / _c<N>;
  - for a record with no face_guard top only (ECO re-signs of kit runs, known only by their run name):
      k<die letter>_<module>_synth<N>               -> <module>   (EXPLORER-FABLE-1 11-14)
      k<die letter>_<module>_mif<N>[_synth<M>]      -> <module>   (PR #33, SIGN-QC-HEAD-R2 12-15)
    The key is the whole <module>: plan names match it exactly, never as a prefix / suffix of another core.  It cannot
    tell MIF values or synth runs apart (no plan module ends in _mif<N>, 12-15).
"""
import re

_DP_KR = re.compile(r'^(dp|kr)_(.+)$')
_SYNTH = re.compile(r'^k[a-z]_(.+)_synth\d+$')
_MIF = re.compile(r'^k[a-z]_(.+)_mif\d+(?:_synth\d+)?$')


def rec_keys(top, name):
    ks = set()
    for v in (top, name):
        if not v: continue
        ks.add(v)
        m = _DP_KR.match(v)
        if m:
            ks.add(m.group(2)); ks.add(re.sub(r'_(lfp|r\d+|c\d+)$', '', m.group(2)))
    if not top:
        for rx in (_SYNTH, _MIF):
            m = rx.match(name or '')
            if m: ks.add(m.group(1))
    return ks

