#!/usr/bin/env python3
"""Die-agnostic dead-input RE-PROOF (QC-R3-FW 11-29, class C-RTL-EDIT-STALE-DEADIN).

dead_inputs.ProvenDead pins every declaration to the module text hash (module_sha256) of a proof json.  Any edit of a
proven module, even an ifdef-guarded one, then fails bind with 'stale dead-input source'.  This tool re-derives the
proof for the CURRENT sources instead of re-hashing by hand: for each declaration of an existing proof it elaborates the
selected module body alone (children are header-only stubs, so every child input stays a load; yosys read_slang
--keep-hierarchy, proc, opt, write_json) with the declaration's parameters and the manifest defines, applies
dead_inputs.dead_bits, and writes a fresh opentallas.dead_inputs.v1 proof with the new hashes.  It FAILS (rc 1, verdict
FAIL, no proof written) when a declared bit is no longer dead (the edit made a proven-dead input live), and reports bits
that became dead beyond the declaration (the old ports stay the declared set unless --widen).

    dead_inputs_reprove.py --root REPO --proof OLD.json --manifest asbuilt.json --out NEW.json [--define NAME ...]
                           [--yosys CMD]     CMD contains {dir}: default runs the ORFS image yosys in docker
    dead_inputs_reprove.py ... --self-check   re-prove the unmodified proof and require identical ports (prover validation)
"""
import argparse, hashlib, json, re, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from dead_inputs import dead_bits, module_hash  # noqa: E402

DEFAULT_YOSYS = ("docker run --rm -v {dir}:/w openroad/orfs:asap7lock bash -lc "
                 "'source /OpenROAD-flow-scripts/env.sh >/dev/null 2>&1; yosys -Q -T -s /w/run.ys'")
INST = re.compile(r'^\s*(?:\(\*.*?\*\)\s*)*([A-Za-z_]\w*)\s*(?:#\s*\((?:[^()]|\((?:[^()]|\([^()]*\))*\))*\))?\s*([A-Za-z_]\w*|\\\S+)\s*(?:\[[^\]]*\])?\s*\(', re.M)
KEYWORDS = {'module', 'if', 'else', 'for', 'while', 'case', 'assign', 'always', 'always_ff', 'always_comb', 'initial', 'generate',
            'begin', 'end', 'function', 'task', 'wire', 'reg', 'logic', 'input', 'output', 'inout', 'parameter', 'localparam',
            'genvar', 'integer', 'assert', 'return', 'typedef'}


def extract_module(text, name):
    m = re.search(r'^module\s+' + re.escape(name) + r'\b.*?^endmodule', text, re.M | re.S)
    if not m:
        raise ValueError('module not found: ' + name)
    return m.group()


def module_names(text):
    return re.findall(r'^module\s+(\w+)', text, re.M)


def header_stub(body):
    """module header up to the port-list close, plus endmodule: an opaque child with its real interface"""
    i = body.index(');') + 2
    return body[:i] + '\nendmodule\n'


def children(body, known):
    """names of defined modules instantiated in body (instantiations of modules in `known`)"""
    inner = body.split('\n', 1)[1] if '\n' in body else body
    out = []
    for m in INST.finditer(inner):
        n = m.group(1)
        if n in known and n not in KEYWORDS and n not in out:
            out.append(n)
    return out


def ranges(bits):
    out = []
    for i in sorted(bits):
        if out and i == out[-1][1] + 1:
            out[-1][1] = i
        else:
            out.append([i, i])
    return out


def index_sources(root, files):
    idx = {}
    for f in files:
        p = Path(root) / f
        if p.is_dir():
            cands = sorted(list(p.rglob('*.sv')) + list(p.rglob('*.v')))
        else:
            cands = [p]
        for c in cands:
            if not c.is_file():
                continue
            t = c.read_text()
            for n in module_names(t):
                idx.setdefault(n, (str(c.relative_to(root)), t))
    return idx


def local_sources(root, src, deps=()):
    """sources near the proven module (its directory and each parent up to the repo root, non-recursive) + proof dependency sources"""
    root = Path(root)
    out, d = [], (root / src).parent
    while True:
        out += sorted(str(x.relative_to(root)) for x in list(d.glob('*.sv')) + list(d.glob('*.v')))
        if d == root or d.parent == d:
            break
        d = d.parent
    return out + [x['source'] for x in deps]


def elaborate(workdir, top, top_body, stubs, params, defines, yosys_cmd, run=subprocess.run):
    """-> yosys module json dict of `top`"""
    d = Path(workdir)
    d.mkdir(parents=True, exist_ok=True)
    (d / 'input.sv').write_text('\n'.join(stubs) + '\n' + top_body + '\n')
    ov = ' '.join(f'-G {k}={v}' for k, v in params.items()) + ' ' + ' '.join('-D ' + x for x in defines)
    (d / 'run.ys').write_text(f'read_slang --keep-hierarchy --empty-blackboxes --allow-use-before-declare --top {top} {ov} /w/input.sv\n'
                              'proc\nopt\nwrite_json /w/opt.json\n')
    with (d / 'yosys.log').open('w') as log:
        run(yosys_cmd.format(dir=str(d)), shell=True, stdout=log, stderr=log, check=True)
    return json.loads((d / 'opt.json').read_text())['modules'][top]


