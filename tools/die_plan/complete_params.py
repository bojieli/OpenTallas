"""complete_params.py  (SVC-RTL 12-25)  A dead-input declaration has to name EVERY parameter of its module: the bind compares the full set.
Adds parameters the module has gained since the declaration was written, with the module's own default under the define list.  Only integer
defaults of 32 bits are added; anything else, or a declared parameter the module no longer has, stops."""
import json, os, subprocess, tempfile
from pathlib import Path


def defaults(root, source, module, defines, yosys):
    with tempfile.TemporaryDirectory(dir='/dev/shm') as w:
        inc = f'-I{Path(root) / Path(source).parent} -I{root}'
        run = f"read_verilog -sv {inc} {' '.join('-D' + d for d in defines)} {Path(root) / source}\nproc\nwrite_json {w}/m.json\n"
        Path(w, 'r.ys').write_text(run)
        r = subprocess.run([yosys, '-Q', '-T', '-s', f'{w}/r.ys'], capture_output=True, text=True, cwd=root)
        if r.returncode:
            raise SystemExit(f'complete_params: yosys on {source}: ' + (r.stderr or r.stdout)[-400:])
        return json.load(open(f'{w}/m.json'))['modules'][module].get('parameter_default_values', {})


def complete(rows, root, defines, yosys=None):
    """rows: declarations with module, source, parameters; changed in place; returns the lines to report"""
    yosys = yosys or os.environ.get('YOSYS') or str(Path.home() / '.local/opentallas-tools/yosys-0.68/bin/yosys')
    cache, said = {}, []
    for r in rows:
        k = (r['source'], r['module'])
        if k not in cache:
            cache[k] = defaults(root, *k, defines, yosys)
        have, want = r.setdefault('parameters', {}), cache[k]
        gone = sorted(set(have) - set(want))
        if gone:
            raise SystemExit(f"complete_params: {r['module']} has no parameter {gone}")
        for p in sorted(set(want) - set(have)):
            v = want[p]
            if not isinstance(v, str) or len(v) != 32 or set(v) - set('01'):
                raise SystemExit(f"complete_params: {r['module']}.{p}: default {v!r} is not a 32-bit integer")
            have[p] = str(int(v, 2) - (int(v[0]) << 32))
            said.append(f"{r['module']}.{p}={have[p]}")
        r['parameters'] = dict(sorted(have.items()))
    return sorted(set(said))
