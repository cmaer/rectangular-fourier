"""Independent checks of all reported closest nonidentity witnesses using signed minors for j<=4 and 90-digit SVD for the rest. Run from F."""
import csv,json,sys,itertools,math,collections
from fractions import Fraction
from extensions import minors,cs
from stress import evalmp
from functools import lru_cache
@lru_cache(None)
def ref(p,m,n):
    return evalmp(list(range(m)),list(range(n)),p)
@lru_cache(None)
def coords(p):
    return [tuple(cs(x,p)) for x in range(p)]
@lru_cache(None)
def refbound(p,m,n,j):
    return minors(p,range(m),range(n),j,coords(p))
jobs=set()
for name in sys.argv[1:] or ['small','fresh','more']:
    rows=list(csv.DictReader(open(name+'.csv')));tot=0;cc=0;num=0;low=float('inf')
    for row in rows:
        p,m,n,j,h=[int(row[x]) for x in ['p','m','n','j','h']]
        key=p,m,n,j
        assert key not in jobs and int(row['identities'])==1 and not int(row['negative']) and not int(row['unresolved'])
        jobs.add(key)
        num+=int(j==2)
        assert int(row['comparisons'])==int(row['row_orbits'])*int(row['col_orbits'])*(p//2)
        tot+=int(row['comparisons'])
        if j==2: cc+=int(row['comparisons'])
        if not h:continue
        a=[int(x) for x in row['row'].split()]; b=[int(x)*h%p for x in row['col'].split()]
        if j<=4 and m<=5:
            L,H=minors(p,a,b,j,coords(p))
            l,u=refbound(p,m,n,j)
            assert L>u
        z=evalmp(a,b,p)[j-2]/ref(p,m,n)[j-2]
        assert z>1
        if abs(float(z)/float(row['min_nonidentity_ratio'])-1)>1e-9: print('ratio (rounded-root proxy, 90-digit SVD)',key,row['min_nonidentity_ratio'],float(z))
        if z<low:low=float(z);wh=key
    print(name,'size triples',num,'orders',len(rows),'representatives',cc,'comparisons',tot,'closest',wh,low,flush=True)
if 'small' in sys.argv[1:] or not sys.argv[1:]:
    assert all((p,m,n,j) in jobs for p in [5,7,11,13,17,19] for m in range(2,p//2+1) for n in range(m+1,p-m+1) for j in range(2,m+1))
r=[json.loads(x) for x in open('stress.jsonl')]
print('stress',len(r),'tested',sum(x['tested'] for x in r),'skipped',sum(x['skipped'] for x in r),'rechecked min ratio',min(float(x['ratio90']) for x in r))
assert len(r)==64 and all(not x['negative'] and float(x['ratio90'])>1 for x in r)
