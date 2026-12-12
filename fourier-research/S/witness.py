"""Integer comparison independent of optimized scan. The rounded roots satisfy error <1 per coordinate (see roots.py)."""
from roots import cs
from itertools import permutations
from math import factorial,isqrt
import mpmath as mp
def enclosure(p,A,B):
    k=len(A)
    c=[0]*p
    for q in permutations(range(k)):
        d=sum(A[i]*B[q[i]] for i in range(k))%p
        c[d]+=(-1)**sum(x>y for i,x in enumerate(q) for y in q[i+1:])
    r,s=(sum(a*b for a,b in zip(c,row)) for row in zip(*(cs(i,p) for i in range(p))))
    w=isqrt(r*r+s*s)
    # absolute error <= sqrt(2)*k!, use 2*k!
    return [w-2*factorial(k),w+2*factorial(k)+1]
def report(p,A,B):
    mp.mp.dps=80
    k=len(A);I=list(range(k))
    z=mp.exp(2j*mp.pi/p)
    def MM(A,B):
        return mp.matrix([[z**(a*b%p) for b in B] for a in A])
    M=MM(A,B);L=MM(I,I)
    X=enclosure(p,A,B); Y=enclosure(p,I,I)
    print('p',p,'A',A,'B',B)
    print('det scaled by 2^56',X,Y)
    print('det ratios',mp.nstr(abs(mp.det(M)/mp.det(L)),45))
    print('smin ratios',mp.nstr(mp.svd(M,compute_uv=False)[k-1]/mp.svd(L,compute_uv=False)[k-1],45))
    if p==67: assert X[1]*12<Y[0]
if __name__=='__main__':
    report(67,[0,1,3,53],[0,6,31,42])
    report(11,[0,1,3,4],[0,1,3,7])
    report(19,[0,1,2,3,5,7,16],[0,1,5,7,10,13,15])
