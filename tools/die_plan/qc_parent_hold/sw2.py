import glob,re,os,sys
for d in sorted(glob.glob("/srv/opentallas-scratch2/claude/DIE-PORT-HOLD/qcout/"+sys.argv[1]+"/")):
    print("==",os.path.basename(d.rstrip("/")),"DONE" if os.path.exists(d+"run.log") else "RUNNING")
    offs=sorted({re.search(r"h_to_(.*)\.rpt",f).group(1) for f in glob.glob(d+"h_to_*.rpt")},key=lambda x:[float(y.replace("m","-")) for y in x.split("_")])
    print("offsets(l0_l1_l2_l3) hold_into setup_into hold_from setup_from")
    for o in offs:
        r=[]
        for k in ("h_to","s_to","h_from","s_from"):
            try: t=open(f"{d}{k}_{o}.rpt").read()
            except Exception: r.append("-"); continue
            m=re.findall(r"(-?\d+\.\d+) \((?:MET|VIOLATED)\)",t); r.append(m[0] if m else "none")
        print(o,*r)
