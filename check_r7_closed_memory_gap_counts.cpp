// Exact finite-memory closed walk count, 4^3 torus, not exact self-avoiding cycle count.
// Every actual simple cycle is counted. Any short-memory repeats are excluded; longer repeats may remain.
#include <array>
#include <vector>
#include <unordered_map>
#include <iostream>
#include <string>
#include <algorithm>
#include <cstdint>
#include <cassert>
using namespace std;using U=unsigned __int128;using A=array<int,3>;
struct Tr{int j;array<unsigned char,64> p;};
struct State{vector<int> w;vector<Tr> t;};
int vid(A a){return (a[0]&3)+4*(a[1]&3)+16*(a[2]&3);} A pos(int v){return {v&3,(v>>2)&3,v>>4};}
A add(A a,int d){a[d/2]+=d%2?-1:1;return a;}
uint32_t key(const vector<int>&w){uint32_t q=1;for(int d:w)q=q*8+d;return q;}
string out(U v){if(!v)return "0";string s;while(v){s.push_back('0'+v%10);v/=10;}reverse(s.begin(),s.end());return s;}
int orbitkey(int v){A x=pos(v);for(int &a:x)a=min(a,4-a);sort(x.begin(),x.end());return x[0]+3*x[1]+9*x[2];}
int main(int argc,char**argv){int W=atoi(argv[1]),N=atoi(argv[2]);assert(W>=1&&W<=10&&N<=54);vector<State> states;unordered_map<uint32_t,int> ids;states.push_back({{}, {}});ids[1]=0;
for(size_t i=0;i<states.size();i++){auto w=states[i].w;A a{};uint64_t seen=1;for(int d:w){a=add(a,d);seen|=uint64_t(1)<<vid(a);}for(int d=0;d<6;d++){A b=add(a,d);if(seen>>vid(b)&1)continue;auto v=w;v.push_back(d);if((int)v.size()>W)v.erase(v.begin());A ax{-1,-1,-1},sg{1,1,1};int m=0;for(int q:v)if(ax[q/2]<0){ax[q/2]=m++;sg[q/2]=q%2?-1:1;}for(int k=0;k<3;k++)if(ax[k]<0)ax[k]=m++;for(int&q:v){int a=q/2,si=q%2?-1:1;q=2*ax[a]+(si*sg[a]<0);}uint32_t k=key(v);int j;if(auto it=ids.find(k);it!=ids.end())j=it->second;else{j=states.size();ids[k]=j;states.push_back({v,{}});}Tr t{j,{}};for(int z=0;z<64;z++){auto x=add(pos(z),d);A y;for(int u=0;u<3;u++)y[ax[u]]=sg[u]*x[u];t.p[z]=vid(y);}states[i].t.push_back(t);}}
cerr<<"states "<<states.size()<<" W "<<W<<"\n";vector<array<U,64>> cur(states.size()),nxt(states.size());cur[0][0]=1;U bound=1;
for(int l=1;l<=N;l++){for(auto &a:nxt)a.fill(0);for(size_t i=0;i<states.size();i++){if((int)states[i].w.size()!=min(l-1,W))continue;auto &a=cur[i];for(auto&t:states[i].t){auto &b=nxt[t.j];for(int z=0;z<64;z++)b[t.p[z]]+=a[z];}}swap(cur,nxt);bound=l==1?6:bound*5;U total=0,cl=0;array<U,27> orb{};array<int,27> os{};for(int z=0;z<64;z++)os[orbitkey(z)]++;for(auto&a:cur){for(int z=0;z<64;z++){assert(a[z]<=bound);total+=a[z];orb[orbitkey(z)]+=a[z];}cl+=a[0];}U mx=0;for(int s=1;s<27;s++)if(os[s]){assert(orb[s]%os[s]==0);mx=max(mx,orb[s]/os[s]);}cout<<"gap "<<l<<" "<<out(mx)<<"\n";assert(total<=bound);if(l>W&&l%2==0){assert(cl <= (~U(0)-l)/32); U count=(cl*32+l-1)/l;cout<<l<<" "<<out(cl)<<" "<<out(count)<<"\n";}}
}
