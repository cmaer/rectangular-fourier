"""Independent five-bit audit via direct exact mixed channel sums and mpmath."""
import json,mpmath as mp
from fractions import Fraction
from pathlib import Path
mp.mp.dps=80
def phi(t):
    return ((1+t)*mp.log1p(t)+(1-t)*mp.log1p(-t))/(2*mp.log(2))
def check(k,v):
    a,b=map(int,k.split(',')[0].split('/'))
    r=mp.mpf(a)/b
    f=[1 if i in v['positive'] else -1 for i in range(32)]
    masses=[0]*6
    for s in range(32):
        masses[s.bit_count()]+=sum(x*(-1)**((s&i).bit_count()) for i,x in enumerate(f))**2
    assert masses==v['masses']
    d=next(i for i,w in enumerate(masses) if w)
    w=mp.mpf(masses[d])/1024
    I=mp.mpf('0')
    for y in range(32):
        z=0
        for x in range(32):
            m=1
            for i in range(5):m*=b-a if ((x^y)>>i)&1 else b+a
            z+=m*f[x]
        I+=phi(mp.mpf(z)/(2*b)**5)/32
    return w*phi(r**d)+(1-w)*phi(r**(d+1))-I
if __name__=='__main__':
    data=json.loads(Path('finite.json').read_text())
    for k,v in data['minimum_gap'].items():
        gap=check(k,v)
        print(k,mp.nstr(gap,45))
        assert 0<gap and abs(gap*data['denominator']-v['numerator'])<=data['error_units']
