from collections import Counter
from itertools import combinations
for k in range(3,15):
 C=Counter()
 bydef={}
 for a in combinations(range(1,17),k-1):
  x=(0,)+a
  plus=Counter(i+j for i in x for j in x); d=k-max(plus.values())
  if not d: continue
  minus=Counter(i-j for i in x for j in x)
  delta=(sum(t**3 for t in minus.values())-sum(t**3 for t in plus.values()))//6
  C[delta]+=1
  bydef[d]=min(bydef.get(d,(10**9,)),(delta,x))
 print(k,sorted(C.items())[:4],bydef)
