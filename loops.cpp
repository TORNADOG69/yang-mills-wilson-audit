// usage: loops 18 > loop_histograms.txt (2 minutes). rooted simple loops winding once in t on the 12 x 12 x 8 torus, first step = forward t link (0,0,0)->(0,0,1).
// prints, per length, count, monotone count and the histogram of chord vectors (n0..n4) = vertices with c extra internal neighbours.
#include <cstdio>
#include <cstdlib>
#include <map>
#include <array>
#include <vector>
using namespace std; const int S=12,T=8; int LM; bool vis[S][S][T]; struct P{int y,z,t;}; vector<P> path; 
map<array<int,5>,long> H[40]; long cnt[40],mono[40];
int m(int a,int n){return ((a%n)+n)%n;}
int D[6][3]={{0,0,1},{0,0,-1},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0}};
void rec(int y,int z,int t,int len,bool mn){ // path holds len vertices visited; len-1 steps... position (y,z,t) lifted
  for(auto&d:D){int Y=y+d[0],Z=z+d[1],U=t+d[2];int used=len+1; bool mm=mn&&d[2]>=0;
    if(Y==0&&Z==0&&U==T){int L=used; if(L<=LM){cnt[L]++; if(mm)mono[L]++; array<int,5>h{};for(auto&p:path){int c=0;for(auto&e:D)c+=vis[m(p.y+e[0],S)][m(p.z+e[1],S)][m(p.t+e[2],T)];h[c-2]++;}H[L][h]++;} continue;}
    int r=abs(Y)+abs(Z)+abs(U-T); if(r>LM-used)continue; bool&v=vis[m(Y,S)][m(Z,S)][m(U,T)]; if(v)continue; v=true;path.push_back({Y,Z,U});rec(Y,Z,U,used,mm);path.pop_back();v=false;}
}
int main(int a,char**b){LM=atoi(b[1]);vis[0][0][0]=vis[0][0][1]=true;path.push_back({0,0,0});path.push_back({0,0,1});rec(0,0,1,1,true);
 for(int L=8;L<=LM;L+=2){printf("L %d %ld %ld\n",L,cnt[L],mono[L]);for(auto&x:H[L]){printf("H %d",L);for(int c:x.first)printf(" %d",c);printf(" %ld\n",x.second);}}}
