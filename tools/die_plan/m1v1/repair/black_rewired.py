# black_rewired.py WORK_O ROUND_DIR : blacklist every planned move on a net the route check says the router rewired.  The refusal
# names only a few nets, so the full list comes from black_all.py (SF-SVC-DSFD): router_changed*.odb against the checked db.
import sys,json,os,subprocess
W,N=sys.argv[1:]; B=os.path.dirname(os.path.abspath(__file__))
if "router rewired net(s)" not in open(N+"/rb.log").read(): print("REWIRED none"); sys.exit()
p=subprocess.run(["docker","run","--rm","--network","none","--memory","%sg"%os.environ.get("MEM","40"),"-u","%d:%d"%(os.getuid(),os.getgid()),"-e","HOME=/tmp",
    "-v",os.path.abspath(N)+":/w","-v",B+":/t:ro","openroad/orfs:asap7lock","/OpenROAD-flow-scripts/tools/install/OpenROAD/bin/openroad","-python","-no_init","-exit","/t/black_all.py"],capture_output=True,text=True)
open(N+"/black_all.log","w").write(p.stdout+p.stderr)
if p.returncode or not os.path.exists(N+"/rewired.json"): print("REWIRED list failed, see",N+"/black_all.log"); sys.exit(1)
nets={x.replace("\\","") for x in json.load(open(N+"/rewired.json"))}
hit={(a,b) for a,b,n in json.load(open(N+"/done.json")) if n.replace("\\","") in nets}
bl=json.load(open(W+"/black.json")) if os.path.exists(W+"/black.json") else []
k=0
for q in json.load(open(W+"/plan.json")):
    if (int(round(q["x"]*1000)),int(round(q["y"]*1000))) in hit: bl.append([round(q["x"],4),round(q["y"],4),q["dx_nm"]]); k+=1
json.dump(bl,open(W+"/black.json","w")); print("REWIRED nets",len(nets),"moves blacklisted",k)
