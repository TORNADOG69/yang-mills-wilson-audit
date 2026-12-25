// M147 item 2 (own code). Count admissible SU(2) spin-network edge labelings on K3 x K3 x K3
// (27 vertices, 81 edges, simple 6-regular) with total label sum D.
// Admissible: at each vertex the incident label sum is even and the largest label <= sum of the others.
// Reports: number of labelings, number with connected support, and invariant modes
// = sum over labelings of prod_v dim Inv(V_{n_1} (x) ... (x) V_{n_k}) (n = 2j).
// Also: labels per center charge (parity of the label sum on the links crossing the x=2->0, y, z cuts).
// Method: DFS over edges in a fixed order, pruning with a deficiency lower bound.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#define NV 27
#define NE 81
static int eu[NE], ew[NE];
static int s[NV], mx[NV], rem[NV], lab[NE];
static int D;
static long long cnt, conn, modes; static long long bych[8]; static int ech[NE];
static int order[NE];

static int def(int v){
  if (rem[v]==0){ if ((s[v]&1) || 2*mx[v]>s[v]) return 1000; return 0; }
  int a = 2*mx[v]-s[v]; int b = s[v]&1; return a>b?a:b;
}
// dim of SU(2) invariants in tensor product of labels (n=2j), via Clebsch-Gordan convolution
static long long invdim(int *ns, int k){
  long long c[64]; memset(c,0,sizeof c); c[0]=1; int top=0;
  for(int i=0;i<k;i++){ int n=ns[i]; long long d[64]; memset(d,0,sizeof d);
    for(int J=0;J<=top;J++) if(c[J]) for(int K=abs(J-n);K<=J+n;K+=2) d[K]+=c[J];
    top+=n; memcpy(c,d,sizeof c);}
  return c[0];
}
static int par[NV]; static int fnd(int x){ while(par[x]!=x) x=par[x]=par[par[x]]; return x; }
static void leaf(void){
  cnt++;
  for(int v=0;v<NV;v++) par[v]=v;
  int comps=0, used[NV]={0};
  for(int e=0;e<NE;e++) if(lab[e]){ used[eu[e]]=used[ew[e]]=1; int a=fnd(eu[e]),b=fnd(ew[e]); if(a!=b) par[a]=b; }
  for(int v=0;v<NV;v++) if(used[v] && fnd(v)==v) comps++;
  if(comps==1) conn++;
  long long m=1;
  for(int v=0;v<NV;v++) if(used[v]){ int ns[6],k=0; for(int e=0;e<NE;e++) if(lab[e] && (eu[e]==v||ew[e]==v)) ns[k++]=lab[e]; m*=invdim(ns,k); }
  modes+=m;
  int ch=0; for(int e=0;e<NE;e++) if(lab[e]&1) ch^=ech[e]; bych[ch]++;
}
static void rec(int i, int B, int sumdef){
  if (i==NE){ if(B==0 && sumdef==0) leaf(); return; }
  int e=order[i], u=eu[e], w=ew[e];
  int su=s[u], mu=mx[u], sw=s[w], mw=mx[w];
  int d0 = def(u)+def(w);
  rem[u]--; rem[w]--;
  for(int L=0; L<=B; L++){
    s[u]=su+L; mx[u]= mu>L?mu:L; s[w]=sw+L; mx[w]= mw>L?mw:L; lab[e]=L;
    int nd = sumdef - d0 + def(u) + def(w);
    if (nd < 1000 && nd <= 2*(B-L)) rec(i+1, B-L, nd);
  }
  rem[u]++; rem[w]++; s[u]=su; mx[u]=mu; s[w]=sw; mx[w]=mw; lab[e]=0;
}
int main(int argc,char**argv){
  int Dmax = argc>1? atoi(argv[1]) : 10;
  int k=0;
  for(int v=0;v<NV;v++){ int x=v%3,y=(v/3)%3,z=v/9; int c[3]={x,y,z};
    for(int a=0;a<3;a++){ int d[3]={x,y,z}; d[a]=(c[a]+1)%3; eu[k]=v; ew[k]=d[0]+3*d[1]+9*d[2]; ech[k]=(c[a]==2)?(1<<a):0; k++; } }
  // sanity: simple 6-regular
  int deg[NV]={0}; for(int e=0;e<NE;e++){deg[eu[e]]++;deg[ew[e]]++; for(int f=0;f<e;f++) if((eu[e]==eu[f]&&ew[e]==ew[f])||(eu[e]==ew[f]&&ew[e]==eu[f])) {printf("multi-edge!\n");return 1;} if(eu[e]==ew[e]){printf("loop\n");return 1;}}
  for(int v=0;v<NV;v++) if(deg[v]!=6){printf("deg\n");return 1;}
  // edge order: by larger endpoint, then smaller
  for(int e=0;e<NE;e++) order[e]=e;
  for(int a=0;a<NE;a++) for(int b=a+1;b<NE;b++){ int ea=order[a], eb=order[b];
    int ka = (eu[ea]>ew[ea]?eu[ea]:ew[ea])*100 + (eu[ea]<ew[ea]?eu[ea]:ew[ea]);
    int kb = (eu[eb]>ew[eb]?eu[eb]:ew[eb])*100 + (eu[eb]<ew[eb]?eu[eb]:ew[eb]);
    if (kb<ka){ order[a]=eb; order[b]=ea; } }
  for(D=2; D<=Dmax; D++){
    memset(s,0,sizeof s); memset(mx,0,sizeof mx); memset(lab,0,sizeof lab);
    for(int v=0;v<NV;v++) rem[v]=6;
    cnt=conn=modes=0; for(int c=0;c<8;c++) bych[c]=0; rec(0,D,0);
    printf("D=%d all_labels=%lld connected_support=%lld invariant_modes=%lld  labels_by_center_charge(xyz parity bits 0..7)=", D, cnt, conn, modes);
    for(int c=0;c<8;c++) printf("%lld ", bych[c]); printf("\n"); fflush(stdout);
  }
  return 0;
}
