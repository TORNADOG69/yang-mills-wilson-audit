/* mode 2: F=|P_C f|^2 directly, cut slices 0 and LT/2 frozen, two conditional chains.
   E26: rho=|P_E f|^2/F for SU(2) Wilson, LS^3 x LT. f = E-irrep (2 comps) spatial-plaquette shear of APE-smeared links in one slice, averaged over a 2^3 cube.
   mode 0: F: local correlator <f(x,t)f(x,t+d)>, d=0..6, all translations.  mode 1: |P_E f|^2 = E[fbar1 fbar2], two conditional chains with the box surface E frozen.
   usage: rho mode beta seed seconds i w s burn meas nsm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <time.h>
#include <stdint.h>
#ifndef FULL
#define FULL 0 /* 0: Astra's collar, links lying in exactly one facet; 1: all facet links (larger set, first runs E_*) */
#endif
#define LS 8
#define LT 12
#define V (LS*LS*LS*LT)
typedef struct{double a[4];} Q;
static Q U[V][4],S0[V][4]; static int up[V][4],dn[V][4]; static char fr[V][4]; static uint64_t st;
static inline double rn(){st^=st>>12;st^=st<<25;st^=st>>27;return ((st*2685821657736338717ULL)>>11)*(1.0/9007199254740992.0)+1e-17;}
static inline Q mul(Q x,Q y){Q r;double*a=x.a,*b=y.a;r.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];r.a[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];r.a[2]=a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3];r.a[3]=a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static inline Q add(Q x,Q y){for(int i=0;i<4;i++)x.a[i]+=y.a[i];return x;}
static int id(int t,int x,int y,int z){t=(t+4*LT)%LT;x=(x+4*LS)%LS;y=(y+4*LS)%LS;z=(z+4*LS)%LS;return ((t*LS+x)*LS+y)*LS+z;}
static void upd(double beta,int v,int m,int over){Q A={{0,0,0,0}};int vm=up[v][m];
 for(int n=0;n<4;n++)if(n!=m){A=add(A,mul(mul(U[vm][n],dg(U[up[v][n]][m])),dg(U[v][n])));int d=dn[v][n];A=add(A,mul(mul(dg(U[up[d][m]][n]),dg(U[d][m])),U[d][n]));}
 double k=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]);if(k<1e-12)return;Q W=A;for(int i=0;i<4;i++)W.a[i]/=k;
 if(over){Q R=mul(mul(dg(W),dg(U[v][m])),dg(W));U[v][m]=R;return;}
 double al=beta*k,x0;for(;;){double c=cos(2*M_PI*rn());double l=-(log(rn())+c*c*log(rn()))/al;double r=rn();if(r*r<=1-l/2){x0=1-l;break;}}
 double r=sqrt(fmax(0,1-x0*x0)),c=2*rn()-1,s=sqrt(1-c*c),p=2*M_PI*rn();Q X={{x0,r*s*cos(p),r*s*sin(p),r*c}};Q R=mul(X,dg(W));double nn=0;for(int i=0;i<4;i++)nn+=R.a[i]*R.a[i];nn=1/sqrt(nn);for(int i=0;i<4;i++)R.a[i]*=nn;U[v][m]=R;}