def reprove(root, proof, manifest, out_dir, defines=None, yosys_cmd=DEFAULT_YOSYS, run=subprocess.run, widen=False, log=print):
    root = Path(root)
    defs = list(manifest.get('defines', [])) + [d for d in (defines or []) if d not in manifest.get('defines', [])]
    idx = index_sources(root, manifest.get('prefer', manifest.get('files', [])) if not manifest.get('rtl_roots') else [])
    cache, decls, problems = {}, [], []
    for row in proof['declarations']:
        mod, src = row['module'], row['source']
        key = (mod, tuple(sorted(row.get('parameters', {}).items())))
        text = (root / src).read_text()
        body = extract_module(text, mod)
        if key not in cache:
            loc = index_sources(root, local_sources(root, src, proof.get('dependency_modules', [])))
            known = set(idx) | set(loc) | set(module_names(text))
            kids = children(body, known - {mod})
            stubs = []
            for k in kids:
                f, t = loc.get(k) or idx.get(k) or (src, text)
                stubs.append(header_stub(extract_module(t, k)))
            m = elaborate(Path(out_dir) / f'p{len(cache)}', mod, body, stubs, row.get('parameters', {}), defs, yosys_cmd, run)
            ports = {pn: ranges(dead_bits(m, pn)) for pn, p in m['ports'].items() if p['direction'] == 'input' and dead_bits(m, pn)}
            cache[key] = ports
            log(mod, row.get('parameters'), 'dead', sum(hi - lo + 1 for v in ports.values() for lo, hi in v))
        new = cache[key]
        old = row['ports']
        for pn, rg in old.items():
            have = {i for lo, hi in new.get(pn, []) for i in range(lo, hi + 1)}
            want = {i for lo, hi in rg for i in range(lo, hi + 1)}
            if want - have:
                problems.append(f"{row['partition_type']} {mod}.{pn}: declared dead bits now live: {sorted(want - have)[:8]}")
        extra = {pn: rg for pn, rg in new.items() if pn not in old}
        r = dict(row)
        r['module_sha256'] = module_hash(root / src, mod)
        r['ports'] = new if widen else old
        decls.append(r)
        if extra and not widen:
            log('note: extra dead inputs not declared (kept out):', {k: v for k, v in extra.items()})
    deps = []
    for d in proof.get('dependency_modules', []):
        d = dict(d)
        d['module_sha256'] = module_hash(root / d['source'], d['module'])
        deps.append(d)
    rec = dict(proof)
    rec.update(schema='opentallas.dead_inputs.v1', verdict='FAIL' if problems else 'PASS',
               defines=defs,      # what the proof was made with; the old proof's list made the bind refuse it (C1X-B)
               dependency_modules=deps, declarations=decls)
    rec['note'] = str(proof.get('note', '')) + ' | RE-PROOF dead_inputs_reprove.py: selected body only, children header stubs, yosys proc+opt (ORFS image)'
    return rec, problems


def plan_ops(plan, rec, proof_rel):
    """plan_ops.v1 replace ops that bring each per-type plan dead_inputs entry (proof == proof_rel) to the re-proved declaration
    (module_sha256 is pinned in the plan too: bind 'missing or mismatched per-type plan dead-input declaration')"""
    from dead_inputs import plan_declaration
    ops = []
    for row in rec['declarations']:
        t = row['partition_type']
        for i, d in enumerate(plan['partition_types'].get(t, {}).get('dead_inputs', [])):
            if d.get('proof') == proof_rel and d.get('module') == row['module'] and d.get('parameters') == row.get('parameters'):
                new = plan_declaration(row, proof_rel)
                if new != d:
                    ops.append({'op': 'replace', 'path': f'/partition_types/{t}/dead_inputs/{i}', 'old': d, 'value': new})
    return ops


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--root', required=True)
    ap.add_argument('--proof', required=True)
    ap.add_argument('--manifest', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--workdir', default=None)
    ap.add_argument('--define', action='append', default=[])
    ap.add_argument('--yosys', default=DEFAULT_YOSYS)
    ap.add_argument('--widen', action='store_true')
    ap.add_argument('--self-check', action='store_true')
    ap.add_argument('--plan', help='plan json: also write plan_ops.v1 for its dead_inputs entries (needs --proof-rel, --ops-out)')
    ap.add_argument('--proof-rel', help='repository-relative path of the proof as named in the plan dead_inputs entries')
    ap.add_argument('--ops-out')
    a = ap.parse_args(argv)
    proof = json.loads(Path(a.proof).read_text())
    man = json.loads((Path(a.root) / a.manifest).read_text()) if not Path(a.manifest).is_absolute() else json.loads(Path(a.manifest).read_text())
    work = a.workdir or (str(Path(a.out).resolve().parent / (Path(a.out).stem + '.work')))
    rec, problems = reprove(a.root, proof, man, work, a.define, a.yosys, widen=a.widen)
    if a.self_check:
        same = all(n['ports'] == o['ports'] for n, o in zip(rec['declarations'], proof['declarations']))
        print('SELF-CHECK', 'IDENTICAL-PORTS' if same and not problems else 'DIFFERENT', *problems)
        return 0 if same and not problems else 1
    if problems:
        print('DEAD-INPUT REPROOF FAIL'); [print(' ', p) for p in problems]
        return 1
    Path(a.out).write_text(json.dumps(rec, indent=1) + '\n')
    if a.plan:
        plan = json.loads(Path(a.plan).read_text())
        ops = plan_ops(plan, rec, a.proof_rel)
        Path(a.ops_out).write_text(json.dumps(dict(schema='plan_ops.v1', tool='tools/die_plan/dead_inputs_reprove.py',
                                                  base=str(a.plan), ops=ops, per_type_ops={}), indent=1) + '\n')
        print('PLAN-OPS', len(ops), '->', a.ops_out)
    print('DEAD_INPUTS_REPROVED', len(rec['declarations']), 'declarations ->', a.out)
    return 0


if __name__ == '__main__':
    sys.exit(main())
