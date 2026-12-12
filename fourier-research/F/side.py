"""Three side experiments. Only the standard library."""
from math import prod,log2,factorial
from extensions import cs,minors
from itertools import combinations
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def M(p):
    if sum(v>0 for v in p)<=1:return 0
    val=sum(p)*100
    for a in range(1,len(p)):
        l=tuple(v if (a&j).bit_count()%2==0 else 0 for j,v in enumerate(p))
        r=tuple(v-u for v,u in zip(p,l))
        if min(sum(l),sum(r)):val=min(val,min(sum(l),sum(r))+M(l)+M(r))
    return val
def run():
    for n in range(1,4):
        N=1<<n; ans=[]
        for k in range(1<<(N-1)): # sign at last coordinate fixed
            w=tuple(sum((-1)**(((k>>i)&1)+(j&i).bit_count()) for i in range(N))**2 for j in range(N))
            cost=M(w)
            if cost:ans.append((sum(t*log2(N*N/t) for t in w if t)/cost,k,w))
        print('mistake n,max(bits/cost),witness',n,max(ans,default=None))
    p=13;I=list(range(4));J=[0,1,3,11];co=[tuple(cs(i,p)) for i in range(p)]
    def orbitbounds(A):
        bounds=[minors(p,I,[u*x%p for x in A],4,co) for u in range(1,7)]
        return tuple(prod(sorted(row)[:4]) for row in zip(*bounds))
    X,Y=orbitbounds(I),orbitbounds(J)
    print('Galois 4 smallest |det| products ratio bounds squared',Y[0]/X[1],Y[1]/X[0])
    assert Y[1]<X[0]
    for seed in [1,3,5,7,19,171]:
        out=[]
        for m in [6,10,14]:
            N=2**m; state=seed; val=[]
            for t in range(N):
                val.append(log2(state.bit_count())-t.bit_count())
                state^=state<<1
            out.append((m,round(sum(abs(x) for x in val)/N,5),round(max(map(abs,val)),5)))
        print('seed,log-weight error (r,mean abs,max abs)',seed,out)
if __name__=='__main__': run()
