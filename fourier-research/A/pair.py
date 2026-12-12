from itertools import combinations
from collections import Counter
from fractions import Fraction
def energy(a,b):
 c=Counter(i-j for i in a for j in b); return sum(t**3 for t in c.values()),max(c.values())
for k in range(2,10):
 u=[(0,)+x for x in combinations(range(1,11),k-1)]; L=[energy(x,x)[0] for x in u]
 mins={}
 for i,a in enumerate(u):
  for j in range(i):
   b=u[j]; e,m=energy(a,b); d=k-m
   mins[d]=min(mins.get(d,(10**5,)), (Fraction(L[i]+L[j]-2*e,12),a,b))
 print(k,mins)
