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