static void sweep(double b,int over,int frz){for(int m=0;m<4;m++)for(int v=0;v<V;v++)if(!frz||!fr[v][m])upd(b,v,m,over);}
static Q SM[2][LS*LS*LS][3];
static void smear(int t,int n){int o=t*LS*LS*LS;for(int k=0;k<LS*LS*LS;k++)for(int m=0;m<3;m++)SM[0][k][m]=U[o+k][m+1];
 for(int j=0;j<n;j++){for(int k=0;k<LS*LS*LS;k++)for(int m=0;m<3;m++){Q A={{0,0,0,0}};int v=o+k;for(int q=0;q<3;q++)if(q!=m){A=add(A,mul(mul(SM[0][k][q],SM[0][up[v][q+1]-o][m]),dg(SM[0][up[v][m+1]-o][q])));int d=dn[v][q+1];A=add(A,mul(mul(dg(SM[0][d-o][q]),SM[0][d-o][m]),SM[0][up[d][m+1]-o][q]));}
   double z=0;for(int i=0;i<4;i++){A.a[i]=SM[0][k][m].a[i]+.5*A.a[i];z+=A.a[i]*A.a[i];}z=1/sqrt(z);for(int i=0;i<4;i++)A.a[i]*=z;SM[1][k][m]=A;}memcpy(SM[0],SM[1],sizeof SM[0]);}}
static void field(int t,double (*g)[2]){int o=t*LS*LS*LS;static double e[LS*LS*LS][2];
 for(int k=0;k<LS*LS*LS;k++){double p[3];int c=0;for(int m=0;m<3;m++)for(int n=m+1;n<3;n++){Q x=mul(SM[0][k][m],SM[0][up[o+k][m+1]-o][n]),y=mul(SM[0][k][n],SM[0][up[o+k][n+1]-o][m]);p[c++]=mul(x,dg(y)).a[0];}
  e[k][0]=(p[1]-p[2])/sqrt(2);e[k][1]=(p[1]+p[2]-2*p[0])/sqrt(6);}
 for(int x=0;x<LS;x++)for(int y=0;y<LS;y++)for(int z=0;z<LS;z++){double a=0,b=0;for(int q=0;q<8;q++){int k=id(0,x-(q&1),y-((q>>1)&1),z-(q>>2));a+=e[k][0];b+=e[k][1];}int k=id(0,x,y,z);g[k][0]=a/8;g[k][1]=b/8;}}
