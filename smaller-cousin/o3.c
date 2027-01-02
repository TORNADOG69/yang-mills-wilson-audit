// 2D O(3) model, periodic T x L, Wolff single clusters + overrelaxation. Prints mean bond energy sum,
// its error, <(-1)^Q>, <Q^2>, <M^2>/V  (Q = Berg-Luscher geometric charge)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double U(){return(nx()>>11)*0x1p-53;}
static double (*S)[3];static int (*nb)[4];static int *st;static char*mk;
static inline double dot(double*a,double*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline double area(double*a,double*b,double*c){double t=a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0]);
 return 2*atan2(t,1+dot(a,b)+dot(b,c)+dot(c,a));}
int main(int c,char**v){int T=atoi(v[1]),L=atoi(v[2]);double b=atof(v[3]);long N=atol(v[4]);long seed=atol(v[5]);
 for(int i=0;i<4;i++){uint64_t z=(seed*1000003ULL+(uint64_t)(b*1e6)+T*7919+L*104729)+(i+1)*0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 int V=T*L;S=malloc(V*24);nb=malloc(V*16);st=malloc(V*4);mk=calloc(V,1);
 for(int t=0;t<T;t++)for(int x=0;x<L;x++){int i=t*L+x;nb[i][0]=t*L+(x+1)%L;nb[i][1]=((t+1)%T)*L+x;nb[i][2]=t*L+(x+L-1)%L;nb[i][3]=((t+T-1)%T)*L+x;
  double z=2*U()-1,p=2*M_PI*U(),r=sqrt(1-z*z);S[i][0]=r*cos(p);S[i][1]=r*sin(p);S[i][2]=z;}
 int nbin=50;double be=0,be2=0,bq=0,bq2=0,q2=0,m2=0;long per=N/nbin;double acc=0;long nc=4;double csz=0;long ccount=0;
 for(long it=-N/10;it<N;it++){
  static double E0,Q0;if(it==0){E0=Q0=0;nc=(long)(V/(csz/ccount))+1;}
  if(it<0&&it>-N/20&&ccount)nc=(long)(V/(csz/ccount))+1;
  for(long k=0;k<nc;k++){double z=2*U()-1,p=2*M_PI*U(),r=sqrt(1-z*z),R[3]={r*cos(p),r*sin(p),z};
   int i=(int)(U()*V),n=0,sz=0;st[n++]=i;double a=dot(S[i],R);for(int j=0;j<3;j++)S[i][j]-=2*a*R[j];
   while(n){int u=st[--n];sz++;double au=dot(S[u],R);for(int d=0;d<4;d++){int w=nb[u][d];double aw=dot(S[w],R);double x=2*b*au*aw;
     if(x<0&&U()<1-exp(x)){for(int j=0;j<3;j++)S[w][j]-=2*aw*R[j];st[n++]=w;}}}
   csz+=sz;ccount++;}
  // overrelaxation sweep
  for(int i=0;i<V;i++){double h[3]={0,0,0};for(int d=0;d<4;d++)for(int j=0;j<3;j++)h[j]+=S[nb[i][d]][j];double hh=dot(h,h);if(hh<1e-12)continue;double a=2*dot(h,S[i])/hh;for(int j=0;j<3;j++)S[i][j]=a*h[j]-S[i][j];
   }
  if(it%64==0)for(int i=0;i<V;i++){double n=1/sqrt(dot(S[i],S[i]));for(int j=0;j<3;j++)S[i][j]*=n;}
  if(it<0)continue;
  double e=0,q=0,M[3]={0,0,0};for(int i=0;i<V;i++){int r=nb[i][0],u=nb[i][1],ru=nb[r][1];e+=dot(S[i],S[r])+dot(S[i],S[u]);q+=area(S[i],S[r],S[ru])+area(S[i],S[ru],S[u]);for(int j=0;j<3;j++)M[j]+=S[i][j];}
  long Q=lround(q/(4*M_PI));double sg=(Q&1)?-1:1;E0+=e;Q0+=sg;q2+=(double)Q*Q;m2+=dot(M,M)/V;
  if((it+1)%per==0){E0/=per;Q0/=per;be+=E0;be2+=E0*E0;bq+=Q0;bq2+=Q0*Q0;E0=Q0=0;}
 }
 be/=nbin;be2/=nbin;bq/=nbin;bq2/=nbin;
 printf("%d %d %.4f %.6f %.6f %.6f %.6f %.6f %.4f\n",T,L,b,be,sqrt((be2-be*be)/(nbin-1)),bq,sqrt(fabs(bq2-bq*bq)/(nbin-1)),q2/N,m2/N);}
