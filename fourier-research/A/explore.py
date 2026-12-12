from collections import Counter
from itertools import combinations
from fractions import Fraction
for k in range(3,14):
 def tests():
  for a in combinations(range(1,16),k-1):
   x=(0,)+a
   plus=Counter(i+j for i in x for j in x); d=k-max(plus.values())
   if not d:continue
   minus=Counter(i-j for i in x for j in x)
   delta=sum(t**3 for t in minus.values())-sum(t**3 for t in plus.values())
   yield Fraction(delta,k*k*d),delta,d,x
 print(k,min(tests()))
