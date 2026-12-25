// M147 item 1 sanity (own code, NON-RIGOROUS Monte Carlo). 3D SU(2) Wilson on periodic 3^3,
// weight exp((beta/2) Re tr U_p) (S = beta sum (1 - 1/2 tr U_p)). Heat bath (Creutz) link updates.
// Measures E|A|^2 where A = sum of the 4 staples of a link (as quaternions), i.e. E kappa^2 / beta^2,
// plus <1/2 tr U_p>, <tr> of the planar 1x2 rectangle staple pair and of the nonplanar chair pair.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct { double a[4]; } Q; // a0 + i a.sigma, SU(2) as unit quaternion
static Q mul(Q x,Q y){Q z; z.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 z.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 z.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 z.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0]; return z;}
static Q dag(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static uint64_t st=88172645463325252ULL; static double rnd(void){st^=st<<13;st^=st>>7;st^=st<<17;return (st>>11)*(1.0/9007199254740992.0);}
static Q U[27][3];
static int sh(int v,int a,int d){int c[3]={v%3,(v/3)%3,v/9};c[a]=(c[a]+d+3)%3;return c[0]+3*c[1]+9*c[2];}
// staple for link (v,a) through plane direction b, sign s: returns S such that tr(U S^dag)... we use
// plaquette = U_a(v) U_b(v+a) U_a(v+b)^dag U_b(v)^dag ; staple W = U_b(v+a) U_a(v+b)^dag U_b(v)^dag so plaq = U W.
static Q staple(int v,int a,int b,int s){
  if(s>0) return mul(mul(U[sh(v,a,1)][b],dag(U[sh(v,b,1)][a])),dag(U[v][b]));
  int w=sh(v,b,-1); return mul(mul(dag(U[sh(w,a,1)][b]),dag(U[w][a])),U[w][b]);
}
int main(int argc,char**argv){
  double beta=argc>1?atof(argv[1]):0.785; int nsw=argc>2?atoi(argv[2]):200000, ntherm=2000;
  for(int v=0;v<27;v++)for(int a=0;a<3;a++){U[v][a].a[0]=1;U[v][a].a[1]=U[v][a].a[2]=U[v][a].a[3]=0;}
  double sA2=0,sA2sq=0,sp=0,srect=0,schair=0; long nm=0; int nb=0; double bA[200]; int bs=nsw/100; double acc=0;
  for(int sw=0;sw<ntherm+nsw;sw++){
    for(int v=0;v<27;v++)for(int a=0;a<3;a++){
      Q S[4]; int k=0; for(int b=0;b<3;b++) if(b!=a){ S[k++]=staple(v,a,b,1); S[k++]=staple(v,a,b,-1);}
      Q A={{0,0,0,0}}; for(int i=0;i<4;i++)for(int j=0;j<4;j++)A.a[j]+=S[i].a[j];
      double kk=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]);
      if(sw>=ntherm){ double A2=kk*kk; acc+=A2; sA2+=A2; nm++;
        // pairs: S[0],S[1] same plane (planar 1x2), S[2],S[3] same plane; cross pairs chair
        // tr(S_i S_j^dag) = 2 Re<.>
        double t01=2*(S[0].a[0]*S[1].a[0]+S[0].a[1]*S[1].a[1]+S[0].a[2]*S[1].a[2]+S[0].a[3]*S[1].a[3]);
        double t23=2*(S[2].a[0]*S[3].a[0]+S[2].a[1]*S[3].a[1]+S[2].a[2]*S[3].a[2]+S[2].a[3]*S[3].a[3]);
        srect+=0.5*(t01+t23); double tc=0; for(int i=0;i<2;i++)for(int j=2;j<4;j++) tc+=2*(S[i].a[0]*S[j].a[0]+S[i].a[1]*S[j].a[1]+S[i].a[2]*S[j].a[2]+S[i].a[3]*S[j].a[3]);
        schair+=tc/4; Q P=mul(U[v][a],S[0]); sp+=P.a[0]; }
      // heat bath: new U = X V^dag with V = A/|A|, X ~ sqrt(1-x0^2) exp(beta kk x0)
      double kap=beta*kk, x0;
      if(kap<1e-12){ do{ x0=2*rnd()-1; }while(rnd()*1.0>sqrt(1-x0*x0)); }
      else { do{ double r=rnd(); x0=1+log(r+(1-r)*exp(-2*kap))/kap; }while(rnd()>sqrt(fmax(0,1-x0*x0))); }
      double rr=sqrt(fmax(0,1-x0*x0)), c=2*rnd()-1, ph=2*M_PI*rnd(), sn=sqrt(1-c*c);
      Q X={{x0,rr*sn*cos(ph),rr*sn*sin(ph),rr*c}}; Q V; for(int j=0;j<4;j++)V.a[j]=A.a[j]/kk;
      // plaquette weight (beta/2) tr(U S) summed = (beta/2) tr(U A) = beta kk * a0(U V); want U V = X -> U = X V^dag
      U[v][a]=mul(X,dag(V));
    }
    if(sw>=ntherm && (sw-ntherm+1)%bs==0 && nb<100){ bA[nb++]=acc/(bs*81.0); acc=0; }
  }
  double m=sA2/nm, s2=0; for(int i=0;i<nb;i++) s2+=(bA[i]-m)*(bA[i]-m); double err=sqrt(s2/(nb*(nb-1.0)));
  printf("beta=%.4f sweeps=%d  E kappa^2/beta^2 = %.5f +- %.5f   <1/2 tr U_p> = %.5f  <tr rect1x2> = %.5f  <tr chair> = %.5f  (claimed bound 5.2; sharp form 4+2*.16+4*.19191=5.08764)\n",
    beta,nsw,m,err,sp/nm,srect/nm,schair/nm);
  return 0;
}
