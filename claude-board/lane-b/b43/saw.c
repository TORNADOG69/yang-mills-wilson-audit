// Independent brute force: self-avoiding walks from root on the 4^3 torus.
#include <stdio.h>
#include <stdint.h>
#include <string.h>
#define H 14
static unsigned long long cnt[H+1][64]; static unsigned long long closed[H+2];
static int nb[64][6];
static void dfs(int v,uint64_t seen,int len){
  for(int d=0;d<6;d++){int w=nb[v][d];
    if(w==0 && len+1>=3){closed[len+1]++;continue;}
    if(seen>>w&1)continue;
    if(len+1<=H){cnt[len+1][w]++; if(len+1<H) dfs(w,seen|(1ULL<<w),len+1);}
  }
}
int main(){for(int v=0;v<64;v++){int x=v&3,y=(v>>2)&3,z=v>>4;int c[3]={x,y,z};
  for(int d=0;d<6;d++){int e[3]={c[0],c[1],c[2]};e[d/2]=(e[d/2]+(d%2?3:1))&3;nb[v][d]=e[0]+4*e[1]+16*e[2];}}
  dfs(0,1ULL,0);
  for(int h=1;h<=H;h++){unsigned long long mx=0,tot=0;for(int v=1;v<64;v++){tot+=cnt[h][v];if(cnt[h][v]>mx)mx=cnt[h][v];}printf("saw %d max %llu total %llu\n",h,mx,tot);}
  for(int L=3;L<=H+1;L++)if(closed[L])printf("closedrooted %d %llu unoriented %llu\n",L,closed[L],closed[L]*64/(2*L));
}
