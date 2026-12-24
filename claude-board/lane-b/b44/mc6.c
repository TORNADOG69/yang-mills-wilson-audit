// 3D SU(2) Wilson, beta*(1/2)tr U_p, periodic 4^3, heat bath (Kennedy-Pendleton) + overrelaxation.
// Measures phi = tr U (Haar-orthonormal fundamental character) on 192 plaquettes and 48 winding lines.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a0,a1,a2,a3;}Q; // U = a0 + i a.sigma
static Q U[64][3]; static double beta;
static unsigned long long s=0x9E3779B97F4A7C15ULL; static double ur(){s^=s<<13;s^=s>>7;s^=s<<17;return (s>>11)*(1.0/9007199254740992.0);}
static Q mul(Q x,Q y){Q r;r.a0=x.a0*y.a0-x.a1*y.a1-x.a2*y.a2-x.a3*y.a3;
 r.a1=x.a0*y.a1+x.a1*y.a0-(x.a2*y.a3-x.a3*y.a2); r.a2=x.a0*y.a2+x.a2*y.a0-(x.a3*y.a1-x.a1*y.a3); r.a3=x.a0*y.a3+x.a3*y.a0-(x.a1*y.a2-x.a2*y.a1);return r;}
static Q dag(Q x){Q r={x.a0,-x.a1,-x.a2,-x.a3};return r;}
static int sh(int v,int mu,int d){int c[3]={v&3,(v>>2)&3,v>>4};c[mu]=(c[mu]+d+4)&3;return c[0]+4*c[1]+16*c[2];}
static Q staple(int v,int mu){Q S={0,0,0,0};for(int nu=0;nu<3;nu++){if(nu==mu)continue;int vm=sh(v,mu,1),vn=sh(v,nu,1),vmn=sh(v,nu,-1),vmmn=sh(vm,nu,-1);
 Q a=mul(mul(U[vm][nu],dag(U[vn][mu])),dag(U[v][nu])); Q b=mul(mul(dag(U[vmmn][nu]),dag(U[vmn][mu])),U[vmn][nu]);
 S.a0+=a.a0+b.a0;S.a1+=a.a1+b.a1;S.a2+=a.a2+b.a2;S.a3+=a.a3+b.a3;}return S;}
static void hb(int v,int mu){Q S=staple(v,mu);double k=sqrt(S.a0*S.a0+S.a1*S.a1+S.a2*S.a2+S.a3*S.a3);Q V={S.a0/k,S.a1/k,S.a2/k,S.a3/k};
 // weight exp(beta/2 tr(U S)) = exp(beta k a0') ; sample a0 with density sqrt(1-a0^2) exp(beta k a0)
 double bk=beta*k,a0;
 for(;;){double r1=ur(),r2=ur(),r3=ur();double x=-(log(1-r1)+cos(2*M_PI*r2)*cos(2*M_PI*r2)*log(1-r3))/bk;double r4=ur(); if(r4*r4<=1-x/2){a0=1-x;if(a0>=-1)break;}}
 double r=sqrt(1-a0*a0),c=2*ur()-1,ph=2*M_PI*ur(),sn=sqrt(1-c*c);Q X={a0,r*sn*cos(ph),r*sn*sin(ph),r*c};
 U[v][mu]=mul(X,dag(V));}
static void orx(int v,int mu){Q S=staple(v,mu);double k=sqrt(S.a0*S.a0+S.a1*S.a1+S.a2*S.a2+S.a3*S.a3);Q V={S.a0/k,S.a1/k,S.a2/k,S.a3/k};
 Q W=dag(V); U[v][mu]=mul(mul(W,dag(U[v][mu])),W);}
int main(int argc,char**argv){beta=atof(argv[1]);long N=atol(argv[2]);s^=atol(argv[3])*0x2545F4914F6CDD1DULL;
 for(int v=0;v<64;v++)for(int m=0;m<3;m++){Q I={1,0,0,0};U[v][m]=I;}
 FILE*f=fopen(argv[4],"wb");
 for(long it=-2000;it<N;it++){for(int sw=0;sw<2;sw++){for(int v=0;v<64;v++)for(int m=0;m<3;m++)hb(v,m);for(int v=0;v<64;v++)for(int m=0;m<3;m++)orx(v,m);}
  if(it<0)continue; float o[624];int k=0;
  for(int v=0;v<64;v++)for(int mu=0;mu<3;mu++)for(int nu=mu+1;nu<3;nu++){Q p=mul(mul(U[v][mu],U[sh(v,mu,1)][nu]),mul(dag(U[sh(v,nu,1)][mu]),dag(U[v][nu])));o[k++]=2*p.a0;}
  for(int mu=0;mu<3;mu++)for(int v=0;v<64;v++){int c[3]={v&3,(v>>2)&3,v>>4};if(c[mu])continue;Q p=U[v][mu];int w=v;for(int t=1;t<4;t++){w=sh(w,mu,1);p=mul(p,U[w][mu]);}o[k++]=2*p.a0;}
  for(int v=0;v<64;v++)for(int mu=0;mu<3;mu++)for(int nu=0;nu<3;nu++){if(nu==mu)continue; // 2 along mu, 1 along nu
   int v1=sh(v,mu,1),v2=sh(v1,mu,1),w=sh(v,nu,1),w1=sh(w,mu,1);
   Q p=mul(mul(mul(U[v][mu],U[v1][mu]),U[v2][nu]),mul(mul(dag(U[w1][mu]),dag(U[w][mu])),dag(U[v][nu])));o[k++]=2*p.a0;}
  fwrite(o,sizeof(float),624,f);}
 fclose(f);}
