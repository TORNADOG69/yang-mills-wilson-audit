// SU(2) Wilson lattice gauge theory, L^3 x T, heat bath + overrelaxation, quaternion links.
// Action S = beta * sum_p Re q_p  (= (beta/2) sum Re Tr U_p, standard beta).
// Measures: plaquette, negative-plaquette fraction, zero-momentum correlator of the shear operator
// O = F_10.F_20 + F_13.F_23 (clover F, imaginary quaternion part), unsmeared and APE-smeared.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct { double a,b,c,d; } q4;
static int L, T, V; static q4 *U, *Us;
static inline q4 qm(q4 x, q4 y){ q4 r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,
  x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a}; return r; }
static inline q4 qc(q4 x){ q4 r={x.a,-x.b,-x.c,-x.d}; return r; }
static inline q4 qadd(q4 x,q4 y){ q4 r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d}; return r; }
static inline q4 qs(q4 x,double s){ q4 r={x.a*s,x.b*s,x.c*s,x.d*s}; return r; }
static inline double qn(q4 x){ return sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d); }
static uint64_t rs=88172645463325252ULL;
static inline double rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
// site index: x0 = time in [0,T), x1..x3 in [0,L)
static int dims[4];
static inline int idx(int*x){ return ((x[0]*L+x[1])*L+x[2])*L+x[3]; }
static int *nb_up, *nb_dn; // [site*4+mu]
static void coords(int s,int*x){ x[3]=s%L; s/=L; x[2]=s%L; s/=L; x[1]=s%L; s/=L; x[0]=s; }
static void build(){ nb_up=malloc(sizeof(int)*V*4); nb_dn=malloc(sizeof(int)*V*4);
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=0;mu<4;mu++){ int y[4]; memcpy(y,x,sizeof y);
    y[mu]=(x[mu]+1)%dims[mu]; nb_up[s*4+mu]=idx(y); memcpy(y,x,sizeof y); y[mu]=(x[mu]-1+dims[mu])%dims[mu]; nb_dn[s*4+mu]=idx(y);} } }
#define LK(A,s,mu) A[(s)*4+(mu)]
static q4 staple(q4*A,int s,int mu){ q4 S={0,0,0,0};
  for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
    int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
    S=qadd(S, qm(qm(LK(A,sp,nu), qc(LK(A,sn,mu))), qc(LK(A,s,nu))));
    S=qadd(S, qm(qm(qc(LK(A,spd,nu)), qc(LK(A,sd,mu))), LK(A,sd,nu))); }
  return S; } // action term: Re(U * S)
static q4 randsu2_hb(double k){ // sample X with density ~ sqrt(1-a^2) exp(k a) da, uniform direction
  double a;
  for(;;){ double u=rnd(); if(k>1e-8) a=1.0+log(u+(1-u)*exp(-2*k))/k; else a=2*u-1;
           if(rnd()*rnd()<=1.0 && rnd()<=sqrt(fmax(0,1-a*a))) break; }
  double r=sqrt(fmax(0,1-a*a)); double ct=2*rnd()-1, ph=2*M_PI*rnd(), st=sqrt(1-ct*ct);
  q4 X={a, r*st*cos(ph), r*st*sin(ph), r*ct}; return X; }
static double beta;
static void sweep_hb(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); // Re(U S) = <U, Sbar>; Sbar/|S| = Vh
    q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh); } }
static void sweep_or(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); // reflect U about Vh: U' = Vh Ubar Vh
    LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); } }
static void renorm(){ for(int i=0;i<4*V;i++) U[i]=qs(U[i],1.0/qn(U[i])); }
// R7: inputs of the center-resolved (Z2 x SO(3)) vortex-sheet expansion in Wilson ensembles.
// per config: negative-plaquette fraction, Z2-monopole cube fraction (odd # of negative faces), fraction with activity
// e^{-2 beta |c|} > sqrt2-1, mean activity, mean activity on negative plaquettes.
static double pl(int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))).a; }
int main(int argc,char**argv){ int L0=atoi(argv[1]); beta=atof(argv[2]); int nth=atoi(argv[3]), nc=atoi(argv[4]), nsk=atoi(argv[5]); rs^=(uint64_t)atoll(argv[6])*0x9E3779B97F4A7C15ULL;
  L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build(); U=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  double *C=malloc(sizeof(double)*V*16); double tc=sqrt(2.0)-1;
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  for(int c=0;c<nc;c++){ for(int i=0;i<nsk;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    double neg=0,bad=0,act=0,actneg=0; long n=0;
    for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double x=pl(s,mu,nu); C[s*16+mu*4+nu]=x; double a=exp(-2*beta*fabs(x));
      neg+=(x<0); bad+=(a>tc); act+=a; if(x<0) actneg+=a; n++; }
    double mono=0; long nm=0;
    for(int s=0;s<V;s++) for(int a=0;a<4;a++) for(int b=a+1;b<4;b++) for(int d=b+1;d<4;d++){ // 3-cube spanned by a<b<d at s: 6 faces
      int sa=nb_up[s*4+a], sb=nb_up[s*4+b], sd=nb_up[s*4+d]; int cnt=0;
      cnt+=C[s*16+a*4+b]<0; cnt+=C[sd*16+a*4+b]<0; cnt+=C[s*16+a*4+d]<0; cnt+=C[sb*16+a*4+d]<0; cnt+=C[s*16+b*4+d]<0; cnt+=C[sa*16+b*4+d]<0;
      mono+=(cnt%2); nm++; }
    // Griffiths bad set: plaquettes with activity > thr, union-find over link-sharing adjacency
    { static int *par=0; if(!par) par=malloc(sizeof(int)*V*16);
      double thrs[3]={sqrt(2.0)-1,0.3,0.2};
      for(int ti=0;ti<3;ti++){ double thr=thrs[ti];
      for(int k=0;k<V*16;k++) par[k]=-2;
      for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++) if(exp(-2*beta*fabs(C[s*16+mu*4+nu]))>thr) par[s*16+mu*4+nu]=s*16+mu*4+nu;
      #define FND(x) ({int _x=(x); while(par[_x]!=_x){par[_x]=par[par[_x]]; _x=par[_x];} _x;})
      // link (s,mu) belongs to plaquettes (s,mu,nu),(s-nu,mu,nu) for nu!=mu
      for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ int lst[6],nl=0;
        for(int nu=0;nu<4;nu++) if(nu!=mu){ int a=mu<nu?mu:nu, b=mu<nu?nu:mu; int p1=s*16+a*4+b; int sm=nb_dn[s*4+nu]; int p2=sm*16+a*4+b;
          if(par[p1]!=-2) lst[nl++]=p1; if(par[p2]!=-2) lst[nl++]=p2; }
        for(int k=1;k<nl;k++){ int r1=FND(lst[0]), r2=FND(lst[k]); if(r1!=r2) par[r1]=r2; } }
      static int *cnt=0; if(!cnt) cnt=malloc(sizeof(int)*V*16); for(int k=0;k<V*16;k++) cnt[k]=0; int mx=0,nb=0;
      for(int k=0;k<V*16;k++) if(par[k]!=-2){ int r=FND(k); cnt[r]++; if(cnt[r]>mx) mx=cnt[r]; nb++; }
      printf("P%d %.4f %.4f ",ti,nb/(6.0*V),nb?(double)mx/nb:0); }
    }
    printf("%.6f %.6f %.6f %.6f %.6f\n",neg/n,mono/nm,bad/n,act/n,neg>0?actneg/neg:0); fflush(stdout); }
  return 0; }
