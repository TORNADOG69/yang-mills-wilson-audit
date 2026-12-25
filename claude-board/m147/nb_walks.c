// M147 item 2 (own code). Distinct edge-label arrays of single closed cyclically nonbacktracking walks
// of length D on K3 x K3 x K3. Every start vertex, every first edge, no min-vertex trick; closing step must
// differ from the first edge (cyclic NB). Label array = number of traversals of each undirected edge.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define NV 27
#define NE 81
static int nbr[NV][6], ned[NV][6];
typedef struct { uint64_t a[6]; } Key;   // 81 edges x 4-bit counters (labels <= 15)
static Key *tab; static unsigned char *occ; static size_t cap, nkeys;
static uint64_t hsh(const Key*k){ uint64_t h=1469598103934665603ULL; for(int i=0;i<6;i++){ h^=k->a[i]; h*=1099511628211ULL; h^=h>>29; } return h; }
static void ins(const Key*k){ size_t i=hsh(k)&(cap-1); while(occ[i]){ if(!memcmp(&tab[i],k,sizeof(Key))) return; i=(i+1)&(cap-1);} occ[i]=1; tab[i]=*k; nkeys++; }
static Key cur; static int D, first, start; static long long walks;
static void add(int e,int d){ cur.a[e/16] += (uint64_t)d << (4*(e%16)); }
static void rec(int v,int len,int last){
  if(len==D){ if(v==start && last!=first){ walks++; ins(&cur);} return; }
  for(int j=0;j<6;j++){ int e=ned[v][j]; if(e==last) continue; int w=nbr[v][j];
    if(len==0) first=e;
    add(e,1); rec(w,len+1,e); add(e,-1); }
}
int main(int argc,char**argv){
  int Dmax=argc>1?atoi(argv[1]):10;
  int eu[NE],ew[NE],k=0;
  for(int v=0;v<NV;v++){int c[3]={v%3,(v/3)%3,v/9}; for(int a=0;a<3;a++){int d[3]={c[0],c[1],c[2]}; d[a]=(d[a]+1)%3; eu[k]=v; ew[k]=d[0]+3*d[1]+9*d[2]; k++;}}
  int dg[NV]={0}; for(int e=0;e<NE;e++){ nbr[eu[e]][dg[eu[e]]]=ew[e]; ned[eu[e]][dg[eu[e]]++]=e; nbr[ew[e]][dg[ew[e]]]=eu[e]; ned[ew[e]][dg[ew[e]]++]=e; }
  cap=1<<24; tab=malloc(cap*sizeof(Key)); occ=calloc(cap,1);
  for(D=3;D<=Dmax;D++){ memset(occ,0,cap); nkeys=0; walks=0; memset(&cur,0,sizeof cur);
    for(start=0;start<NV;start++) rec(start,0,-1);
    printf("D=%d closed_cyclic_NB_walks(rooted,oriented)=%lld distinct_label_arrays=%zu\n",D,walks,nkeys); fflush(stdout); }
  return 0;
}
