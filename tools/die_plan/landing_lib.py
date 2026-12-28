#!/usr/bin/env python3
"""May a landing ring's timing library differ from the one in its signed export (landing_evidence/)?

A later sign-off of the same routed database can give other delays.  hard_landing.prove() asks `newer()`; the answer is yes only if
  1. nothing but table numbers and the library's name differs (`difference`): same cells, pins, arcs, units, table sizes and axes;
  2. the library is the timing model of a SIGNED sign-off that names the sha256 of its database, clock_contract.json names that sign-off
     and that library, and an archive record older than that sign-off ties the same database to the evidence's own signoff.json (tie.json);
  3. the library was derived again from that database and came out byte-equal (derivation.json);
  4. both records are the reviewed ones: landing_lib_accepted.json names their sha256.
A missing file or key is a refusal.  All shas are compared in full.

One ring was exported from another database than the counted one, so 2. cannot tie the counted database to the export.  Its accepted entry
also names an equivalence record (equivalence.json): the netlists of both databases, and the netlist of the export, are proved equal to one
RTL.  The record holds for that ring and that pair of databases only.

The records lie in <view>/landing_evidence/landing_lib/ (derivation.json, tie.json, signoff.json), the contract is <view>/clock_contract.json.
gen puts all four into <kit>/macros/landing/<ring>/landing_lib/.  landing_lib_record.py writes the two records."""
import datetime
import hashlib
import json
import math
import re
import sys
from pathlib import Path

LIBRARY = re.compile(r'^\s*library\s*\(\s*"?([\w.]+)"?\s*\)\s*\{\s*$')
ROW = re.compile(r'^\s*(?:values\s*\(\s*)?((?:"[^"]*"\s*,?\s*)+)\\?\s*(?:\)\s*;?\s*)?$')


def _numbers(text):
    """the quoted rows of one line -> how many finite numbers each row holds, or None"""
    out = []
    for row in re.findall(r'"([^"]*)"', text):
        try:
            v = [float(x) for x in row.split(',')]
        except ValueError:
            return None
        if not all(math.isfinite(x) for x in v):
            return None
        out.append(len(v))
    return out or None


def _shape(text, ring):
    """(line number, line) with library name and table values replaced by their shape"""
    out, inside, named = [], False, False
    for n, line in enumerate(text.splitlines(), 1):
        m = LIBRARY.match(line)
        if m and not named:
            named = True
            if m[1] not in (ring, ring + '_tt', ring + '_ff'):
                return None, f'line {n}: library is named {m[1]}, not {ring}'
            out.append((n, 'library <ring>'))
            continue
        start = re.match(r'\s*values\s*\(', line)
        if start or inside:
            if not ROW.match(line):
                return None, f'line {n}: a values table that cannot be read'
            count = _numbers(line)
            if count is None:
                return None, f'line {n}: a table value that is no finite number'
            inside = ')' not in re.sub(r'"[^"]*"', '', line)
            out.append((n, f'values {count} {"open" if inside else "closed"}'))
            continue
        out.append((n, ' '.join(line.split())))
    if inside or not named:
        return None, 'an open values table or no library line'
    return [x for x in out if x[1]], None


def difference(old, new, ring):
    """None = same model, only table numbers (and the library name) may differ; else the first other difference"""
    a, why = _shape(old, ring)
    if why:
        return 'signed library: ' + why
    b, why = _shape(new, ring)
    if why:
        return 'new library: ' + why
    for (i, x), (j, y) in zip(a, b):
        if x != y:
            return f'line {i} / {j}: {x[:100]!r} is now {y[:100]!r}'
    if len(a) != len(b):
        return f'{len(a)} lines, now {len(b)}'
    return None


FILES = ('clock_contract.json', 'derivation.json', 'signoff.json', 'tie.json')
ACCEPTED = Path(__file__).with_name('landing_lib_accepted.json')


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _same_logic(ring, evidence, accepted, first, counted, same):
    """The export was made from another database (`first`, tied to it by tie.json) of the same ring than the counted one: only a ring whose
    accepted entry names an equivalence record comes here.  The record must name this ring and exactly this pair of databases; the netlists
    written from both, and the export's own, must be proved equal to one reference RTL with no point left, and a planted error in each refuted"""
    p = evidence / 'landing_lib' / 'equivalence.json'
    if not p.is_file():
        raise ValueError(f'newer library of {ring}: landing_lib/ lacks equivalence.json')
    e = json.loads(p.read_text())
    if (e['schema'], e['ring'], e['verdict']) != ('landing_lib_equivalence/1', ring, 'EQUIVALENT'):
        raise ValueError(f'newer library of {ring}: record is {e["schema"]} {e["ring"]} {e["verdict"]}')
    same('the equivalence record and the accepted one', _sha(p), accepted)
    export, x, y = e['export'], e['first'], e['counted']
    same("the export's database and the one of the equivalence record", first, x['database_sha256'])
    same('the counted database and the one of the equivalence record', counted, y['database_sha256'])
    same("the export's netlist and the one of the equivalence record", _sha(evidence / 'netlist.v'), export['netlist_sha256'])
    same('the reference RTL of the proofs', e['reference_sha256'], *(z['reference_sha256'] for z in (export, x, y)))
    for who, z in (('export', export), ('first', x), ('counted', y)):
        good = z['points'] > 0 and z['proved'] == z['points'] and z['open'] == z['unmatched'] == z['black_boxes'] == 0
        if not good or z['planted'] != 'REFUTED':
            raise ValueError(f'newer library of {ring}: the {who} netlist is not proved equal to the reference RTL')