static double G[LT][LS*LS*LS][2];
int main(int c,char**v){int mode=atoi(v[1]);double b=atof(v[2]);st=88172645463325252ULL^(atoll(v[3])*0x9E3779B97F4A7C15ULL);double secs=atof(v[4]);int I=atoi(v[5]),w=atoi(v[6]),s=atoi(v[7]),burn=atoi(v[8]),meas=atoi(v[9]),ns=atoi(v[10]);
 for(int t=0;t<LT;t++)for(int x=0;x<LS;x++)for(int y=0;y<LS;y++)for(int z=0;z<LS;z++){int k=id(t,x,y,z);up[k][0]=id(t+1,x,y,z);dn[k][0]=id(t-1,x,y,z);up[k][1]=id(t,x+1,y,z);dn[k][1]=id(t,x-1,y,z);up[k][2]=id(t,x,y+1,z);dn[k][2]=id(t,x,y-1,z);up[k][3]=id(t,x,y,z+1);dn[k][3]=id(t,x,y,z-1);for(int m=0;m<4;m++){Q u;double n=0;for(int i=0;i<4;i++){u.a[i]=(i==0)+.3*(rn()-.5);n+=u.a[i]*u.a[i];}for(int i=0;i<4;i++)u.a[i]/=sqrt(n);U[k][m]=u;}}
 /* frozen: links lying in a common facet of the box */
 for(int t=-w;t<=w;t++)for(int x=-s;x<=s;x++)for(int y=-s;y<=s;y++)for(int z=-s;z<=s;z++)for(int m=0;m<4;m++){int p[4]={t,x,y,z},h[4]={w,s,s,s},q[4];memcpy(q,p,sizeof p);q[m]++;if(q[m]>h[m])continue;int on=0;for(int a=0;a<4;a++)if(abs(p[a])==h[a]&&q[a]==p[a])on++;if(FULL?on>0:on==1)fr[id(t,x,y,z)][m]=1;}
 if(mode==2){memset(fr,0,sizeof fr);for(int j=0;j<LS*LS*LS;j++)for(int m=1;m<4;m++){fr[j][m]=1;fr[(LT/2)*LS*LS*LS+j][m]=1;}}
 for(int k=0;k<400;k++){sweep(b,0,0);sweep(b,1,0);}
 struct timespec a0,a1;clock_gettime(CLOCK_MONOTONIC,&a0);long N=0;
 for(;;){clock_gettime(CLOCK_MONOTONIC,&a1);if(a1.tv_sec-a0.tv_sec>secs)break;
  if(mode==0){double C[7]={0},pl=0;for(int k=0;k<20;k++){sweep(b,0,0);sweep(b,1,0);sweep(b,1,0);for(int t=0;t<LT;t++){smear(t,ns);field(t,G[t]);}
    for(int d=0;d<7;d++){double z=0;for(int t=0;t<LT;t++){double(*p)[2]=G[t],(*q)[2]=G[(t+d)%LT];for(int j=0;j<LS*LS*LS;j++)z+=p[j][0]*q[j][0]+p[j][1]*q[j][1];}C[d]+=z/(2.*V);}
    for(int j=0;j<V;j+=7){Q x=mul(U[j][1],U[up[j][1]][2]),y=mul(U[j][2],U[up[j][2]][1]);pl+=mul(x,dg(y)).a[0]/((V+6)/7);}}
    for(int d=0;d<7;d++)printf("%.8e ",C[d]/20);printf("%.6f\n",pl/20);N++;}
  else if(mode==2){for(int k=0;k<8;k++){sweep(b,0,0);sweep(b,1,0);sweep(b,1,0);}memcpy(S0,U,sizeof U);static double fb[2][4][LS*LS*LS][2];memset(fb,0,sizeof fb);
    int T[4]={I,(LT-I)%LT,LT/2-I,LT/2+I};for(int r=0;r<2;r++){memcpy(U,S0,sizeof U);for(int k=0;k<burn;k++){sweep(b,0,1);sweep(b,1,1);}
     for(int k=0;k<meas;k++){sweep(b,0,1);sweep(b,1,1);for(int q=0;q<4;q++){smear(T[q],ns);field(T[q],G[0]);for(int j=0;j<LS*LS*LS;j++){fb[r][q][j][0]+=G[0][j][0]/meas;fb[r][q][j][1]+=G[0][j][1]/meas;}}}}
    memcpy(U,S0,sizeof U);double z=0;for(int q=0;q<4;q++)for(int j=0;j<LS*LS*LS;j++)z+=fb[0][q][j][0]*fb[1][q][j][0]+fb[0][q][j][1]*fb[1][q][j][1];printf("%.8e\n",z/(8.*LS*LS*LS));N++;}
  else{for(int k=0;k<8;k++){sweep(b,0,0);sweep(b,1,0);sweep(b,1,0);}memcpy(S0,U,sizeof U);double fb[2][4][2]={{{0}}};int o=id(0,0,0,0);
    for(int r=0;r<2;r++){memcpy(U,S0,sizeof U);for(int k=0;k<burn;k++){sweep(b,0,1);sweep(b,1,1);}
     for(int h=0;h<2;h++)for(int k=0;k<meas;k++){sweep(b,0,1);sweep(b,1,1);for(int sg=0;sg<2;sg++){int t=(sg?(LT-I)%LT:I);smear(t,ns);field(t,G[0]);for(int q=0;q<2;q++)fb[r][2*sg+q][h]+=G[0][o][q]/meas;}}}
    memcpy(U,S0,sizeof U);double z=0,z1=0,z2=0;for(int q=0;q<4;q++){z+=(fb[0][q][0]+fb[0][q][1])*(fb[1][q][0]+fb[1][q][1])/16;z1+=fb[0][q][0]*fb[1][q][0]/4;z2+=fb[0][q][1]*fb[1][q][1]/4;}printf("%.8e %.8e %.8e\n",z,z1,z2);N++;}
  fflush(stdout);}
 return 0;}
