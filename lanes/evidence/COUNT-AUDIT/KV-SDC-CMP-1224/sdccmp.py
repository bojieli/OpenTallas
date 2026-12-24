import re,sys,json,os,csv
def cmds(path):
    txt=open(path).read().replace("\\\n"," ")
    out=[]
    for l in txt.split("\n"):
        l=l.strip()
        if not l or l.startswith("#"): continue
        out.append(re.sub(r"\s+"," ",l))
    return out
def norm_ports(s):
    return s
def getlist(tok):
    m=re.findall(r"\[(?:get_ports|get_clocks|get_pins)\s+(?:\{([^}]*)\}|(\S+?))\]",tok)
    r=[]
    for a,b in m: r+= (a or b).split()
    return r
def facts(path,nonclk=None,outs=None,clkset=None):
    F={"clk":{},"lat":{},"unc":{},"io":{},"prop":set(),"other":set()}
    assign={}
    for c in cmds(path):
        m=re.match(r"set (\w+) (.*)$",c)
        if m and not c.startswith("set_"):
            assign[m.group(1)]=m.group(2); continue
        w=c.split(" ")[0]
        if w=="create_clock":
            nm=re.search(r"-name (\S+)",c).group(1); per=float(re.search(r"-period (\S+)",c).group(1))
            ports=getlist(c); F["clk"][nm]=(per,tuple(sorted(ports)))
        elif w=="set_clock_latency":
            v=float(re.search(r"set_clock_latency (?:-\w+ )*(-?[\d.]+)",c).group(1))
            cl=getlist(c.replace("[get_clocks","[get_clocks")) or []
            src="-source" in c
            kinds=[k for k in ("-early","-late") if k in c] or ["-early","-late"]
            for k in kinds:
                for x in cl: F["lat"][(x,"source" if src else "network",k)]=v
        elif w=="set_clock_uncertainty":
            typ="setup" if "-setup" in c else ("hold" if "-hold" in c else "both")
            m2=re.search(r"set_clock_uncertainty (.*)$",c)
            nums=re.findall(r"(?<![\w\]])-?\d+\.\d+|(?<=\s)-?\d+(?=\s|$)",c)
            val=None
            mm=re.match(r"set_clock_uncertainty (?:-(?:rise_|fall_)?(?:from|to) \[get_clocks \{?\w+\}?\]\s*)*(?:-(?:setup|hold)\s*)?(-?[\d.]+)",c)
            toks=c.split(" ")
            val=None
            for i,t in enumerate(toks):
                if re.fullmatch(r"-?\d+(\.\d+)?",t): val=float(t)
            frm=re.search(r"-(rise_|fall_)?from \[get_clocks \{?(\w+)\}?\]",c)
            to=re.search(r"-(rise_|fall_)?to \[get_clocks \{?(\w+)\}?\]",c)
            types=[typ] if typ!="both" else ["setup","hold"]
            if frm or to:
                fe=[frm.group(1)] if frm and frm.group(1) else ["rise_","fall_"]
                te=[to.group(1)] if to and to.group(1) else ["rise_","fall_"]
                for a in fe:
                    for b in te:
                        for t in types: F["unc"][(frm.group(2) if frm else "*",a,to.group(2) if to else "*",b,t)]=val
            else:
                tg=getlist(c)
                if not tg:
                    tg=[toks[-1]] if toks[-1] not in("[all_clocks]",) else []
                if "[all_clocks]" in c or not tg: tg=list(clkset or [])
                for x in tg:
                    for t in types: F["unc"][(x,"","","",t)]=val
        elif w in("set_input_delay","set_output_delay"):
            kind="in" if w=="set_input_delay" else "out"
            toks=c.split(" ")
            val=None
            for i,t in enumerate(toks[1:],1):
                if re.fullmatch(r"-?\d+(\.\d+)?",t) and toks[i-1] not in("-clock",): val=float(t); break
            cl=re.search(r"-clock (?:\[get_clocks \{?(\w+)\}?\]|(\w+))",c); cl=cl.group(1) or cl.group(2)
            mm=[k for k in("-min","-max") if k in toks] or ["-min","-max"]
            ports=getlist(c)
            if not ports:
                last=toks[-1]
                if last.startswith("$"): ports=["@"+last[1:]]
                elif last=="[all_outputs]": ports=["@all_outputs"]
                elif last=="[all_inputs]": ports=["@all_inputs"]
            for p in ports:
                for k in mm: F["io"][(kind,cl,k,p)]=val
        elif w=="set_propagated_clock":
            F["prop"]|=set(getlist(c))
        elif w in("current_design",): pass
        else:
            F["other"].add(c)
    F["assign"]=assign
    return F
