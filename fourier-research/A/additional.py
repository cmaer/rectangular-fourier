"""Small exploratory experiments unrelated to the A1 validation domain."""
from itertools import combinations
from collections import Counter
from math import sqrt,gcd
# A2
for n in range(3,13):
    c=0; failures=0
    for k in range(3,n):
        for y in combinations(range(n),k):
            pl=Counter(a+b for a in y for b in y)
            mi=Counter(a-b for a in y for b in y)
            delta=sum(i*i*sqrt(i) for i in mi.values())-sum(i*i*sqrt(i) for i in pl.values())
            c+=1
            failures+=delta < -1e-5
    print('A2',n,c,failures)
# A3
for d in range(1,21,2):
    j=0
    while ((j*d).bit_count()&1)==0:j+=1
    print('A3',d,j)
# A4
for p in (3,5,7,11,13,17,19):
    R={x*x%p for x in range(1,p)}
    c=Counter((x-y)%p for x in R for y in R if x!=y)
    print('A4',p,[c[i] for i in range(1,p)])
# A5
for n in range(1,11):
    print('A5',n,sum(gcd(i,j)==1 for i in range(1,n+1) for j in range(1,n+1)))
