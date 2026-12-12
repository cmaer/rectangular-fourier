"""Exact rational checks on the sufficient constants in the two sparse proofs.

Python 3.9+, standard library. The calculations use 3.14 < pi < 22/7.
These checks audit numerical steps, not the proofs or the source theorems.
"""
from fractions import Fraction as F
from math import factorial

def check(name, condition):
    if not condition:
        raise ValueError(name)
    print("PASS", name)

pi = F(22, 7)
# Rank argument. All fractional powers are compared after squaring.
check("rank two, direct", 40*pi**2/36 < 11)
check("rank three, direct", (pi/6)**3 < F(1,6) and F(36*6*10,24) < 121)
check("rank four, direct", 16*(pi/6)**4 < 11**3)
check("improved D", pi**2/9 < F(11,10))
for r, upper in zip(range(2,6), [80,3500,280000,40000000]):
    c2 = (r+1)**4 * factorial(r)**4 * r**r * F(11,10)**r
    check("rank %d, induction" % r,
          c2 < upper**2 < 100**(2*(r-1)) and 5*r-4 <= 6*(r-1))
check("rank six, induction", 6**3 * F(11,10)**3 < 300 < 100**5)

for stronger in (False,True):
    delta = F(1,10**(5 if stronger else 9))
    print("delta <=",delta)
    if stronger:
        check("h lower", (F(".265")+1024*delta)**2 * 4*pi**2 < 3)
        cap = F("5.67")
        check("Parseval bound", 1/(F(".265") * F(2,3)) < cap)
        radius = 200
        threshold = 150
        q = F(".988")
        ratio = F(".949")
        sine = F(".997")
        excess = F(".065")
        gaps = F(".05")
        diam = F(".036")
        check("long averaging range", F(".6")*F(4,3) > F(3,4))
        check("core diameter", 9*2*radius*delta <= diam)
    else:
        check("h lower", F(1,4)-1024*delta >= F(".249"))
        cap = F("5.54")
        check("Parseval bound", 1/(F(".249")*(1-pi**2/36)) < cap)
        threshold = 2000
        q = F(".9999")
        ratio = F(".9995")
        sine = F(".999")
        excess = F(".004")
        gaps = F(".004")
        diam = F(".018432")
        check("core diameter",9*4000*512*delta <= diam)
    check("doubling growth", (F("2.4")**9*(4*3-3-F(15,7))/(1024*3)
                              > F("5.89") > cap+F(1,1024*3)))
    check("Freiman density", (F(1,3)+cap*512)*35*delta < 3)
    check("AP diameter and lifts", F("1.4")*cap < 9 and 4*9*512*delta < 3)
    check("averaged distances", 4*pi/3 < 5 and threshold*512*delta < 1)
    check("core fraction", F(25,2)*F(81,4)/threshold**2 < 1-q)
    check("core sine", 1-(pi*diam)**2/6 > sine)
    check("core sum of squares", q**2*(q**2-(1-q**2)/8) >= ratio)
    check("spread excess", 1/(ratio*sine**2) < 1+excess)
    check("trimmed gaps", excess*64/84 < gaps <= F(1,20))
    check("outliers", (2*pi/3)**2*F(1215,16) < 19**2 and 19*delta < 1)
    check("last lifts", 114*delta < F(1,2) and 513*delta < F(1,2))
