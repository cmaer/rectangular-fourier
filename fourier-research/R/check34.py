"""Standalone exact 3-by-4 comparison for the remaining odd primes p <= 47.
Python 3.9+ stdlib. Run python check34.py > check34.csv.
No input files. Component errors and tolerances are proved in peer.md.
"""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, isqrt

Q=10**20
def atan_bounds(d):
    # even number of alternating terms ends on a negative term
    lo=sum(F((-1)**i,(2*i+1)*d**(2*i+1)) for i in range(24))
    return lo,lo+F(1,49*d**49)
a,b=atan_bounds(5)
c,d=atan_bounds(239)
lo,hi=16*a-4*d,16*b-4*c
assert 3<lo<hi<F(22,7)
def roots(p):
    x,y=[],[]
    for k in range(p):
        signed=k if 2*k<p else k-p
        theta=F(2*signed,p)*lo
        for j,out in enumerate((x,y)):
            terms=sum((-1)**(i//2)*theta**i/factorial(i) for i in range(j,41,2))
            approx=round(Q*terms)
            assert abs(terms*Q-approx)+Q*(hi-lo+F(4**41,factorial(41)))<1
            out.append(approx)
    return x,y

def interval_steps(S,p):
    k=len(S)
    return {u for u in range(1,p) if any(all((a+j*u)%p in S for j in range(1,k)) for a in S)}

def tables(a,p,X,Y):
    def det2(b,c):
        # square of scaled norm of the three-by-three minor
        u,v,w=b,c,a*b%p
        t=a*c%p
        i,h=(u+t)%p,(v+w)%p
        re=X[i]-X[h]-X[u]-X[t]+X[v]+X[w]
        im=Y[i]-Y[h]-Y[u]-Y[t]+Y[v]+Y[w]
        return re*re+im*im
    E2=[6*Q-2*(X[k]+X[a*k%p]+X[(a-1)*k%p]) for k in range(p)]
    E3=[[det2(b,c) for c in range(p)] for b in range(p)]
    return E2,E3

def test(p):
    X,Y=roots(p)
    total=equal=0
    min2=min3=None
    for a in range(2,p):
        A,B=tables(a,p,X,Y)
        steps=interval_steps({0,1,a},p)
        for b,c,d in combinations(range(1,p),3):
            s2=A[b]+A[c]+A[d]+A[c-b]+A[d-b]+A[d-c]
            s3=B[b][c]+B[b][d]+B[c][d]+B[c-b][d-b]
            if total==0:
                ref2,ref3=s2,s3
                assert (a,b,c,d)==(2,1,2,3)
            total+=1
            diff2,diff3=s2-ref2,s3-ref3
            if diff2<=72 or diff3<=1200*Q:
                assert abs(diff2)<=72 and abs(diff3)<=1200*Q,(p,a,b,c,d)
                assert any((u*v)%p==1 for v in interval_steps({0,b,c,d},p) for u in steps)
                equal+=1
            else:
                min2=diff2 if min2 is None else min(min2,diff2)
                min3=diff3 if min3 is None else min(min3,diff3)
    assert total==(p-2)*(p-1)*(p-2)*(p-3)//6
    print(p,total,equal,min2-72,min3-1200*Q,sep=',',flush=True)

if __name__=='__main__':
    print('p,pairs,certified_interval_ties,min_gap2_scaled_by_Q_lower,min_gap3_scaled_by_Q2_lower')
    for p in range(7,48,2):
        if all(p%k for k in range(2,isqrt(p)+1)): test(p)
