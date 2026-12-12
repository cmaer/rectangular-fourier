from math import prod
def partitions(n,s=2):
 if s<=n:yield [n]
 for i in range(s,n//2+1):
  for q in partitions(n-i,i):yield [i]+q
def optimum(n):
 return max(((len(p)-1)*prod(i-1 for i in p),p) for p in partitions(n))
def search(n):
 vals=[[],[(0,0)]]
 for k in range(2,n+1):
  seen={}
  for i in range(1,1+k//2):
   for a,b in vals[i]:
    for c,d in vals[k-i]:
     x,y=a*c,b+d+1; seen[x]=max(y,seen.get(x,0)); seen[y]=max(x,seen.get(y,0))
  m=-1; V=[]
  for j in sorted(seen,reverse=True):
   if seen[j]>m:m=seen[j];V.append((j,m))
  vals.append(V)
  print(k, len(V), max((x*y,x,y) for x,y in V), optimum(k))
if __name__=='__main__':search(35)
