# remainder counts for every pair (p,q)
import numpy as np, itertools as I
from collections import Counter,defaultdict
import io,contextlib,runpy,sys
sys.argv=["lead.py","4","2"]
with contextlib.redirect_stdout(io.StringIO()): g=runpy.run_path("lead.py")
for name,fs in(("uncut",g["ff"]),("cut",g["fc"])):
  inc=defaultdict(list)
  for k,s in enumerate(fs):
    for l in s: inc[l].append(k)
  act=[k for k,s in enumerate(fs) if 2<=len(s)<=3]; mx=[0,0,0.,0]; offc=0
  def chk(p,q):
    U=fs[p]|fs[q]; cnt=Counter(k for l in U for k in inc[l]); r=Counter(frozenset(fs[k]&U) for k in cnt)
    mx[0]=max(mx[0],len(U)); mx[1]=max(mx[1],len(cnt)); mx[2]=max(mx[2],sum(v*v for v in r.values())/4)
    t=[k for k in cnt if fs[k]&U==fs[p]^fs[q]]; assert len(t)<=1
    for k in t: assert fs[k]<=U and len(fs[p])==len(fs[q])==2
  nb=0
  for a,p in enumerate(act):
    for l in fs[p]: nb=max(nb,len(inc[l])-1)
    Q=[q for l in fs[p] for q in inc[l] if q!=p]
    for q in Q: chk(p,q)
    for q in act[a+1::7]: chk(p,q)          # all sharing pairs, 1/7 of the disjoint ones
  print(name,"active",len(act),"max links",mx[0],"max faces in H0",mx[1],"max E0 H0^2",mx[2],"diag neighbours",nb)
