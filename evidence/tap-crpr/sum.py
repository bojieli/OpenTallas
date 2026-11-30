import re,sys
for b in open(sys.argv[1]).read().split('R CASE ')[1:]:
    head=b.split('\n')[0]
    c=re.search(r'(-?[\d.]+)\s+-?[\d.]+\s+clock reconvergence pessimism',b)
    s=re.search(r'(-?[\d.]+)\s+slack',b)
    print(head,'| crpr',c.group(1) if c else 'none','| slack',s.group(1) if s else None)
