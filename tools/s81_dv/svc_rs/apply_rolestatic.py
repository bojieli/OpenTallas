#!/usr/bin/env python3
"""S10-SVC OT_SVC_RS_ROLE_STATIC: the rs slice's role register becomes the constant-folding wire rs_role(sid) (default off).
Under the define role has no flop (so no reset value 0: it is rs_role(sid) during reset too); pvs / pf stay registered.
With no define the preprocessed text is unchanged.  OT_SVC_RS_ROLE_MUT (bench negative control): a wrong role constant.
usage: apply_rolestatic.py FILE.sv [OUT.sv]   (in place without OUT; refuses if already applied or no role register found)"""
import re, sys
from pathlib import Path
PAT = re.compile(r"(?P<a>[ \t]*always @\(posedge ck or negedge rn\) if \(!rn\) begin )role <= '0; (?P<rst>[^\n]*? end\n)"
                 r"(?P<e>[ \t]*else begin )role <= rs_role\(sid\); (?P<run>[^\n]*? end\n)")
def sub(m):
    old = m.group(0)
    ind = re.match(r'[ \t]*', old).group(0)
    new = (ind + '// S10-SVC: sid is a strap, so role is a constant of the instance (no flop, no 1024-endpoint fan-out cone)\n'
           '`ifdef OT_SVC_RS_ROLE_MUT\n' + ind + "assign role = rs_role(sid ^ 4'd1);              // bench negative control\n"
           '`else\n' + ind + 'assign role = rs_role(sid);\n`endif\n'
           + m.group('a') + m.group('rst') + m.group('e') + m.group('run'))
    return '`ifdef OT_SVC_RS_ROLE_STATIC\n' + new + '`else\n' + old + '`endif\n'
def main():
    p = Path(sys.argv[1]); out = Path(sys.argv[2]) if len(sys.argv) > 2 else p
    s = p.read_text()
    if 'OT_SVC_RS_ROLE_STATIC' in s: sys.exit('already applied: %s' % p)
    s, n = PAT.subn(sub, s)
    if not n: sys.exit('no role register in %s' % p)
    out.write_text(s); print('%s: %d role register block(s)' % (p.name, n))
if __name__ == '__main__':
    main()
