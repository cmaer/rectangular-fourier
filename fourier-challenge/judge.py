"""Check one proposed reversal of the rectangular Fourier conjecture.
Python 3.10+ standard library, no fixed precision, exponential in minor size.
Run python judge.py proposal.json . --square-demo allows a square for testing only.
"""
import argparse,json
from collections import defaultdict
from math import isqrt,factorial
from fractions import Fraction as Q
from itertools import combinations

def energy(p,A,B,j):
    """Sum principal Gram determinants by the signed subset recurrence in Z[C_p]."""
    total=[0]*p
    for rows in combinations(A,j):
        dp={0:{0:1}}
        for a in rows:
            nxt=defaultdict(lambda: defaultdict(int))
            for taken,poly in dp.items():
                for i,c in enumerate(rows):
                    if taken>>i&1:continue
                    dest=nxt[taken|1<<i]
                    sign=(-1)**((taken>>(i+1)).bit_count())
                    if a==c:
                        for d,v in poly.items():dest[d]+=sign*v*len(B)
                    else:
                        for b in B:
                            offset=(a-c)*b
                            for d,v in poly.items():dest[(d+offset)%p]+=sign*v
            dp=nxt
        for d,v in dp[(1<<j)-1].items():total[d]+=v
    return total

def angle_bounds(terms):
    def arctan(n):
        v=sum(Q((-1)**t,(2*t+1)*n**(2*t+1)) for t in range(terms))
        return v,v+Q(1,(2*terms+1)*n**(2*terms+1))
    a,b=arctan(5);c,d=arctan(239)
    return 16*a-4*d,16*b-4*c

def certify(poly):
    """Enclose the true real value at exp(2*pi*i/p) with dyadic endpoints."""
    p=len(poly)
    if len(set(poly))==1: return dict(sign='equal',reason='multiple of the cyclotomic polynomial')
    if any(poly[-i]!=poly[i] for i in range(1,p)):raise ArithmeticError('non-real group-ring element')
    bits=64
    while True:
        D=1<<bits
        lo,hi=angle_bounds(bits//2)
        P=round(D*lo)
        if not max(abs(P-lo*D),abs(P-hi*D))<1:raise ArithmeticError('pi bound')
        degree=bits
        if 4**(degree+1)*D>=factorial(degree+1):raise ArithmeticError('Taylor bound')
        dot=err=0
        for i in range(p//2+1):
            v=poly[i]*(2 if i else 1)
            if not v:continue
            # cos at a rational angle by even Taylor recurrence.
            a=Q(2*i*P,p*D)
            term=s=Q(1)
            for k in range(2,degree+1,2):
                term*= -a*a/(k*(k-1));s+=term
            dot+=v*round(s*D)
            err+=3*abs(v) # sum of angle, remainder and rounding errors <2.5
        if abs(dot)>err:
            return dict(sign='positive' if dot>0 else 'negative',numerator_interval=[dot-err,dot+err],denominator=D)
        # For prime p only a constant coefficient list vanishes exactly.
        bits*=2

def check(q,square_demo=False):
    p,A,B,j=(q[k] for k in ('p','A','B','j'))
    if type(p)!=int or p<2 or any(p%i==0 for i in range(2,isqrt(p)+1)):raise ValueError('p must be prime')
    for v in (A,B):
        if type(v)!=list or any(type(x)!=int or x<0 or x>=p for x in v) or len(set(v))!=len(v):
            raise ValueError('provide distinct integer residues in [0,p)')
    m,n=len(A),len(B)
    if type(j)!=int or not 2<=j<=m<=n<p or (m==n and not square_demo):raise ValueError('require 2 <= j <= m < n < p')
    x=energy(p,A,B,j);y=energy(p,range(m),range(n),j)
    out=certify([a-b for a,b in zip(x,y)])
    out.update(in_scope=m<n,refutes=(m<n and out['sign']=='negative'))
    return out
if __name__=='__main__':
    s=argparse.ArgumentParser(description=__doc__)
    s.add_argument('proposal')
    s.add_argument('--square-demo',action='store_true')
    args=s.parse_args()
    with open(args.proposal,encoding='utf8') as file:print(json.dumps(check(json.load(file),args.square_demo),indent=2))
