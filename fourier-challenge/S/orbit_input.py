from roots import cs
from math import isqrt
import sys
for p in map(int,sys.argv[1:]):
    print(p,isqrt(p<<110)+(1<<55))
    for i in range(p): print(*cs(i,p))
