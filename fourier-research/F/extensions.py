"""Second verification through Leibniz minors. Only stdlib. From F/ run python extensions.py."""
from itertools import permutations, combinations
from math import factorial,isqrt
from pathlib import Path
from csv import writer
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent.parent/'S'))
from roots import cs
def minors(p,A,B,j,co):
    perms=[]
    for perm in permutations(range(j)):
        inv=sum(perm[a]>perm[b] for a,b in combinations(range(j),2))
        perms.append((perm,(-1)**inv))
    lo=hi=0
    for x in combinations(A,j):
        for y in combinations(B,j):
            a=b=0
            for perm,s in perms:
                t=sum(x[i]*y[perm[i]] for i in range(j))%p
                a+=s*co[t][0]; b+=s*co[t][1]
            d=isqrt(a*a+b*b); err=2*factorial(j)
            lo+=max(0,d-err)**2; hi+=(d+err+1)**2
    return lo,hi
if __name__=='__main__':
    p=67;X=[0,1,3,53];Y=[0,6,31,42]
    co=[tuple(cs(i,p)) for i in range(p)]
    out=writer(sys.stdout,lineterminator='\n')
    out.writerow('fixed,added,j,lo,hi,interval_lo,interval_hi,ratio'.split(','))
    for j in [2,3,4]:
        for s,x,y in [('A',X,Y),('B',Y,X)]:
            L,H=minors(p,range(4),range(5),j,co)
            for t in range(p):
                if t in y:continue
                a,b=minors(p,x,y+[t],j,co)
                assert a>H
                out.writerow([s,t,j,a,b,L,H,'%.12g'%((a+b)/(L+H))])
