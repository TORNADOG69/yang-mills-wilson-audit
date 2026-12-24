// Exact count of rooted simple closed walks of length 2H on the 4^3 torus via disjoint half-path pairs.
// For each endpoint orbit representative v: pairs (A,B) of H-step SAWs 0->v with disjoint interiors,
// counted by inclusion-exclusion over subsets of A's interior: sum_S (-1)^|S| #{B : S subset int(B)}.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static int nb[64][6], H, target; static u64 *W; static long nW, cap;
static void dfs(int v,u64 seen,int len){ if(len==H){ if(v==target){ if(nW==cap){cap=cap?2*cap:1<<16; W=realloc(W,cap*8);} W[nW++]=seen&~(1ULL|(1ULL<<target)); } return;}
  for(int d=0;d<6;d++){int w=nb[v][d]; if(seen>>w&1)continue; if(len+1<H && w==target) continue; dfs(w,seen|(1ULL<<w),len+1);} }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){H=atoi(argv[1]);
 for(int v=0;v<64;v++){int c[3]={v&3,(v>>2)&3,v>>4};for(int d=0;d<6;d++){int e[3]={c[0],c[1],c[2]};e[d/2]=(e[d/2]+(d%2?3:1))&3;nb[v][d]=e[0]+4*e[1]+16*e[2];}}
 // orbit representatives by sorted |coord| in {0,1,2}, with orbit sizes
 int reps[27],osz[27],nr=0; int seenk[27]={0},cnt[27]={0},rep[27];
 for(int v=1;v<64;v++){int c[3]={v&3,(v>>2)&3,v>>4};for(int i=0;i<3;i++)if(c[i]==3)c[i]=1; // |coord| mod 4
   int s[3]={c[0],c[1],c[2]}; for(int i=0;i<3;i++)for(int j=i+1;j<3;j++)if(s[j]<s[i]){int t=s[i];s[i]=s[j];s[j]=t;}
   int k=s[0]+3*s[1]+9*s[2]; if(!seenk[k]){seenk[k]=1;rep[k]=v;} cnt[k]++;}
 u128 total=0;
 for(int k=0;k<27;k++){ if(!seenk[k])continue; target=rep[k]; nW=0; dfs(0,1ULL,0);
   long nk=0; for(long i=0;i<nW;i++) nk+=1L<<__builtin_popcountll(W[i]);
   u64 *K=malloc(nk*8); long t=0;
   for(long i=0;i<nW;i++){u64 m=W[i]; u64 s=m; for(;;){K[t++]=s; if(!s)break; s=(s-1)&m;}}
   qsort(K,nk,8,cmp);
   // compress
   long u=0; long *C=malloc(nk*sizeof(long)); for(long i=0;i<nk;){long j=i;while(j<nk&&K[j]==K[i])j++;K[u]=K[i];C[u]=j-i;u++;i=j;}
   __int128 pairs=0;
   for(long i=0;i<nW;i++){u64 m=W[i]; u64 s=m; for(;;){ long lo=0,hi=u-1; while(lo<hi){long md=(lo+hi)/2; if(K[md]<s)lo=md+1; else hi=md;}
       long c=(K[lo]==s)?C[lo]:0; if(__builtin_popcountll(s)&1) pairs-=c; else pairs+=c; if(!s)break; s=(s-1)&m;}}
   free(K);free(C);
   fprintf(stderr,"orbit %d rep %d size %d halves %ld pairs %lld\n",k,target,cnt[k],nW,(long long)pairs);
   total+=(u128)pairs*cnt[k]; }
 unsigned long long hi=(unsigned long long)(total>>64), lo=(unsigned long long)total;
 printf("H=%d rooted closed (hi,lo)=(%llu,%llu) rooted=%.0Lf unoriented=%.6Lf\n",H,hi,lo,(long double)total,(long double)total*64.0L/(4.0L*H));
}
