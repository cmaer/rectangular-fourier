"""Lightweight cross-check of recorded files, independent of compiled binaries."""
import hashlib,json
from math import comb
from pathlib import Path
from roots import cs
from witness import enclosure
import mpmath as mp
mp.mp.dps=55
for stem in ['prediction','prediction2']:
    assert hashlib.sha256(Path(stem+'.md').read_bytes()).hexdigest()==Path(stem+'.sha256').read_text().split()[0]
assert 4**48*2**100<__import__('math').factorial(48)
n=0
for p in range(5,200,2):
    if all(p%i for i in range(2,p)):
        for i in range(p):
            r,s=cs(i,p)
            x=2*mp.pi*i/p
            assert abs(r-(2**56)*mp.cos(x))<1
            assert abs(s-(2**56)*mp.sin(x))<1
            n+=1
print('Rounded root cross-checks',n)
for table in ['holdout','extra']:
    rows=[json.loads(s) for s in Path(table+'.jsonl').read_text().splitlines()]
    assert all(r['second']>1.00001 and len(r['near'])==1 for r in rows)
    print(table,sum(r['rows']*r['cols'] for r in rows))
S=0
for s in Path('fast.txt').read_text().splitlines():
    cols=s.split()
    p,n,m=map(int,cols[:3])
    A,B=list(map(int,cols[4:8])),list(map(int,cols[8:12]))
    v=enclosure(p,A,B)
    w=enclosure(p,list(range(4)),list(range(4)))
    if p==67:assert 12*v[1]<w[0]
    else:assert v[0]>w[1]
    assert abs(v[0]/w[0]-float(cols[3]))<1.e-5
    S+=n*m
print('Optimized scan pairs',S)
for s in Path('orbit.txt').read_text().splitlines():
    p,n,t,eq,u=[int(q.split('=')[1]) for q in s.split()]
    assert n==t==comb(p,p//2)//p and u==0 and eq>=2
    print('Orbit total and ties',p,n,eq)
rows=[s.split() for s in Path('cosets.txt').read_text().splitlines()]
assert all(r[-1]=='[]' for r in rows)
print('Structured rows, tuples and ties',len(rows),sum(int(r[2]) for r in rows),sum(int(r[3]) for r in rows))
