import sys,json,collections,os,xml.etree.ElementTree as E
f,m=sys.argv[1:]; C=collections.Counter(); L=0
for i in E.parse(f).getroot().iter("item"):
    c=i.findtext("category").strip("'").strip() or "M1.S.2"
    if i.findtext("cell").split("$")[0]==m: C[c]+=1
    else: L+=1
j=dict(own_total=sum(C.values()),own=dict(C),libcell=L)
json.dump(j,open(os.path.dirname(f)+"/count.json","w")); print(json.dumps(j))
