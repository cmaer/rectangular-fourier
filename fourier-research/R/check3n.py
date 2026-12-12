"""Pruned direct comparison for 3xn, 5<=n<=8. Uses check34 constants only.
python check3n.py >check3n.csv  (do not enable -O)
"""
from itertools import combinations
from math import comb, factorial,isqrt
from fractions import Fraction as F
from check34 import Q,lo,hi,interval_steps
import sys
D=10**30
den=D**40*factorial(40)
co=[(-1)**(i//2)*(factorial(40)//factorial(i))*D**(40-i) for i in range(41)]
assert (hi-lo+F(1,D)+F(4**41,factorial(41)))*Q<F(1,2)

def fastroots(p):
    X,Y=[],[]
    for i in range(p):
        x=round(2*(i if 2*i<p else i-p)*lo*D/p)
        assert abs(x)<4*D
        for j,out in ((0,X),(1,Y)):
            s=0
            for k in range(40-j,j-1,-2): s=s*x*x+co[k]
            if j:s*=x
            out.append((Q*s+den//2)//den)
    return X,Y

def canonical(a,p):
    # all choices for normalizing two row labels to 0,1
    return min((k-i)*pow(j-i,-1,p)%p for i,j,k in
               ((0,1,a),(1,0,a),(0,a,1),(a,0,1),(1,a,0),(a,1,0)))==a

def run(n,p):
    X,Y=fastroots(p)
    e2,e3=12*comb(n,2),300*comb(n,3)
    rows=nodes=ties=0
    def calc(a):
        A=[6*Q-2*(X[k]+X[a*k%p]+X[(a-1)*k%p]) for k in range(p)]
        def B(b,c):
            i,j=a*b%p,a*c%p
            r,s=(b+j)%p,(c+i)%p
            u=X[r]-X[s]-X[b]-X[j]+X[c]+X[i]
            v=Y[r]-Y[s]-Y[b]-Y[j]+Y[c]+Y[i]
            return u*u+v*v
        return A,B
    A,B=calc(2)
    ref2=sum(A[j-i] for i,j in combinations(range(n),2))
    ref3=sum(B(j-i,k-i) for i,j,k in combinations(range(n),3))
    lim2,lim3=ref2+e2,ref3+e3*Q
    for a in range(2,p):
        if not canonical(a,p):continue
        rows+=1
        A,B=calc(a)
        steps=interval_steps({0,1,a},p)
        def walk(S,h,s2,s3):
            nonlocal nodes,ties
            if len(S)==n:
                assert abs(s2-ref2)<=e2 and abs(s3-ref3)<=e3*Q,(n,p,a,S,s2-ref2,s3-ref3)
                assert any((u*v)%p==1 for v in interval_steps(set(S),p) for u in steps),(n,p,a,S)
                ties+=1
                return
            for k in range(S[-1]+h,p-(n-len(S))*h+1):
                nodes+=1
                t2=s2+sum(A[k-i] for i in S)
                t3=s3
                for i,j in combinations(S,2):
                    t3+=B(j-i,k-i)
                    if t3>lim3 and t2>lim2:break
                if t3>lim3 and t2>lim2:continue
                walk(S+(k,),h,t2,t3)
        for h in range(1,p//n+1):walk((0,h),h,A[h],0)
    print(n,p,rows,nodes,ties,sep=',',flush=True)

if __name__=='__main__':
    print('n,p,canonical_rows,candidate_extensions,interval_ties')
    for n in range(5,int(sys.argv[1])+1 if len(sys.argv)>1 else 9):
        S2=sum((i-j)**2 for i,j in combinations(range(n),2))
        S3=sum(((i-j)*(j-k)*(i-k))**2 for i,j,k in combinations(range(n),3))
        # choose an integer safely above all three strict bounds
        cutoff=1
        while (cutoff**2<=9*hi**2*2*S2/n or cutoff<=hi**2*S2/(2*(n-1))
               or cutoff**4<=6**4*(2*hi)**6*S3/32**2):
            cutoff+=1
        for p in range(n+2,cutoff):
            if all(p%k for k in range(2,isqrt(p)+1)):run(n,p)
