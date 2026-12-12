"""Run at the extracted root. Does not modify saved data or repeat expensive scans."""
import hashlib, csv, math, json
from pathlib import Path
root=Path(__file__).resolve().parent
def verify(p):
    lines=p.read_text().splitlines()
    for line in lines:
        code,path=line.split(maxsplit=1)
        data=(p.parent/path.lstrip('*')).read_bytes()
        if hashlib.sha256(data).hexdigest()!=code:raise ValueError(path)
    return len(lines)
if not __debug__:raise RuntimeError('enable Python assertions')
print('Verified files',verify(root/'SHA256SUMS'))
print('Verified lock records',sum(verify(p) for p in root.glob('*/*.sha256')))
def read(name):
    with (root/name).open(encoding='utf8') as f:return list(csv.DictReader(f))
seen=set(); hi1=hi2=total=pairs=0
for name in ('small','fresh','more'):
    d=read('F/'+name+'.csv')
    for row in d:
        p,m,n,j=key=tuple(int(row[k]) for k in ['p','m','n','j'])
        assert all(p%v for v in range(2,math.isqrt(p)+1))
        assert 2<=j<=m<n<p and key not in seen
        seen.add(key)
        assert int(row['identities'])==1 and int(row['negative'])==int(row['unresolved'])==0
        count=int(row['row_orbits'])*int(row['col_orbits'])*(p//2)
        assert int(row['comparisons'])==count
        total+=count
        if j==2:pairs+=count
        for k in range(1,m+1):
            hi1=max(hi1,m*m*n*math.comb(m-1,k-1)*math.factorial(k-1)*n**(k-1))
            hi2=max(hi2,2**57*math.comb(m,k)*math.factorial(k)*n**k)
assert hi1<2**63 and hi2<2**127
assert (len(seen),total,pairs)==(493,138651139,39868032)
assert all((p,m,n,j) in seen for p in [5,7,11,13,17,19] for m in range(2,p//2+1) for n in range(m+1,p-m+1) for j in range(2,m+1))
assert all((p,m,n,k) in seen for p,m,n,j in seen for k in range(2,m+1))
print('Representative pairs, order comparisons',pairs,total)
print('Bit lengths of working bounds',hi1.bit_length(),hi2.bit_length())
def count(name,col):return sum(int(r[col]) for r in read(name))
assert count('R/check34.csv','pairs')==2053404
assert count('R/check3n.csv','candidate_extensions')==7324936
ext=read('F/extensions.csv')
assert len(ext)==378 and all(int(r['lo'])>int(r['interval_hi']) for r in ext)
assert sum(json.loads(line)['tested'] for line in (root/'F/stress.jsonl').read_text().splitlines())==62580
if (root/'scores.csv').exists():
    for r in read('scores.csv'):
        vals=list(r.values())
        assert sum(i*int(v) for i,v in zip([15,15,15,10,10,10,10,10,5],vals[1:-1]))==10*float(vals[-1])
print('Release consistency checks PASS')
