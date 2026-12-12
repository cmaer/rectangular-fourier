"""S2, S5 integer/rational checks. No floating point dependencies."""
from fractions import Fraction as Q
from math import factorial

def bessel(n,m=12):
    # I_n(1) series. omitted terms bounded by twice the first.
    term=lambda j: Q(1,2**(2*j+n)*factorial(j)*factorial(j+n))
    s=sum(term(j) for j in range(m))
    return s,s+2*term(m)

def entropylower():
    e_upper=sum(Q(1,factorial(j)) for j in range(12))+Q(2,factorial(12))
    low=0
    for j in range(4):
        a,b=bessel(j)[0],bessel(j+1)[1]
        assert a>b
        z=(a-b)/(a+b)
        log_lower=2*sum(z**(2*i+1)/Q(2*i+1) for i in range(15))
        low+=2*(a-b)*log_lower/e_upper
    assert low>Q(1047,1000)
    print('S2 d(1) exceeds',low*10**9//1,'/1e9')

def Dvals(p,A):
    return [0]+[2*sum((a+x)%p in A for a in A)-(p-3)//2 for x in range(1,p)]
def trace3(p,D):
    return p*sum(D[a]*D[b]*D[(-a-b)%p] for a in range(p) for b in range(p))
def check_relaxed(p,side):
    from roots import cs
    from math import isqrt
    D=[0]+[1 if min(a,p-a) in side else -1 for a in range(1,p)]
    assert sum(D)==0
    c=[list(cs(i,p))[0] for i in range(p)]
    hi=max(sum(D[a]*c[(a*j)%p] for a in range(p)) for j in range(1,p))+p
    assert hi<isqrt(p<<112)
    print('S5 relaxed',p,'ceiling',hi,'/2^56','trace cube',trace3(p,D))
if __name__=='__main__':
    entropylower()
    vals=Dvals(17,[0,1,2,3,4,6,11,13])
    print('S5 signed difference vector',vals,'trace cube',trace3(17,vals))
    assert trace3(17,vals)==-816
    check_relaxed(37,[1,4,7,9,10,12,14,15,17])
    check_relaxed(41,[1,4,7,9,10,12,15,17,18,20])
