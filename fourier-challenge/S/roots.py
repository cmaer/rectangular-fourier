"""Prove each integer cosine/sine coordinate differs from 2^56 times the true one by <1 by rational Taylor bounds."""
from fractions import Fraction as Q
import sys
def arctan_ends(x,m=26):
    total=sum((-1)**k*x**(2*k+1)/(2*k+1) for k in range(m))
    return total,total+x**(2*m+1)/(2*m+1)
a,b=arctan_ends(Q(1,5));c,d=arctan_ends(Q(1,239))
lo=16*a-4*d;hi=16*b-4*c # Machin
scale=2**90
P=round(scale*lo)
assert max(abs(P-scale*hi),abs(P-scale*lo))<1
def cs(i,p):
    # |x|<=pi, 48 terms of exp(ix) using exact scaled integer arithmetic
    w=2*P*(i if 2*i<p else i-p)
    v=scale*p
    # compute polynomial of degree 47 in i x via Horner in common denominator
    r,s,u=1,0,1
    for j in range(47,0,-1):
        u*=j*v
        r,s=u-w*s,w*r
    # error <= 4^48/48! < 2^-100. plus phase approximation <2^-90
    for t in [r,s]:
        ans=round(Q(t<<56,u))
        assert 2*abs((t<<56)-ans*u)<=u
        yield ans
if __name__=='__main__':
    low,high=map(int,sys.argv[1:])
    for p in range(low,high+1):
        if all(p%k for k in range(2,p)):
            print(p,flush=True)
            for i in range(p):print(*cs(i,p))
