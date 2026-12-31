/* E33: SU(2) Wilson in L^3 (periodic) x D (depth), one frozen wall at depth 0, free end at depth D.
   Vertices (x,y,z,w), w=1..D dynamic; tangential links at w>=1 and all depth links (w -> w+1, w=0..D-1) dynamic; tangential links at w=0 frozen: t.
   wall 0: t=+1. wall 1: fully frustrated signs t_x=1, t_y=(-1)^x, t_z=(-1)^(x+y): every wall plaquette is -1.
   wall k>=2: F16's cut (checkerboard signs on t_x) repeated every k-1 lattice units in x; else +1.
   H_{x,m} = n_x U_m(x,1) n_{x+m}^-1 t_m(x): invariant under the interior gauge group, conjugated by the global rotation h of the wall.
   last column: the same as m2 with cells alternating in x (period 4).
   prints per sample: m2 = mean over 24 classes (8 sublattices x 3 directions) of |average over cells of Im H|^2 ; same at the smallest momentum ; mean Re H ; plaquette deep inside.
   usage: wall beta L D wall seed therm meas skip */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a[4];} Q; static int L,D; static Q*U; static uint64_t st;
static inline double rn(){st^=st>>12;st^=st<<25;st^=st>>27;return ((st*2685821657736338717ULL)>>11)*(1.0/9007199254740992.0)+1e-17;}
static inline Q mul(Q x,Q y){Q r;double*a=x.a,*b=y.a;r.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];r.a[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];r.a[2]=a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3];r.a[3]=a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
#define IDX(c) ((((c)[3]*L+(c)[2])*L+(c)[1])*L+(c)[0])
static inline Q*lk(int*c,int m){return U+4*IDX(c)+m;}
static inline void mv(int*c,int m,int s,int*o){for(int i=0;i<4;i++)o[i]=c[i];o[m]+=s;if(m<3)o[m]=(o[m]+L)%L;}
static int ok(int*c,int m){return c[3]>=0&&c[3]<=D&&(m<3||c[3]<D);} 
static Q staple(int*c,int m){Q A={{0,0,0,0}};int e[4],f[4],d[4],g[4];mv(c,m,1,e);for(int n=0;n<4;n++)if(n!=m){
  mv(c,n,1,f);if(f[3]<=D){Q x=mul(mul(*lk(e,n),dg(*lk(f,m))),dg(*lk(c,n)));for(int i=0;i<4;i++)A.a[i]+=x.a[i];}
  mv(c,n,-1,d);if(d[3]>=0){mv(d,m,1,g);Q x=mul(mul(dg(*lk(g,n)),dg(*lk(d,m))),*lk(d,n));for(int i=0;i<4;i++)A.a[i]+=x.a[i];}}return A;}
static void upd(double beta,int*c,int m,int over){Q A=staple(c,m);double k=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]);if(k<1e-12)return;Q W=A;for(int i=0;i<4;i++)W.a[i]/=k;Q*u=lk(c,m);
 if(over){*u=mul(mul(dg(W),dg(*u)),dg(W));return;}
 double al=beta*k,x0;for(;;){double q=cos(2*M_PI*rn());double l=-(log(rn())+q*q*log(rn()))/al;double r=rn();if(r*r<=1-l/2){x0=1-l;break;}}
 double r=sqrt(fmax(0,1-x0*x0)),z=2*rn()-1,s=sqrt(1-z*z),p=2*M_PI*rn();Q X={{x0,r*s*cos(p),r*s*sin(p),r*z}};Q R=mul(X,dg(W));double nn=0;for(int i=0;i<4;i++)nn+=R.a[i]*R.a[i];nn=1/sqrt(nn);for(int i=0;i<4;i++)R.a[i]*=nn;*u=R;}