def expand(F,inputs_noclk,outputs):
    ports_in=inputs_noclk; ports_out=outputs
    io={}
    for (k,cl,mm,p),v in F["io"].items():
        if p.startswith("@"):
            name=p[1:]
            ps=outputs if name=="all_outputs" else inputs_noclk
        else:
            ps=[p]
            allp=ports_in if k=="in" else ports_out
            if p not in allp:
                ex=[q for q in allp if q.startswith(p+"[")]
                if ex: ps=ex
        for q in ps: io[(k,cl,mm,q)]=v
    F["io"]=io
def compare(gen,fin):
    clk=set(fin["clk"])|set(gen["clk"])
    ports_in=sorted({p for (k,c,m,p) in fin["io"] if k=="in" and not p.startswith("@")})
    ports_out=sorted({p for (k,c,m,p) in fin["io"] if k=="out" and not p.startswith("@")})
    expand(gen,ports_in,ports_out); expand(fin,ports_in,ports_out)
    d={}
    d["clock"]=[(n,gen["clk"].get(n),fin["clk"].get(n)) for n in sorted(clk) if gen["clk"].get(n)!=fin["clk"].get(n)]
    d["latency"]=[(k,gen["lat"].get(k),fin["lat"].get(k)) for k in sorted(set(gen["lat"])|set(fin["lat"])) if gen["lat"].get(k)!=fin["lat"].get(k)]
    d["uncert"]=[(k,gen["unc"].get(k),fin["unc"].get(k)) for k in sorted(set(gen["unc"])|set(fin["unc"])) if gen["unc"].get(k)!=fin["unc"].get(k)]
    d["io"]=[(k,gen["io"].get(k),fin["io"].get(k)) for k in sorted(set(gen["io"])|set(fin["io"])) if gen["io"].get(k)!=fin["io"].get(k)]
    d["propagated(flow state, separate)"]=(sorted(gen["prop"]),sorted(fin["prop"]))
    skip=("set_driving_cell","set_load")
    d["other_only_gen"]=sorted(x for x in gen["other"]-fin["other"] if not x.startswith(skip))[:8]; d["other_only_final"]=sorted(x for x in fin["other"]-gen["other"] if not x.startswith(skip))[:8]
    return d
if __name__=="__main__":
    rows=[r for r in csv.DictReader(open(sys.argv[1]),delimiter="\t") if os.path.exists(sys.argv[2]+"/%s.6final.sdc"%r["unit"])]
    out=open(sys.argv[3],"w")
    out.write("unit\tclock_diffs\tlatency_diffs\tuncertainty_diffs\tio_diffs\tio_final_ports\tother_only_gen\tother_only_final\tverdict\n")
    det=open(sys.argv[3]+".detail.txt","w")
    for r in rows:
        u=r["unit"]; fin=facts(sys.argv[2]+"/%s.6final.sdc"%u)
        gen=facts(os.path.expanduser(r["sdc_path"].split(":",1)[1]),clkset=list(fin["clk"]))
        d=compare(gen,fin)
        v="EQUAL" if not (d["clock"] or d["latency"] or d["uncert"] or d["io"] or d["other_only_gen"] or d["other_only_final"]) else "DIFFERENT"
        out.write("\t".join(map(str,[u,len(d["clock"]),len(d["latency"]),len(d["uncert"]),len(d["io"]),len({k[3] for k in fin["io"]}),len(d["other_only_gen"]),len(d["other_only_final"]),v]))+"\n")
        det.write("== %s %s\n"%(u,v))
        for k,x in d.items(): det.write("  %s: %s\n"%(k,json.dumps(x[:12] if isinstance(x,list) else x,default=str)[:1500]))
    print(open(sys.argv[3]).read())
