import re,os,sys
S="/srv/opentallas-scratch2/claude/DIECOMP/E4E5/census"; W="/srv/opentallas-scratch2/claude/HEAD-SEAMTRIM"
src=open(S+"/report.py").read()
src=src.replace('R = "/srv/opentallas-scratch2/claude/DIECOMP/E4E5/census"','R = "%s/run"'%W)
src=src.replace('    cls = {}\n    cons = []','    cls = {}\n    PB = []\n    cons = []')
# record forwarded and plain bit detail
src=src.replace('                tapd = hi\n                used = [(s, o["kmin"]), (fi, fo["rise_max"][0])]\n',
 '                tapd = hi\n                used = [(s, o["kmin"]), (fi, fo["rise_max"][0])]\n                DET[corner] = dict(fi=fi, fit=inst[fi], fport=fport, dtap=o["kmin"], ftap=fo["rise_max"][0], fchain=fo["rise_max"][1], fchain_min=fo["rise_min"][1], amin=o["amin"], amax=o["amax"], h=i["h"], s=i["s"], hi=hi, lo=lo, tl=tl["late_ps"], tf=tf["late_ps"])\n')
src=src.replace('        res, kind, margins = {}, "plain", {}\n','        res, kind, margins = {}, "plain", {}\n        DET = {}\n')
src=src.replace('            cons.append((tuple(base + [kind]), s, d,','            PB.append(dict(k=base+[kind], s=s, d=d, sn=sn, dn=dn, m={c: margins[c][:2] for c in ("tt","ff")}, det=DET))\n            cons.append((tuple(base + [kind]), s, d,')
src=src.replace('    # die-only re-solve','    import pickle; pickle.dump(PB, open("%s/perbit.pkl", "wb"))\n    return\n    # die-only re-solve'%W)
src=src.replace('def fetch():','def fetch():\n    return {}\ndef _fetch():')
exec(compile(src,"report_perbit","exec"),{"__name__":"__main__"})