static void sweep(double b,int over){int c[4];for(int m=0;m<4;m++)for(int p=0;p<2;p++)for(c[3]=0;c[3]<=D;c[3]++){if(m<3?c[3]==0:c[3]==D)continue;for(c[2]=0;c[2]<L;c[2]++)for(c[1]=0;c[1]<L;c[1]++)for(c[0]=0;c[0]<L;c[0]++)if(((c[0]+c[1]+c[2]+c[3])&1)==p)upd(b,c,m,over);}}
int main(int n,char**v){double b=atof(v[1]);L=atoi(v[2]);D=atoi(v[3]);int wl=atoi(v[4]);st=88172645463325252ULL^(atoll(v[5])*0x9E3779B97F4A7C15ULL);int th=atoi(v[6]),ms=atoi(v[7]),sk=atoi(v[8]);U=malloc(sizeof(Q)*4*L*L*L*(D+1));int hot=n>9?atoi(v[9]):0;
 for(int i=0;i<4*L*L*L*(D+1);i++){Q u;double s=0;for(int j=0;j<4;j++){u.a[j]=(hot?0:(j==0))+(hot?1:.2)*(rn()-.5);s+=u.a[j]*u.a[j];}for(int j=0;j<4;j++)u.a[j]/=sqrt(s);U[i]=u;}
 int c[4]={0,0,0,0};for(c[2]=0;c[2]<L;c[2]++)for(c[1]=0;c[1]<L;c[1]++)for(c[0]=0;c[0]<L;c[0]++)for(int m=0;m<3;m++){double s=1;if(wl==1){if(m==1&&c[0]&1)s=-1;if(m==2&&(c[0]+c[1])&1)s=-1;}if(wl>=2){int sp=wl-1;if(m==0&&c[0]%sp==sp-1&&((c[1]+c[2])&1))s=-1;}Q u={{s,0,0,0}};*lk(c,m)=u;}
 double T=b>50?1:0; /* large beta: anneal */
 for(int k=0;k<th;k++){double bb=T?fmin(b,2*pow(b/2,1.5*k/th)):b;sweep(bb,0);sweep(b,1);sweep(b,1);}
 for(int k=0;k<ms;k++){for(int j=0;j<sk;j++){sweep(b,0);sweep(b,1);sweep(b,1);}
  double S[24][3][3]={{{0}}},SP[24][3]={{0}},re=0;c[3]=0;for(c[2]=0;c[2]<L;c[2]++)for(c[1]=0;c[1]<L;c[1]++)for(c[0]=0;c[0]<L;c[0]++)for(int m=0;m<3;m++){int e[4],w[4],x[4];mv(c,m,1,e);mv(c,3,1,w);Q H=mul(mul(*lk(c,3),*lk(w,m)),dg(*lk(e,3)));double t=lk(c,m)->a[0];re+=t*H.a[0];int s=(c[0]&1)+2*(c[1]&1)+4*(c[2]&1)+8*m;double ph=2*M_PI*(c[0]/2)/(L/2);for(int i=0;i<3;i++){double h=t*H.a[i+1];S[s][i][0]+=h;SP[s][i]+=((c[0]/2)&1)?-h:h;S[s][i][1]+=h*cos(ph);S[s][i][2]+=h*sin(ph);}}
  double N=L*L*L/8.,m2=0,mk=0;for(int s=0;s<24;s++)for(int i=0;i<3;i++){m2+=S[s][i][0]*S[s][i][0];mk+=S[s][i][1]*S[s][i][1]+S[s][i][2]*S[s][i][2];}
  double mp=0;for(int s=0;s<24;s++)for(int i=0;i<3;i++)mp+=SP[s][i]*SP[s][i];double pl=0;int np=0;c[3]=D/2+1;if(c[3]>D)c[3]=D;for(c[2]=0;c[2]<L;c[2]++)for(c[1]=0;c[1]<L;c[1]++)for(c[0]=0;c[0]<L;c[0]++){int e[4],f[4];mv(c,0,1,e);mv(c,1,1,f);pl+=mul(mul(*lk(c,0),*lk(e,1)),dg(mul(*lk(c,1),*lk(f,0)))).a[0];np++;}
  printf("%.6e %.6e %.5f %.5f %.6e\n",m2/(24*N*N),mk/(24*N*N),re/(3.*L*L*L),pl/np,mp/(24*N*N));fflush(stdout);}
 return 0;}
