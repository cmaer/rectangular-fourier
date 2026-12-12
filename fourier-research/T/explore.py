from math import *
for q in range(1,20):
 n=q*q+q+1
 # if original m by n relation incidence. random selected rows and cols. Dowker complex = clique per line active, b = incidence graph cyclomatic + comp-1 on active incidence vertices.
 # lower via -chi_tilde, estimate component excess 
 b=n*(q+1)/4 - n*(1-2**-(q+1)) +1
 print(q,n,'plane',b,b**(.5/n))
for n in range(3,26): 
 # matching incidence, q isolated simplices; when no matching adjusted. sum for bipartite adjacency opposite relation excludes empty selections.
 b=n/4 - 1 + 2*.75**n - 2*.5**n+2*.25**n
 print(n,'match',b,b**(.5/n))
