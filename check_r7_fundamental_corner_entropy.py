#!/usr/bin/env python3
"""Exact even-corner local entropy check, requiring C++17 compiler g++.
This proves a fixed-pure-fundamental-support local inequality only.
No numerical floating point used in the certified comparisons.
"""
from fractions import Fraction as Q
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
cpp = r'''#include <algorithm>
#include <array>
#include <vector>
#include <iostream>
#include <cstdint>
#include <cmath>
#include <cassert>
#include <iomanip>
using namespace std;
using U=uint32_t; using L=uint64_t;
vector<pair<int,int>> edges;int idx[8][8];vector<uint8_t> parity;vector<L> z2;vector<U> reps;vector<array<int,24>> autom;
L ofac[]={1,1,2,6};
L countOrient(vector<pair<int,int>>& es,int i,array<int,8>&bal,array<int,8>&rem){
 if(i==(int)es.size())return 1;
 auto [u,v]=es[i];rem[u]--;rem[v]--;L o=0;
 bal[u]++;bal[v]--;if(abs(bal[u])<=rem[u]&&abs(bal[v])<=rem[v])o+=countOrient(es,i+1,bal,rem);
 bal[u]-=2;bal[v]+=2;if(abs(bal[u])<=rem[u]&&abs(bal[v])<=rem[v])o+=countOrient(es,i+1,bal,rem);
 bal[u]++;bal[v]--;rem[u]++;rem[v]++;return o;
}
U image(U mask,const array<int,24>&p){U a=0;while(mask){int j=__builtin_ctz(mask);mask&=mask-1;a|=1u<<p[j];}return a;}
int main(){
 for(int i=0;i<8;i++)for(int j=i+1;j<8;j++)if(i/2!=j/2){idx[i][j]=idx[j][i]=edges.size();edges.push_back({i,j});}
 assert(edges.size()==24);
 array<int,4> pairs={0,1,2,3};do{for(int flip=0;flip<16;flip++){array<int,8>v{};for(int i=0;i<8;i++)v[i]=2*pairs[i/2]+((i%2)^((flip>>(i/2))&1));array<int,24>p;for(int e=0;e<24;e++){auto [u,w]=edges[e];p[e]=idx[v[u]][v[w]];}autom.push_back(p);}}while(next_permutation(pairs.begin(),pairs.end()));assert(autom.size()==384);
 const U maxm=1u<<24;parity.resize(maxm);z2.resize(maxm);vector<U> evs;for(U m=1;m<maxm;m++){int e=__builtin_ctz(m);auto [u,v]=edges[e];parity[m]=parity[m&(m-1)]^((1u<<u)|(1u<<v));if(!parity[m])evs.push_back(m);}assert(evs.size()==131071);z2[0]=1;
 for(U m:evs)if(z2[m]==0){
  vector<pair<int,int>>es;array<int,8>deg{},bal{};for(int e=0;e<24;e++)if(m>>e&1){es.push_back(edges[e]);deg[edges[e].first]++;deg[edges[e].second]++;}
  L f=1;for(int d:deg){assert(d%2==0);f*=ofac[d/2];}auto rem=deg;L val=f*countOrient(es,0,bal,rem);assert(val>0);reps.push_back(m);for(auto&p:autom)z2[image(m,p)]=val;
 }
 cerr<<"even masks "<<evs.size()+1<<", nonempty orbits "<<reps.size()<<"\n";long double maxalpha=0;U arg=0;L argZ=0;int arg4=0,arg6=0;
 for(U m:reps){
  unsigned __int128 zWide=0;U sub=m;do{if(!parity[sub])zWide+=(unsigned __int128)z2[sub]*z2[m^sub];if(!sub)break;sub=(sub-1)&m;}while(true); assert(zWide<=UINT64_MAX); L z=(L)zWide;
  array<int,8>deg{};for(int e=0;e<24;e++)if(m>>e&1){deg[edges[e].first]++;deg[edges[e].second]++;}
  int n4=count(deg.begin(),deg.end(),4),n6=count(deg.begin(),deg.end(),6),F=__builtin_popcount(m);
  long double w=(long double)z*powl(2.L/3.L,n4)*powl(1.L/3.L,n6);
  long double a=.508L/2*powl(w,2.L/F);
  if(a>maxalpha){maxalpha=a;arg=m;argZ=z;arg4=n4;arg6=n6;}
  cout<<"ORBIT "<<m<<" "<<F<<" "<<z<<" "<<n4<<" "<<n6<<"\n";
  if(m==maxm-1){cout<<"FULL Z4 "<<z<<" (expected 85784150016)\n";assert(z==85784150016ULL);}
 }
 cout<<setprecision(12)<<"max alpha (.508) "<<maxalpha<<" mask "<<arg<<" corners "<<__builtin_popcount(arg)<<" Z4 "<<argZ<<" n4 "<<arg4<<" n6 "<<arg6<<"\n";
 }
'''
with TemporaryDirectory() as d:
    f=Path(d)/'all_even.cpp'
    f.write_text(cpp)
    exe=Path(d)/'all_even'
    run(['g++','-O3','-std=c++17',str(f),'-o',str(exe)],check=True)
    result=run([str(exe)],check=True,capture_output=True,text=True)
    print(result.stderr.strip())
    rows=[]
    for line in result.stdout.splitlines():
        if line.startswith('ORBIT '):
            _,mask,F,z,n4,n6=line.split()
            rows.append(tuple(map(int,(mask,F,z,n4,n6))))
    assert len(rows)==559
    assert len(set(x[0] for x in rows))==559
    full=[x for x in rows if x[0]==(1<<24)-1]
    assert full==[((1<<24)-1,24,85784150016,0,8)]
    Qfull=Q(85784150016,3**8)
    num_strict=0
    proper_strict=0
    for mask,F,z,n4,n6 in rows:
        # Q(H) = circuit polynomial × local Catalan/matching ratio.
        q=Q(z)*Q(2,3)**n4*Q(1,3)**n6
        # alpha = (.508/2) Q(H)^(2/F), exact exponentiation.
        assert Q(508,2000)**F*q*q < Q(996,1000)**F
        num_strict+=1
        # q^(2/F) relative to Qfull^(2/24) = full unique maximum.
        assert q**24 <= Qfull**F
        if mask!=(1<<24)-1:
            assert q**24 < Q(92,100)**(12*F)*Qfull**F
            proper_strict+=1
    assert proper_strict==558
    print('PASS: 131072 even masks, 560 orbits incl empty; 559 nonempty exact inequalities <.996')
    print('PASS: all 558 proper nonempty orbit local factors <.92 of full maximum')
    print('PASS: full corner circuit count 85784150016')
    print('ALL EXACT CHECKS PASS')

    # Edge-disjoint adjoint feasibility and exact insertion slack.
    edges=[(u,v) for u in range(8) for v in range(u+1,8) if u//2!=v//2]
    counts=[0]*5
    for mask,c,z,n4,n6 in rows:
        deg=[0]*8
        for j,(u,v) in enumerate(edges):
            if mask>>j&1:
                deg[u]+=1
                deg[v]+=1
        old=Q(z)*Q(2,3)**n4*Q(1,3)**n6
        choices=[(u,v) for j,(u,v) in enumerate(edges) if not (mask>>j&1) and deg[u] and deg[v]]
        def walk(i,used,a,R):
            if a:
                counts[a]+=1
                lhs=(old*R)**2
                assert lhs < 18**a*Q(98,25)**c
                if a==1:
                    assert lhs < 9*Q(98,25)**c
            for j in range(i,len(choices)):
                u,v=choices[j]; bits=(1<<u)|(1<<v)
                if used&bits: continue
                m,n=deg[u]//2,deg[v]//2
                assert 1<=m<=2 and 1<=n<=2
                r=Q((40 if m==n==1 else 28)*m*n,(m+2)*(n+2))
                walk(j+1,used|bits,a+1,R*r)
        walk(0,0,0,Q(1))
    assert counts==[0,5668,16233,12792,1354]
    assert Q(508,2000)*Q(98,25)<Q(996,1000)
    assert Q(3*189*18,16000)<Q(638,1000)
    assert Q(3*189*9,16000)<Q(319,1000)
    print("PASS: 36047 exact edge-disjoint local adjoint comparisons and global constants")

    # Independent dense triangle calibration via direct matching enumeration.
    tri_cpp=r'''#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <cstdint>
using namespace std;
using U=uint64_t;using Pair=pair<int,int>;using Matching=vector<Pair>;
vector<Pair> edges;vector<int> inc[8];vector<Matching> choices[8];vector<Pair> missing;
int pp[24],sz[24],comp;
vector<Pair> undo;
int findr(int x){while(pp[x]!=x)x=pp[x];return x;}
void join(int a,int b){a=findr(a);b=findr(b);if(a==b)return;if(sz[a]<sz[b])swap(a,b);undo.push_back({b,sz[b]});pp[b]=a;sz[a]+=sz[b];--comp;}
void rollback(size_t k){while(undo.size()>k){auto [b,s]=undo.back();undo.pop_back();sz[pp[b]]-=s;pp[b]=b;++comp;}}
void gen(int v,const vector<int>&x,int mask,Matching a){if(!mask){choices[v].push_back(a);return;}int j=__builtin_ctz(mask);int m=mask^(1<<j);for(int k=j+1;k<(int)x.size();k++)if(m>>k&1){a.push_back({x[j],x[k]});gen(v,x,m^(1<<k),a);a.pop_back();}}
U Z=0,K[3]={0,0,0},N=0;
void go(int v){if(v==8){N++;U w=1ull<<(2*comp);Z+=w;for(int t=0;t<3;t++){auto [u,z]=missing[t];int n=0;for(int i:inc[u])for(int j:inc[z])n+=findr(i)==findr(j);assert(n%4==0);K[t]+=w*(n/4);}return;}for(auto&a:choices[v]){size_t q=undo.size();for(auto [i,j]:a)join(i,j);go(v+1);rollback(q);}}
int main(){int mask=7733247,e=0;for(int u=0;u<8;u++)for(int v=u+1;v<8;v++)if(u/2!=v/2){if(mask>>e&1){int j=edges.size();edges.push_back({u,v});inc[u].push_back(j);inc[v].push_back(j);}else missing.push_back({u,v});e++;}assert(edges.size()==21&&missing.size()==3);for(int i=0;i<8;i++)gen(i,inc[i],(1<<inc[i].size())-1,{});comp=edges.size();for(int i=0;i<comp;i++)pp[i]=i,sz[i]=1;go(0);cout<<"N="<<N<<" Z="<<Z<<" K="<<K[0]<<","<<K[1]<<","<<K[2]<<"\n";assert(Z==573078528ULL);for(int i=0;i<3;i++)assert(K[i]==915451904ULL);}
'''
    tri_f=Path(d)/'triangle.cpp'
    tri_f.write_text(tri_cpp)
    tri_exe=Path(d)/'triangle'
    run(['g++','-O3','-std=c++17',str(tri_f),'-o',str(tri_exe)],check=True)
    print(run([str(tri_exe)],check=True,capture_output=True,text=True).stdout.strip())
    # Exact cyclic cancellation bound for at most three adjoint corners.
    from itertools import combinations
    Zdense,Kdense=573078528,915451904
    assert Q(9*Kdense,16*Zdense)<Q(9,10)
    def L(m,n):
        z=min(m,n)
        return Q(3*z,z+2)
    kcounts=[0]*4
    caps={1:Q(382,1000),2:Q(86,100),3:Q(291,100)}
    dense_cases=0
    for mask,c,z,n4,n6 in rows+[(0,0,1,0,0)]:
        deg=[0]*8
        for j,(u,v) in enumerate(edges):
            if mask>>j&1:
                deg[u]+=1
                deg[v]+=1
        old=Q(z)*Q(2,3)**n4*Q(1,3)**n6
        base=old*old/Q(98,25)**c
        missing=[(u,v) for j,(u,v) in enumerate(edges) if not (mask>>j&1)]
        for k in (1,2,3):
            for S in combinations(missing,k):
                a=[0]*8
                for u,v in S:
                    a[u]+=1
                    a[v]+=1
                if any(a[i]==1 and not deg[i] for i in range(8)): continue
                kcounts[k]+=1
                R=[L(deg[u]//2,deg[v]//2) for u,v in S]
                lam=[L(deg[u]//2+a[u]-1,deg[v]//2+a[v]-1) for u,v in S]
                assert all(x<=2 for x in lam)
                if k==3 and mask==7733247:
                    assert z==Zdense and len(missing)==3
                    R=[Q(9,10)]*3
                    dense_cases+=1
                total=sum(lam,Q(0))
                M=R[0] if k==1 else (total+sum((r*max(Q(0),total-l-1) for r,l in zip(R,lam)),Q(0)))/k
                assert base*M*M<caps[k]
    assert kcounts==[0,5668,30753,111099] and dense_cases==1
    for k,U in caps.items():
        assert Q(567,1000)**k*U<Q(810,1000)**k
    print("PASS: exact cyclic cancellation comparisons 5668 singles / 30753 pairs / 111099 triples; coefficient .996^F .810^A")

    # Four-adjoint cyclic-subset density slack; independent dense-cycle replay.
    cal_cpp=r'''#include <array>
#include <vector>
#include <iostream>
#include <cassert>
#include <cstdint>
using namespace std;
using U=uint64_t;using Pair=pair<int,int>;using Matching=vector<Pair>;
vector<Pair> edges;vector<int> inc[8];vector<Matching> choices[8];vector<Pair> missing;
int pp[24],sz[24],comp;
vector<Pair> undo;
int findr(int x){while(pp[x]!=x)x=pp[x];return x;}
void join(int a,int b){a=findr(a);b=findr(b);if(a==b)return;if(sz[a]<sz[b])swap(a,b);undo.push_back({b,sz[b]});pp[b]=a;sz[a]+=sz[b];--comp;}
void rollback(size_t k){while(undo.size()>k){auto [b,s]=undo.back();undo.pop_back();sz[pp[b]]-=s;pp[b]=b;++comp;}}
void gen(int v,const vector<int>&x,int mask,Matching a){if(!mask){choices[v].push_back(a);return;}int j=__builtin_ctz(mask);int m=mask^(1<<j);for(int k=j+1;k<(int)x.size();k++)if(m>>k&1){a.push_back({x[j],x[k]});gen(v,x,m^(1<<k),a);a.pop_back();}}
U Z=0,K[24]={},N=0;
void go(int v){if(v==8){N++;U w=1ull<<(2*comp);Z+=w;for(int t=0;t<(int)missing.size();t++){auto [u,z]=missing[t];int n=0;for(int i:inc[u])for(int j:inc[z])n+=findr(i)==findr(j);assert(n%4==0);K[t]+=w*(n/4);}return;}for(auto&a:choices[v]){size_t q=undo.size();for(auto [i,j]:a)join(i,j);go(v+1);rollback(q);}}
int main(int argc,char**argv){int mask=stoi(argv[1]),e=0;for(int u=0;u<8;u++)for(int v=u+1;v<8;v++)if(u/2!=v/2){if(mask>>e&1){int j=edges.size();edges.push_back({u,v});inc[u].push_back(j);inc[v].push_back(j);}else missing.push_back({u,v});e++;}assert(!missing.empty());for(int i=0;i<8;i++)gen(i,inc[i],(1<<inc[i].size())-1,{});comp=edges.size();for(int i=0;i<comp;i++)pp[i]=i,sz[i]=1;go(0);cout<<N<<" "<<Z;for(size_t i=0;i<missing.size();i++)cout<<" "<<K[i];cout<<"\n";}
'''
    cal_f=Path(d)/'cycle.cpp';cal_f.write_text(cal_cpp);cal_exe=Path(d)/'cycle'
    run(['g++','-O3','-std=c++17',str(cal_f),'-o',str(cal_exe)],check=True)
    calibrations={
        7733247:(573078528,915451904,Q(900,1000)),
        7863679:(110688768,165302272,Q(841,1000)),
        3407871:(106421760,170070016,Q(899,1000)),
        1048575:(103583232,173334528,Q(942,1000)),
    }
    for mask,(z,K,u) in calibrations.items():
        vals=list(map(int,run([str(cal_exe),str(mask)],check=True,capture_output=True,text=True).stdout.split()))
        assert vals[1]==z and all(j==K for j in vals[2:]) and len(vals[2:]) in (3,4)
        assert Q(9*K,16*z)<u
    # all R_B>=0; U stores rational upper bounds on each lower-order insertion.
    counts4=[0]*5
    for mask,c,z,n4,n6 in rows+[(0,0,1,0,0)]:
        deg=[0]*8
        for j,(u,v) in enumerate(edges):
            if mask>>j&1:deg[u]+=1;deg[v]+=1
        old=Q(z)*Q(2,3)**n4*Q(1,3)**n6
        missing=[(j,e) for j,e in enumerate(edges) if not (mask>>j&1)]
        U={0:Q(1)}
        baseface=Q(254,1000)**c*old*old
        if c: assert baseface < Q(999,1000)**c
        for k in range(1,5):
            for S in combinations(missing,k):
                sm=sum(1<<j for j,e in S);a=[0]*8
                for j,(u,v) in S:a[u]+=1;a[v]+=1
                if any(a[v]==1 and not deg[v] for v in range(8)):
                    U[sm]=Q(0);continue
                counts4[k]+=1
                if k==1:
                    u,v=S[0][1]
                    M=calibrations[mask][2] if mask in calibrations else L(deg[u]//2,deg[v]//2)
                else:
                    lam=[L(deg[u]//2+a[u]-1,deg[v]//2+a[v]-1) for j,(u,v) in S]
                    total=Q(0)
                    for sub in range((1<<k)-1):
                        coeff=Q(0);ms=0
                        for i,(j,e) in enumerate(S):
                            if sub>>i&1:coeff-=1;ms|=1<<j
                            else:coeff+=lam[i]
                        if coeff>0:total+=coeff*U[ms]
                    M=total/k
                U[sm]=M
                assert baseface*Q(567,1000)**k*M*M < Q(999,1000)**(c+k)
    assert counts4==[0,5668,30753,111099,298104]
    print("PASS: four-corner density slack all 298104 quadruples, exact triangle and four-cycle calibration counts")

