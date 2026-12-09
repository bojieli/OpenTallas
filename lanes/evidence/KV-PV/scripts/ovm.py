import re,sys
K=sys.argv[1]
exec(open("facing.py").read().split("out=[]")[0].replace("float(sys.argv[2]) if len(sys.argv)>2 else 40.0","40.0"))
bad=[(a[0][:30],b[0][:30],round(min(a[4],b[4])-max(a[2],b[2]),1),round(min(a[5],b[5])-max(a[3],b[3]),1)) for n,a in enumerate(I) for b in I[n+1:] if min(a[4],b[4])-max(a[2],b[2])>-2 and min(a[5],b[5])-max(a[3],b[3])>-2]
print("macros",len(I),"overlap/abut<2um",bad)
for i in I: print("  %-34s %7.1f %7.1f %7.1f %7.1f"%(i[0][:34],i[2],i[3],i[4],i[5]))
