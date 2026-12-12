"""Adaptive search on balanced functions of linearly mixed input bits.

Working on the small domain is exact for surjective maps. Correlation r^k
for a character pulled back to support of size k. Floats for screening only.
"""
import json,sys
import numpy as np
from scipy.linalg import hadamard
from mpmath import mp
rng=np.random.default_rng(771274)
B=512
R=np.array([0.50,0.70,0.85,0.92,0.97,0.99,0.997])
mp.dps=75
def P(t):return ((1+t)*np.log1p(t)+(1-t)*np.log1p(-t))/2
def high(F,M,d,r):
    H=hadamard(len(F)).tolist()
    r=mp.mpf(str(r))
    h=[sum(u*v for u,v in zip(F,col)) for col in H]
    lengths=[sum(row[c]<0 for c in M) for row in H]
    assert min(t for t,z in zip(lengths,h) if z)==d
    w=mp.mpf(sum(z*z for t,z in zip(lengths,h) if t==d))/len(F)**2
    def phi(t):return ((1+t)*mp.log1p(t)+(1-t)*mp.log1p(-t))/2
    g=[sum(x*r**l*z for x,l,z in zip(row,lengths,h))/len(F) for row in H]
    gap=w*phi(r**d)+(1-w)*phi(r**(d+1))-sum(phi(t) for t in g)/len(F)
    quad=(w*r**(2*d)+(1-w)*r**(2*d+2)-sum(t*t for t in g)/len(F))/2
    return mp.nstr(gap,28),float(gap/quad)
def attack(m,n,iters):
    H=hadamard(1<<m)
    N=len(H)
    F=(np.argsort(rng.random((B,N)))<N//2).astype(int)*2-1
    # First m columns are a basis, all other columns free.
    M=np.concatenate((np.tile(1<<np.arange(m),(B,1)),rng.integers(0,N,(B,n-m))),axis=1)
    bits=(1-H)//2
    best=np.full(B,np.inf)
    checked=excluded=eq=0
    seen={}; closest={}
    for j in range(iters+1):
        if j:
            f=keepF.copy();mm=keepM.copy()
            ii=np.arange(B);kk=rng.integers(m,n,B)
            mode=rng.integers(0,3,B)
            mm[ii,kk]=np.where(mode==0,mm[ii,kk],rng.integers(0,N,B))
            a=(rng.random(f.shape)+(f>0)).argmax(axis=1)
            b=(rng.random(f.shape)+(f<0)).argmax(axis=1)
            f[ii,a]=np.where(mode==0,-1,1)
            f[ii,b]=np.where(mode==0,1,-1)
            F,M=f,mm
        W=(F@H)/N
        D=bits[M].sum(axis=1)
        d=np.where(W!=0,D,n+1).min(axis=1)
        e=np.where(W!=0,D,0).max(axis=1)
        mass=(W**2*(D==d[:,None])).sum(axis=1)
        if j==0:seen={str(t):int((d==t).sum()) for t in np.unique(d)}
        costs=np.full((B,len(R)),np.inf)
        for k,r in enumerate(R):
            t=r**d; u=r*t
            g=(W*r**D)@H
            g=np.clip(g,-1+1e-15,1-1e-15)
            gap=mass*P(t)+(1-mass)*P(u)-P(g).mean(axis=1)
            quad=(mass*t*t+(1-mass)*u*u-(g*g).mean(axis=1))/2
            ok=(e>=d+2)&(quad>1e-9)
            costs[ok,k]=gap[ok]/quad[ok]
            checked+=int(ok.sum());excluded+=int(((e>=d+2)&~ok).sum());eq+=int((e<d+2).sum())
            bad=np.nonzero(ok&(gap<=1e-12))[0]
            for i in bad:
                if high(F[i].tolist(),M[i].tolist(),d[i],r)[1]<=0:
                    print('counterexample',F[i],M[i],r,file=sys.stderr)
                    raise ValueError('failed')
        score=costs.min(axis=1)
        for label,mask in [('one',d==1),('resilient',d>=2)]:
            i=np.argmin(np.where(mask,score,np.inf))
            if mask[i] and score[i]<closest.get(label,{}).get('ratio',np.inf):
                closest[label]=dict(ratio=float(score[i]),d=int(d[i]),r=float(R[costs[i].argmin()]),signs=F[i].tolist(),columns=M[i].tolist(),step=j)
        mask=(score<best) if j else np.ones(B,dtype=bool)
        if not j:keepM=M.copy();keepF=F.copy()
        best[mask]=score[mask];keepM[mask]=M[mask];keepF[mask]=F[mask]
    for item in closest.values():
        gap,s=high(item['signs'],item['columns'],item['d'],item['r'])
        item['high_gap_nats']=gap; item['high_ratio']=s
        assert abs(s-item['ratio'])<1e-5 and s>0
    return dict(m=m,n=n,iterations=iters,starts=B,initial_d=seen,checks=checked,excluded=excluded,equalities=eq,closest=closest)
if __name__=='__main__':
    out=[]
    for m,n in [(4,8),(5,10),(6,12),(5,24),(6,48),(7,14)]:
        out.append(attack(m,n,120))
        print(m,n,[(k,v['d'],v['high_ratio']) for k,v in out[-1]['closest'].items()],file=sys.stderr)
    print(json.dumps(out,indent=2))
