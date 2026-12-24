// Rooted simple closed walks of length 2h on the 4^3 torus by splitting into two SAW halves of length h meeting at v.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned long long u64;
static int nb[64][6]; static u64 *mk[64]; static long n[64], cap[64];
static int H;
static void dfs(int v,u64 seen,int len){ if(len==H){ if(n[v]==cap[v]){cap[v]=cap[v]?2*cap[v]:1024; mk[v]=realloc(mk[v],cap[v]*8);} mk[v][n[v]++]=seen; return;}
  for(int d=0;d<6;d++){int w=nb[v][d]; if(seen>>w&1)continue; dfs(w,seen|(1ULL<<w),len+1);} }
static u64 rng=88172645463325252ULL; static inline u64 xr(){rng^=rng<<13;rng^=rng>>7;rng^=rng<<17;return rng;}
int main(int argc,char**argv){H=atoi(argv[1]); long samples=atol(argv[2]);
 for(int v=0;v<64;v++){int c[3]={v&3,(v>>2)&3,v>>4};for(int d=0;d<6;d++){int e[3]={c[0],c[1],c[2]};e[d/2]=(e[d/2]+(d%2?3:1))&3;nb[v][d]=e[0]+4*e[1]+16*e[2];}}
 dfs(0,1ULL,0);
 double est=0,var=0; unsigned long long exact=0; int doexact=(samples==0);
 for(int v=1;v<64;v++){ if(!n[v])continue; u64 want=(1ULL)|(1ULL<<v); u64 *a=mk[v]; long m=n[v];
   if(doexact){ unsigned long long c=0; for(long i=0;i<m;i++)for(long j=0;j<m;j++) if((a[i]&a[j])==want) c++; exact+=c; }
   else { long hit=0; for(long s=0;s<samples;s++){ u64 x=a[xr()%m], y=a[xr()%m]; if((x&y)==want) hit++; }
     double p=(double)hit/samples, tot=(double)m*m; est+=p*tot; var+=tot*tot*p*(1-p)/samples; } }
 if(doexact) printf("L=%d rooted exact %llu unoriented %.6g\n",2*H,exact,exact*64.0/(4.0*H));
 else printf("L=%d rooted est %.6g +- %.2g unoriented %.6g\n",2*H,est,sqrt(var),est*64.0/(4.0*H));
}