def newer(ring, evidence, signed_lib, parent_lib, judge, accepted=None):
    """raise ValueError unless parent_lib may stand for signed_lib; `judge(signoff) -> bool` is the caller's SIGNED test.
    -> what was accepted and which link ties its database to the evidence; gen writes it to landing_lib/link.json of the kit"""
    evidence, d = Path(evidence), Path(evidence) / 'landing_lib'
    lost = [n for n in FILES if not (d / n).is_file()]
    if lost:
        raise ValueError(f'no proof for the newer library of {ring}: landing_lib/ lacks {", ".join(lost)}')

    def same(what, *shas):
        if any(not isinstance(x, str) or not re.fullmatch('[0-9a-f]{64}', x) for x in shas) or len(set(shas)) != 1:
            raise ValueError(f'newer library of {ring}: {what} differ: {" / ".join(map(str, shas))}')

    try:
        c, r, s, t = (json.loads((d / n).read_text()) for n in FILES)
        why = difference(Path(signed_lib).read_text(), Path(parent_lib).read_text(), ring)
        if why:
            raise ValueError(f'newer library of {ring} is another model: {why}')
        if s['name'] != ring or not judge(s):
            raise ValueError(f'newer library of {ring}: its sign-off is not a SIGNED one of this ring')
        for rec, schema, verdict in ((r, 'landing_lib_derivation/1', 'EQUAL'), (t, 'landing_lib_tie/1', 'TIED')):
            if (rec['schema'], rec['ring'], rec['verdict']) != (schema, ring, verdict):
                raise ValueError(f'newer library of {ring}: record is {rec["schema"]} {rec["ring"]} {rec["verdict"]}')
        named = re.fullmatch(re.escape(ring) + r'/signoff\.json sha256 ([0-9a-f]{64})', c['signoff_source'])
        so = _sha(d / 'signoff.json')
        same('the library, its contract and its derivation', _sha(parent_lib), c['view_lib_sha256'], r['library_sha256'], r['model_sha256'])
        ff = Path(parent_lib).with_name(f'{ring}_ff.lib')
        same('the FF library and its derivation', _sha(ff) if ff.is_file() else r['ff_library_sha256'], r['ff_library_sha256'], r['ff_model_sha256'])
        same('the sign-off, the contract and the derivation', so, named and named[1], r['signoff_sha256'])
        a = json.loads(Path(accepted or ACCEPTED).read_text())['rings'].get(ring) or {}
        equal = 'equivalence_sha256' in a
        if equal:
            same('the databases of sign-off and derivation', s['inputs']['odb_sha256'], r['database_sha256'])
            _same_logic(ring, evidence, a['equivalence_sha256'], t['database_sha256'], r['database_sha256'], same)
        else:
            same('the databases of sign-off, derivation and archive', s['inputs']['odb_sha256'], r['database_sha256'], t['database_sha256'])
        old = json.loads((evidence / 'signoff.json').read_text())['inputs']   # sign-offs before December name their database by path only: then tie.json is the one link
        if 'odb_sha256' in old:
            same(f"the databases of the evidence's sign-off and {'its archive record' if equal else 'the new one'}", old['odb_sha256'], t['database_sha256'])
        link = "evidence sign-off and archive record" if 'odb_sha256' in old else "archive record only (the evidence's sign-off names no database sha)"
        if equal:
            link = f"equivalence record: this database and {t['database_sha256']} of the export hold the same logic; the export's database by " + link
        same('the constraints of sign-off and derivation', s['sdc_file']['sha256'], r['constraints_sha256'])
        same("the evidence's sign-off and the archived one", _sha(evidence / 'signoff.json'), t['evidence_signoff_sha256'], t['archive_signoff_sha256'])
        born = datetime.datetime.fromisoformat(s['generated']).timestamp()
        if not max(t['archive_signoff_mtime'], t['archive_database_mtime']) < born:
            raise ValueError(f'newer library of {ring}: the archive record is not older than the new sign-off')
        if not a:
            raise ValueError(f'newer library of {ring}: ring is not in landing_lib_accepted.json')
        same('the library and the accepted one', _sha(parent_lib), a['library_sha256'])
        same('the derivation record and the accepted one', _sha(d / 'derivation.json'), a['derivation_sha256'])
        same('the archive record and the accepted one', _sha(d / 'tie.json'), a['tie_sha256'])
        out = dict(ring=ring, library_sha256=_sha(parent_lib), database_sha256=s['inputs']['odb_sha256'], database_linked_by=link)
    except (KeyError, TypeError, AttributeError, json.JSONDecodeError) as e:
        raise ValueError(f'newer library of {ring}: a record cannot be read ({type(e).__name__}: {e})') from e
    print(f'LANDING_LIB newer library of {ring} accepted, database {out["database_sha256"]} linked by: {link}', file=sys.stderr)
    return out
