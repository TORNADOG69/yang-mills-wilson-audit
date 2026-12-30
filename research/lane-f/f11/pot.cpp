// F11: which link-loops defeat a local potential? Enumerate all Z2 1-cycles reachable by flips with length <= M mod symmetry; for each and each of its links list the
// change of features (length, bends, straight passes, deg-4 vertices) under the 6 plaquette flips. Then test b = prod of feature weights as one-step super-solution
// with coefficient a1 (triples dropped, a5 ignored here): score(l) = a1 sum_p b(g+dp)/b(g); need min_l score <= 1.
#include <bits/stdc++.h>
using namespace std;typedef array<signed char,4>Vx;typedef pair<Vx,int>Lk;typedef vector<unsigned>Cy; // link code: coords+16 (5 bits each) <<2 | dir
static inline unsigned enc(const int*x,int d){return ((((((unsigned)x[0]<<5)|x[1])<<5|x[2])<<5|x[3])<<2)|d;}
static inline void dec(unsigned c,int*x,int&d){d=c&3;c>>=2;for(int i=3;i>=0;i--){x[i]=c&31;c>>=5;}}
int perm[24][4];Cy canon(const Cy&g){Cy best;int n=g.size();vector<array<int,5>>L(n);for(int i=0;i<n;i++){int x[4],d;dec(g[i],x,d);L[i]={x[0],x[1],x[2],x[3],d};}Cy t(n);
 for(int p=0;p<24;p++)for(int f=0;f<16;f++){int mn[4]={99,99,99,99};static thread_local int y[64][5];for(int i=0;i<n;i++){for(int k=0;k<4;k++){int s=perm[p][k];int v=L[i][s];if(f>>k&1){v=-v;if(L[i][4]==s)v-=1;}y[i][k]=v;if(L[i][4]==s)y[i][4]=k;mn[k]=min(mn[k],v);}}
  for(int i=0;i<n;i++){int z[4];for(int k=0;k<4;k++)z[k]=y[i][k]-mn[k];t[i]=enc(z,y[i][4]);}sort(t.begin(),t.end());if(best.empty()||t<best)best=t;}return best;}
struct F{int f[4];};F feat(const Cy&g){map<unsigned,int>st;for(unsigned c:g){int x[4],d;dec(c,x,d);st[enc(x,0)]|=1<<(2*d);x[d]++;st[enc(x,0)]|=1<<(2*d+1);}F r={{(int)g.size(),0,0,0}};for(auto&z:st){int k=__builtin_popcount(z.second);if(k==2){bool s=false;for(int e=0;e<4;e++)if((z.second>>(2*e)&3)==3)s=true;r.f[s?2:1]++;}else r.f[3]+=k/2-1;}return r;}
bool conn(const Cy&g){map<unsigned,vector<int>>at;int n=g.size();for(int i=0;i<n;i++){int x[4],d;dec(g[i],x,d);at[enc(x,0)].push_back(i);x[d]++;at[enc(x,0)].push_back(i);}vector<int>p(n);iota(p.begin(),p.end(),0);function<int(int)>f=[&](int x){return p[x]==x?x:p[x]=f(p[x]);};for(auto&z:at)for(int i:z.second)p[f(i)]=f(z.second[0]);for(int i=0;i<n;i++)if(f(i)!=f(0))return false;return true;}
int main(int c,char**v){int M=atoi(v[1]);int np=0;int a[4]={0,1,2,3};do{for(int k=0;k<4;k++)perm[np][k]=a[k];np++;}while(next_permutation(a,a+4));
 set<Cy>seen;vector<Cy>q;{int x[4]={16,16,16,16};Cy g;g.push_back(enc(x,0));g.push_back(enc(x,1));x[0]++;g.push_back(enc(x,1));x[0]--;x[1]++;g.push_back(enc(x,0));g=canon(g);seen.insert(g);q.push_back(g);}
 ofstream out(v[2]);for(size_t h=0;h<q.size();h++){Cy g=q[h];for(unsigned&z:g){int x[4],d;dec(z,x,d);for(int k=0;k<4;k++)x[k]+=8;z=enc(x,d);}F f0=feat(g);out<<"C "<<h;for(int k:f0.f)out<<' '<<k;out<<"\n";
  for(unsigned l:g){int x[4],d;dec(l,x,d);out<<"L";for(int e=0;e<4;e++)if(e!=d)for(int s=0;s<2;s++){int y[4];copy(x,x+4,y);if(s)y[e]--;unsigned p[4];p[0]=enc(y,d);p[1]=enc(y,e);y[d]++;p[2]=enc(y,e);y[d]--;y[e]++;p[3]=enc(y,d);Cy n=g;for(unsigned z:p){auto it=find(n.begin(),n.end(),z);if(it==n.end())n.push_back(z);else n.erase(it);}F f=feat(n);for(int k=0;k<4;k++)out<<' '<<f.f[k]-f0.f[k];if((int)n.size()<=M&&n.size()&&conn(n)){Cy cn=canon(n);if(seen.insert(cn).second)q.push_back(cn);}}out<<"\n";}}
 map<int,int>H;for(auto&g:q)H[g.size()]++;for(auto&z:H)printf("len %d classes %d\n",z.first,z.second);}
