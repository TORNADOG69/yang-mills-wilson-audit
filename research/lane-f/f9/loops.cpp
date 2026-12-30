// Lane F F9 (iii): upper bounds b(gamma) >= <sigma_gamma> in 4D Z2 lattice gauge theory (any finite domain), tanh(beta) = u.
// Inequality used (Griffiths I + II, removing link l in gamma): <s_g> <= sum_{T odd subset of star(l)} u^|T| <s_{g + dT}>, with <s_empty> = 1.
// Table: all mod-2 1-cycles reachable from the plaquette with length <= M; longer ones get the constant c = tanh(6 artanh u).
// b is iterated DOWN from c, so every iterate is a valid upper bound (up to rounding). usage: loops M iters u1 u2 ...
#include <bits/stdc++.h>
using namespace std; typedef unsigned int L; // link: x0..x3 (6 bits each, offset 32) + dir 2 bits
static inline L mk(const int*x,int d){return ((x[0]+32)<<20)|((x[1]+32)<<14)|((x[2]+32)<<8)|((x[3]+32)<<2)|d;}
static inline void un(L l,int*x,int&d){d=l&3;x[3]=((l>>2)&63)-32;x[2]=((l>>8)&63)-32;x[1]=((l>>14)&63)-32;x[0]=((l>>20)&63)-32;}
typedef vector<L> C; int P[384][4],S[384][4];
static C canon(const C&g){int n=g.size();static thread_local vector<array<int,5>>v;v.resize(n);for(int i=0;i<n;i++){int x[4],d;un(g[i],x,d);for(int k=0;k<4;k++)v[i][k]=x[k];v[i][4]=d;}
 C best,cur(n);for(int s=0;s<384;s++){int mn[4]={99,99,99,99};static thread_local vector<array<int,5>>w;w.resize(n);for(int i=0;i<n;i++){int d=v[i][4],nd=0;for(int k=0;k<4;k++)if(P[s][k]==d)nd=k;for(int k=0;k<4;k++){int y=v[i][P[s][k]]*S[s][k];if(k==nd&&S[s][k]<0)y-=1;w[i][k]=y;if(y<mn[k])mn[k]=y;}w[i][4]=nd;}
  for(int i=0;i<n;i++){int x[4];for(int k=0;k<4;k++)x[k]=w[i][k]-mn[k];cur[i]=mk(x,w[i][4]);}sort(cur.begin(),cur.end());if(best.empty()||cur<best)best=cur;}return best;}
static void star(L l,vector<array<L,4>>&pl){int x[4],d;un(l,x,d);pl.clear();for(int e=0;e<4;e++)if(e!=d)for(int s=-1;s<=0;s++){int y[4];memcpy(y,x,16);y[e]+=s;int a[4],b[4];memcpy(a,y,16);a[d]++;memcpy(b,y,16);b[e]++;pl.push_back({mk(y,d),mk(a,e),mk(b,d),mk(y,e)});}}
static C add(const C&g,const vector<array<L,4>>&pl,int m){map<L,int>c;for(L l:g)c[l]^=1;for(int i=0;i<6;i++)if(m>>i&1)for(L l:pl[i])c[l]^=1;C r;for(auto&k:c)if(k.second)r.push_back(k.first);return r;}
int main(int ac,char**av){int M=atoi(av[1]),IT=atoi(av[2]);int p[4]={0,1,2,3},n=0;do{for(int s=0;s<16;s++){for(int k=0;k<4;k++){P[n][k]=p[k];S[n][k]=(s>>k&1)?-1:1;}n++;}}while(next_permutation(p,p+4));
 map<C,int>id;vector<C>T;int z[4]={0,0,0,0},a[4]={1,0,0,0},b[4]={0,1,0,0};C g={mk(z,0),mk(a,1),mk(b,0),mk(z,1)};sort(g.begin(),g.end());g=canon(g);id[g]=0;T.push_back(g);
 // options[i] = list over links l; each: list of (|T|, child id or -1 (long) or -2 (empty))
 vector<vector<vector<pair<int,int>>>>opt;
 for(size_t i=0;i<T.size();i++){opt.emplace_back();C cur=T[i];for(L l:cur){vector<array<L,4>>pl;star(l,pl);vector<pair<int,int>>o;for(int m=1;m<64;m++){int k=__builtin_popcount(m);if(k%2==0)continue;C r=add(cur,pl,m);int c;if(r.empty())c=-2;else if((int)r.size()>M)c=-1;else{C q=canon(r);auto it=id.find(q);if(it==id.end()){c=T.size();id[q]=c;T.push_back(q);}else c=it->second;}o.push_back({k,c});}opt[i].push_back(o);}
  if(T.size()>400000){fprintf(stderr,"too many\n");return 1;}}
 vector<int>cnt(M+1);for(auto&t:T)cnt[t.size()]++;printf("M %d classes %zu :",M,T.size());for(int i=4;i<=M;i+=2)printf(" %d:%d",i,cnt[i]);puts("");
 for(int q=3;q<ac;q++){double u=atof(av[q]),c=tanh(6*atanh(u));vector<double>B(T.size(),c);double pw[7]={1};for(int i=1;i<7;i++)pw[i]=pw[i-1]*u;
  for(int it=0;it<IT;it++){double ch=0;for(size_t i=0;i<T.size();i++){double best=B[i];for(auto&o:opt[i]){double s=0;for(auto&e:o)s+=pw[e.first]*(e.second==-2?1:e.second==-1?c:B[e.second]);if(s<best)best=s;}ch=max(ch,B[i]-best);B[i]=best;}if(ch<1e-12)break;}
  double sp=B[0]*(1+1e-9);double Q=(u*sp-u*u)/(1-u*u);printf("u %.4f  <s_p> <= %.6f  q <= %.6f  u(1-3q)^2 = %.5f\n",u,sp,Q,u*(1-3*Q)*(1-3*Q));}
}
