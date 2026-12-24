// B62: independent exact count of simple closed cycles of length 2H on the 4^3 torus, split by centre winding class
// (displacement mod 8 per axis: 0 or 4). Half-path pairs 0->v with disjoint interiors, inclusion-exclusion over
// subsets of A's interior, B indexed by its own winding-class bits. Different method from Dot's canonical enumeration.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int nb[64][6], H, target; static int dstep[6][3];
typedef struct { u64 m; int cls; } Half; static Half *W; static long nW, cap; static int tv[3];
static void dfs(int v,u64 seen,int len,int *disp){ if(len==H){ if(v==target){ int cls=0; for(int i=0;i<3;i++){int r=((disp[i]-tv[i])%8+8)%8; if(r!=0 && r!=4){fprintf(stderr,"bad\n");exit(1);} if(r==4) cls|=1<<i;}
      if(nW==cap){cap=cap?2*cap:1<<16; W=realloc(W,cap*sizeof(Half));} W[nW].m=seen&~(1ULL|(1ULL<<target)); W[nW].cls=cls; nW++; } return;}
  for(int d=0;d<6;d++){int w=nb[v][d]; if(seen>>w&1)continue; if(len+1<H && w==target) continue; for(int i=0;i<3;i++)disp[i]+=dstep[d][i]; dfs(w,seen|(1ULL<<w),len+1,disp); for(int i=0;i<3;i++)disp[i]-=dstep[d][i];} }
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
int main(int argc,char**argv){H=atoi(argv[1]);
 for(int d=0;d<6;d++){for(int i=0;i<3;i++)dstep[d][i]=0; dstep[d][d/2]=(d%2)?-1:1;}
 for(int v=0;v<64;v++){int c[3]={v&3,(v>>2)&3,v>>4};for(int d=0;d<6;d++){int e[3]={c[0],c[1],c[2]};e[d/2]=(e[d/2]+(d%2?3:1))&3;nb[v][d]=e[0]+4*e[1]+16*e[2];}}
 // full sum over all 63 targets (no orbit reduction, so winding classes need no symmetrization)
 __int128 tot[8]={0};
 for(target=1;target<64;target++){ tv[0]=target&3; tv[1]=(target>>2)&3; tv[2]=target>>4; nW=0; int disp[3]={0,0,0}; dfs(0,1ULL,0,disp);
   u64 *K[8]; long nk[8]={0}; long *C[8]; long u[8];
   for(long i=0;i<nW;i++) nk[W[i].cls]+=1L<<__builtin_popcountll(W[i].m);
   for(int c=0;c<8;c++){K[c]=malloc((nk[c]+1)*8); nk[c]=0;}
   for(long i=0;i<nW;i++){u64 m=W[i].m,s=m; int c=W[i].cls; for(;;){K[c][nk[c]++]=s; if(!s)break; s=(s-1)&m;}}
   for(int c=0;c<8;c++){ qsort(K[c],nk[c],8,cmp); C[c]=malloc((nk[c]+1)*sizeof(long)); u[c]=0;
     for(long i=0;i<nk[c];){long j=i;while(j<nk[c]&&K[c][j]==K[c][i])j++;K[c][u[c]]=K[c][i];C[c][u[c]]=j-i;u[c]++;i=j;} }
   for(long i=0;i<nW;i++){u64 m=W[i].m,s=m; int a=W[i].cls; for(;;){ int sg=(__builtin_popcountll(s)&1)?-1:1;
       for(int b=0;b<8;b++){ if(!u[b])continue; long lo=0,hi=u[b]-1; while(lo<hi){long md=(lo+hi)/2; if(K[b][md]<s)lo=md+1; else hi=md;}
         if(K[b][lo]==s) tot[a^b]+=sg*(__int128)C[b][lo]; }
       if(!s)break; s=(s-1)&m;}}
   for(int c=0;c<8;c++){free(K[c]);free(C[c]);}
   fprintf(stderr,"target %d halves %ld\n",target,nW); }
 // rooted closed walks at 0 per class -> unoriented cycles = 64*R/(4H)
 long double all=0; for(int c=0;c<8;c++){ long double R=(long double)tot[c]; long double cyc=R*64.0L/(4.0L*H); all+=cyc;
   printf("L=%d class %d%d%d rooted %.0Lf cycles %.4Lf\n",2*H,(c>>2)&1,(c>>1)&1,c&1,R,cyc);} 
 long double s1=0,s2=0; for(int c=0;c<8;c++){long double cyc=(long double)tot[c]*64.0L/(4.0L*H); int p=__builtin_popcount(c); if(p==1)s1+=cyc; if(p==2)s2+=cyc;}
 printf("L=%d total cycles %.4Lf  single-charge %.4Lf  double-charge %.4Lf\n",2*H,all,s1,s2);
}
