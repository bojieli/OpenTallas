import json,sys
j=json.load(open(sys.argv[1])); out=[]
sys.path.insert(0,'.')
exec(open('lagtrace.py').read().split('def main')[0])
a=T(sys.argv[2])
for k,b in a.sinks():
    if k[0]!='TOP' and k[1]=='rsi':
        for s,w in a.src(b):
            if s[0]=='top' and s[1]!='arst_n' and not s[1].startswith('clk'): out.append([s[1],s[2]])
out=sorted(map(list,set(map(tuple,out)))); json.dump(out,open(sys.argv[1].replace('.json','.rsi.json'),'w')); print('rsi bits',len(out))
