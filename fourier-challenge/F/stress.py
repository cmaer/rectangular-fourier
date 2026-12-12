"""Seeded search over unions, symmetric sets, local perturbations and random sets.
Exploratory numerical evidence. Search score uses all j and log coefficients."""
import numpy as np, json, mpmath as mp
from random import Random
rng=Random(581309)
def cand(p,n,i):
    if i==0:return list(range(n))
    if i==1:
        x=list(range(n))
        for _ in range(rng.randrange(1,4)):
            q=rng.choice([v%p for v in range(-4,n+4) if v%p not in x])
            x[rng.randrange(n)]=q
    if i==2:
        x=[0]*(n%2)
        for t in rng.sample(range(1,1+p//2),n//2):x.extend((t,p-t))
    if i==3:
        l=rng.randint(1,n-1)
        h=rng.randint(l+1,p-n+l)
        x=list(range(l))+list(range(h,h+n-l))
    if i==4:
        l=rng.randrange(2,n+1); d=rng.randrange(1,p)
        x=list(dict.fromkeys((i%l+d*(i//l))%p for i in range(n)))
        while len(x)<n:
            t=rng.randrange(p)
            if t not in x:x.append(t)
    if i==5:x=rng.sample(range(p),n)
    return sorted(x)
def ispair(a,b,p):
    # How many unordered adjacent pairs along step d?
    A=set(a);B=set(b)
    return any(sum((x+d)%p in A for x in a)==len(a)-1 and
               sum((y+pow(d,-1,p))%p in B for y in b)==len(b)-1 for d in [(x-a[0])%p for x in a[1:]])
def evalmp(a,b,p):
    mp.mp.dps=90
    M=mp.matrix([[mp.exp(2j*mp.pi*(x*y%p)/p) for y in b] for x in a])
    v=[mp.mpf(1)]+[mp.mpf(0)]*len(a)
    for w in mp.svd(M,compute_uv=False):
        for i in range(len(a),0,-1):v[i]+=w*w*v[i-1]
    return v[2:]
def test(p,m,n,num):
    z=np.exp(2j*np.pi*np.arange(p)/p)
    a0=list(range(m));b0=list(range(n))
    base=evalmp(a0,b0,p)
    logbase=np.array([float(mp.log(x)) for x in base])
    best=np.full(m-1,np.inf); w=[None]*(m-1); neg=0; cnt=0; skips=0
    for t in range(num):
        ia=rng.randrange(6);ib=rng.randrange(6)
        a=cand(p,m,ia);b=cand(p,n,ib)
        d=1 if t%2==0 else rng.randrange(1,p)
        b=sorted((x*d)%p for x in b)
        if ispair(a,b,p):skips+=1;continue
        cnt+=1
        s=np.linalg.svd(z[np.outer(a,b)%p],compute_uv=False)
        e=np.zeros(m+1);e[0]=1
        for f in s:e[1:]+=e[:-1]*f*f
        lr=np.log(e[2:])-logbase
        if lr.min()<-1e-8:neg+=1
        for j in np.where(lr<best)[0]:best[j]=lr[j];w[j]=(a,b)
    ix=int(best.argmin()); a,b=w[ix]; ratio=evalmp(a,b,p)[ix]/base[ix]
    # If any candidate is anomalous, stop for independent investigation.
    print(json.dumps(dict(p=p,m=m,n=n,tested=cnt,skipped=skips,negative=neg,closest_order=ix+2,
        ratio90=mp.nstr(ratio,28),rows=a,cols=b,log_min_by_order=best.tolist())),flush=True)
    assert not neg and ratio>1
if __name__=='__main__':
    for p in [37,67,101,211]:
        for m in [4,7,11,16]:
            for n in sorted(set([m+1,p//2,p-m,p-3])):
                test(p,m,n,1000)
