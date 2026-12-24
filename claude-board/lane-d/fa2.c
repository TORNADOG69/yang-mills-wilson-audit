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
static double beta;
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
static void sweep_hb(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); // Re(U S) = <U, Sbar>; Sbar/|S| = Vh
    q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh); } }
static void sweep_or(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); // reflect U about Vh: U' = Vh Ubar Vh
    LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); } }
static void renorm(){ for(int i=0;i<4*V;i++) U[i]=qs(U[i],1.0/qn(U[i])); }
static double bF,bA;
// mixed action: bF * c_p + bA * (4 c_p^2 - 1)/3, c_p = 1/2 tr U_p ; Metropolis with multi-hit
static double plaqs_with(int s,int mu,q4 u,double*out){ // sum over the 6 plaquettes containing link (s,mu) of action, using link value u
  double S=0; for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
    int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
    double c1=qm(u, qm(qm(LK(U,sp,nu), qc(LK(U,sn,mu))), qc(LK(U,s,nu)))).a;
    double c2=qm(u, qm(qm(qc(LK(U,spd,nu)), qc(LK(U,sd,mu))), LK(U,sd,nu))).a;
    S+=bF*(c1+c2)+bA*(4*c1*c1-1+4*c2*c2-1)/3.0; }
  return S; }
static double eps=0.5; static long acc=0,tot=0;
static void sweep_m(int hits){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ q4 u=LK(U,s,mu); double S0=plaqs_with(s,mu,u,0);
    for(int h=0;h<hits;h++){ double x=eps*(2*rnd()-1), y=eps*(2*rnd()-1), z=eps*(2*rnd()-1); double r=sqrt(x*x+y*y+z*z); 
      q4 g={cos(r), r>0?sin(r)*x/r:0, r>0?sin(r)*y/r:0, r>0?sin(r)*z/r:0}; if(rnd()<0.5) g=qc(g);
      q4 un=qm(g,u); double S1=plaqs_with(s,mu,un,0); tot++;
      if(log(rnd()) < S1-S0){ u=un; S0=S1; acc++; } }
    LK(U,s,mu)=qs(u,1.0/qn(u)); } }
static double plq(int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu]; return qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))).a; }
static double wloop(int s,int mu,int nu,int R,int Tt){ q4 P={1,0,0,0}; int x=s;
  for(int k=0;k<R;k++){ P=qm(P,LK(U,x,mu)); x=nb_up[x*4+mu]; } for(int k=0;k<Tt;k++){ P=qm(P,LK(U,x,nu)); x=nb_up[x*4+nu]; }
  for(int k=0;k<R;k++){ x=nb_dn[x*4+mu]; P=qm(P,qc(LK(U,x,mu))); } for(int k=0;k<Tt;k++){ x=nb_dn[x*4+nu]; P=qm(P,qc(LK(U,x,nu))); } return P.a; }
int main(int argc,char**argv){ // L bF bA start(0 cold 1 hot) ntherm nmeas nskip seed
  int L0=atoi(argv[1]); bF=atof(argv[2]); bA=atof(argv[3]); int hot=atoi(argv[4]), nth=atoi(argv[5]), nm=atoi(argv[6]), nsk=atoi(argv[7]); rs^=(uint64_t)atoll(argv[8])*0x9E3779B97F4A7C15ULL;
  L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build(); U=malloc(sizeof(q4)*4*V);
  for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; if(hot){ double a=2*rnd()-1,b=2*rnd()-1,c=2*rnd()-1,d=2*rnd()-1; q4 r={a,b,c,d}; one=qs(r,1.0/qn(r)); } U[i]=one; }
  for(int i=0;i<nth;i++){ sweep_m(4); if(i%20==19){ double ar=(double)acc/tot; eps*= (ar>0.5)?1.1:0.9; if(eps>3) eps=3; acc=tot=0; } }
  double *sl=malloc(sizeof(double)*4*L0);
  for(int m=0;m<nm;m++){ for(int i=0;i<nsk;i++) sweep_m(4);
    for(int k=0;k<4*L0;k++) sl[k]=0; double P=0,A=0;
    for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double c=plq(s,mu,nu); P+=c; A+=(4*c*c-1)/3;
      for(int t=0;t<4;t++) if(t!=mu&&t!=nu) sl[t*L0+x[t]]+=c; } }
    double W[4][4]={{0}}; static double *s2=0; if(!s2) s2=malloc(sizeof(double)*4*L0); for(int k=0;k<4*L0;k++) s2[k]=0;
    for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=0;mu<4;mu++) for(int nu=0;nu<4;nu++) if(mu!=nu){
      for(int r=1;r<=3;r++) for(int t=r;t<=3;t++) W[r][t]+=wloop(s,mu,nu,r,t);
      if(mu<nu){ double w=wloop(s,mu,nu,2,2); for(int t=0;t<4;t++) if(t!=mu&&t!=nu) s2[t*L0+x[t]]+=w; } } }
    printf("M %.6f %.6f",P/(6.0*V),A/(6.0*V)); for(int r=1;r<=3;r++) for(int t=r;t<=3;t++) printf(" %.6f",W[r][t]/(12.0*V));
    for(int k=0;k<4*L0;k++) printf(" %.3f",sl[k]); for(int k=0;k<4*L0;k++) printf(" %.3f",s2[k]); printf("\n"); fflush(stdout); }
  return 0; }
