import re,os,sys
S="/srv/opentallas-scratch2/claude/DIECOMP/E4E5/census"; W="/srv/opentallas-scratch2/claude/HEAD-SEAMTRIM"
src=open(S+"/report_v2.py").read()
_o=src
def _chk(a): assert a in _o, a
_chk('R = "/srv/opentallas-scratch2/claude/DIECOMP/E4E5/census"')
src=src.replace('R = "/srv/opentallas-scratch2/claude/DIECOMP/E4E5/census"','R = "%s/run2"'%W)
_chk('    cls = {}\n    cons = []')
src=src.replace('    cls = {}\n    cons = []','    cls = {}\n    PB = []\n    cons = []')
# record forwarded and plain bit detail
_chk('                tapd = hi\n                used = [(s, o["kmin"]), (fi, fo["rise_max"][0])]\n')
src=src.replace('                tapd = hi\n                used = [(s, o["kmin"]), (fi, fo["rise_max"][0])]\n',
 '                tapd = hi\n                used = [(s, o["kmin"]), (fi, fo["rise_max"][0])]\n                DET[corner] = dict(fi=fi, fit=inst[fi], fport=fport, dtap=o["kmin"], ftap=fo["rise_max"][0], fchain=fo["rise_max"][1], fchain_min=fo["rise_min"][1], amin=o["amin"], amax=o["amax"], h=i["h"], s=i["s"], hi=hi, lo=lo, tl=tl["late_ps"], tf=tf["late_ps"])\n')
_chk('        res, kind, margins = {}, "plain", {}\n')
src=src.replace('        res, kind, margins = {}, "plain", {}\n','        res, kind, margins = {}, "plain", {}\n        DET = {}\n')
_chk('            cons.append((tuple(base + [kind]), s, d,')
src=src.replace('            cons.append((tuple(base + [kind]), s, d,','            PB.append(dict(k=base+[kind], s=s, d=d, sn=sn, dn=dn, m={c: margins[c][:2] for c in ("tt","ff")}, det=DET))\n            cons.append((tuple(base + [kind]), s, d,')
_chk('    # die-only re-solve')
src=src.replace('    # die-only re-solve','    import pickle; pickle.dump(PB, open("%s/perbit2.pkl", "wb"))\n    return\n    # die-only re-solve'%W)
_chk('def fetch():')
src=src.replace('def fetch():','def fetch():\n    return {}\ndef _fetch():')
exec(compile(src,"report_perbit","exec"),{"__name__":"__main__"})
