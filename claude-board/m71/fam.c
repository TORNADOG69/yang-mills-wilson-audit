// SU(2) fundamental-adjoint mixed action Metropolis, 4D periodic L^4.
// S = -sum_p [ bF * (1/2) tr U_p + bA * (1/3) tr_adj U_p ],  tr_adj = (tr U)^2 - 1.
// usage: fa L bF bA ntherm nmeas seed  -> prints per sweep: <PF> <PA> and zero-momentum time-slice plaquette sums for correlator.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double a,b,c,d;} q; // a + i(b s1 + c s2 + d s3)
static inline q mul(q x,q y){q r; r.a=x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d; r.b=x.a*y.b+x.b*y.a-x.c*y.d+x.d*y.c; r.c=x.a*y.c+x.c*y.a-x.d*y.b+x.b*y.d; r.d=x.a*y.d+x.d*y.a-x.b*y.c+x.c*y.b; return r;}
static inline q dag(q x){q r={x.a,-x.b,-x.c,-x.d}; return r;}
static inline q add(q x,q y){q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d}; return r;}
int L,V; q *U; 
static unsigned long long s_=88172645463325252ULL; static inline double rnd(){s_^=s_<<13;s_^=s_>>7;s_^=s_<<17;return (s_>>11)*(1.0/9007199254740992.0);}
int nb(int x,int mu,int dir){int c[4],t=x;for(int i=0;i<4;i++){c[i]=t%L;t/=L;} c[mu]=(c[mu]+dir+L)%L; return c[0]+L*(c[1]+L*(c[2]+L*c[3]));}
int *up,*dn;
#define LK(x,m) U[4*(x)+(m)]
q randsu2(double eps){double v[3],n2=0;for(int i=0;i<3;i++){v[i]=2*rnd()-1;n2+=v[i]*v[i];} double n=sqrt(n2); double a=sqrt(1-eps*eps); q r={a,eps*v[0]/n,eps*v[1]/n,eps*v[2]/n}; if(rnd()<0.5){r.b=-r.b;r.c=-r.c;r.d=-r.d;} return r;}

// Z2 monopole density per time slice: spatial 3-cubes (directions 0,1,2 spatial; t = direction 3), sign product of the 6 faces' 1/2 tr
static double plsign(int x,int m,int n){ q p=mul(mul(LK(x,m),LK(up[4*x+m],n)),mul(dag(LK(up[4*x+n],m)),dag(LK(x,n)))); return p.a<0?-1.0:1.0; }
static void monos(double*ts,double*tot){ for(int t=0;t<L;t++) ts[t]=0; *tot=0; long n=0;
 for(int x=0;x<V;x++){ int t=x/(L*L*L);
   double s=plsign(x,0,1)*plsign(up[4*x+2],0,1)*plsign(x,0,2)*plsign(up[4*x+1],0,2)*plsign(x,1,2)*plsign(up[4*x+0],1,2);
   double mm=(s<0)?1.0:0.0; ts[t]+=mm; *tot+=mm; n++; }
 *tot/=n; }
int main(int argc,char**argv){L=atoi(argv[1]);double bF=atof(argv[2]),bA=atof(argv[3]);int nth=atoi(argv[4]),nme=atoi(argv[5]);s_+=atoi(argv[6])*7919ULL;
 V=L*L*L*L; U=malloc(sizeof(q)*4*V); up=malloc(sizeof(int)*4*V); dn=malloc(sizeof(int)*4*V);
 int hot=argc>7?atoi(argv[7]):0; for(int x=0;x<V;x++)for(int m=0;m<4;m++){q one={1,0,0,0}; if(hot){one=randsu2(1.0); double n=sqrt(one.a*one.a+one.b*one.b+one.c*one.c+one.d*one.d); one.a/=n;one.b/=n;one.c/=n;one.d/=n;} LK(x,m)=one;up[4*x+m]=nb(x,m,1);dn[4*x+m]=nb(x,m,-1);}
 double eps=0.6; long acc=0,tot=0;
 for(int sw=0;sw<nth+nme;sw++){
  for(int x=0;x<V;x++)for(int m=0;m<4;m++){
   // collect 6 staples individually (needed for adjoint term)
   q st[6];int k=0;
   for(int n=0;n<4;n++){ if(n==m)continue;
     int xm=up[4*x+m], xn=up[4*x+n], xdn=dn[4*x+n], xmdn=dn[4*xm+n];
     st[k++]=mul(mul(LK(xm,n),dag(LK(xn,m))),dag(LK(x,n)));            // U_n(x+m) U_m(x+n)^+ U_n(x)^+
     st[k++]=mul(mul(dag(LK(xmdn,n)),dag(LK(xdn,m))),LK(xdn,n));       // U_n(x+m-n)^+ U_m(x-n)^+ U_n(x-n)
   }
   for(int hit=0;hit<4;hit++){
     q old=LK(x,m); q nw=mul(randsu2(eps),old);
     double dS=0;
     for(int j=0;j<6;j++){ double to=2*mul(old,st[j]).a, tn=2*mul(nw,st[j]).a;
       dS += -bF*0.5*(tn-to) - bA/3.0*((tn*tn-1)-(to*to-1)); }
     tot++; if(dS<0||rnd()<exp(-dS)){LK(x,m)=nw;acc++;}
   }
   // reunitarize occasionally
   if((sw&15)==0){q u=LK(x,m);double n=sqrt(u.a*u.a+u.b*u.b+u.c*u.c+u.d*u.d);u.a/=n;u.b/=n;u.c/=n;u.d/=n;LK(x,m)=u;}
  }
  if(sw<nth && (sw%10)==9){double r=(double)acc/tot; if(r<0.45)eps*=0.9; else if(r>0.55){eps*=1.1;if(eps>1)eps=1;} acc=tot=0;}
  if(sw>=nth){
   double PF=0,PA=0; double *ts=calloc(L,sizeof(double)); double *tsa=calloc(L,sizeof(double));
   for(int x=0;x<V;x++){int t=x/(L*L*L);
     for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){
       q p=mul(mul(LK(x,m),LK(up[4*x+m],n)),mul(dag(LK(up[4*x+n],m)),dag(LK(x,n))));
       double tr=2*p.a; PF+=tr/2; PA+=(tr*tr-1)/3; if(m<3&&n<3){ts[t]+=tr/2;tsa[t]+=(tr*tr-1)/3;} }}
   printf("%d %.6f %.6f",sw,PF/(6*V),PA/(6*V)); for(int t=0;t<L;t++)printf(" %.6f",ts[t]); for(int t=0;t<L;t++)printf(" %.6f",tsa[t]); { double mt[64],mo; monos(mt,&mo); printf(" MO %.6f",mo); for(int t=0;t<L;t++) printf(" %.1f",mt[t]); } printf("\n"); fflush(stdout); free(ts);free(tsa);
  }
 }
 return 0;}
