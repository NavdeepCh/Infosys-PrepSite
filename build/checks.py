from solutions import lessons
from itertools import combinations,product
from random import Random
import copy
def run(i):
 d={}
 exec(lessons[i][-1],d)
 return d['solve']
rng=Random(44)
assert set(lessons)==set(range(1,106))
for i,(_,_,cases,_) in lessons.items():
 solve=run(i)
 for a,v in cases:assert solve(*copy.deepcopy(a))==v,(i,a,v)
print(sum(len(l[2]) for l in lessons.values()),'example checks')
f={i:run(i) for i in [61,63,64,65,84,89,90,91,92,94,95,97,98]}
def mex(a):
 return next(i for i in range(len(a)+1) if i not in a)
def bor(a):
 v=0
 for x in a:v|=x
 return v
for n in range(1,8):
 strings=[''.join(s) for s in product('01',repeat=n)]
 for s in strings:
  assert f[61](s)==sum(any(s[:j]*(i//j)==s[:i] for j in range(1,i) if i%j==0) for i in range(1,n+1))
  reachable={s}
  for k in range(4):
   best=min(t[:i]+str(1-int(t[i]))+t[i+1:] for t in reachable for i in range(n))
   assert f[91](s,k)==min(best,min(reachable)),(s,k)
   reachable|={t[:i]+t[i+1]+t[i]+t[i+2:] for t in reachable for i in range(n-1)}
 for k in range(1,n+1):
  assert f[63](n,k)==sum('1'*k not in s for s in strings)
  assert f[65](n,k-1)==sum(sum(s[i:i+2]!='11' for i in range(n-1))==k-1 for s in strings)
 for _ in range(22):
  a=[rng.randrange(8) for _ in range(n)]
  seq=[s for m in range(1,n+1) for s in combinations(a,m)]
  c=rng.randrange(5)
  assert f[64](a,c)==max(sum(s)-c*sum((x-y)%2 for x,y in zip(s,s[1:])) for s in seq)
  assert f[89](a)==max(len(s) for s in seq if all(x<y and x&y for x,y in zip(s,s[1:])))
  assert f[90](a,3)==min(sum((x^b)>(y^b) for x,y in combinations(a,2)) for b in range(8))
  parts=[]
  for m in range(n):
   for cuts in combinations(range(1,n),m):
    parts.append([a[x:y] for x,y in zip((0,)+cuts,cuts+(n,))])
  k=rng.randrange(1,n+1)
  assert f[84](a,k)==min(max(map(sum,p)) for p in parts if len(p)==k)
  assert f[94](a,k)==min(sum(max(t)-min(t)+abs(t[0]-t[-1]) for t in p) for p in parts if len(p)==k)
  assert f[95](a,k)==min(sum(map(bor,p)) for p in parts if max(map(len,p))<=k)
  assert f[97](a)==max(len(p) for p in parts if list(map(mex,p))==sorted(map(mex,p)))
  if n>1:
   assert f[92](a,2)==min(max(abs(x-y) for x,y in zip(b,b[1:])) for b in ([v+(i==j)+(i==l) for i,v in enumerate(a)] for j in range(n+1) for l in range(n+1)))
print('Small exhaustive and randomized comparisons passed')
