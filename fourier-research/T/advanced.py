from cograph import *
def optimal_balanced(n):
 return max(((k-1)*(n//k)**(n%k)*(n//k-1)**(k-n%k),k) for k in range(1,1+n//2))
search.__globals__['optimum']=optimal_balanced
search(65)
