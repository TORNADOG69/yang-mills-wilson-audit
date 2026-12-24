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
static q4 plaq(q4*A,int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qm(qm(LK(A,s,mu),LK(A,sp,nu)), qm(qc(LK(A,sn,mu)),qc(LK(A,s,nu)))); }
static void ape(int n,double al){ memcpy(Us,U,sizeof(q4)*4*V); q4*tmp=malloc(sizeof(q4)*4*V);
  for(int it=0;it<n;it++){ for(int s=0;s<V;s++) for(int mu=1;mu<4;mu++){ // smear spatial links only
      q4 S={0,0,0,0}; for(int nu=1;nu<4;nu++){ if(nu==mu) continue;
        int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
        S=qadd(S, qm(qm(LK(Us,s,nu),LK(Us,sn,mu)),qc(LK(Us,sp,nu))));
        S=qadd(S, qm(qm(qc(LK(Us,sd,nu)),LK(Us,sd,mu)),LK(Us,spd,nu))); }
      q4 W=qadd(qs(LK(Us,s,mu),1-al), qs(S,al/4.0)); tmp[s*4+mu]=qs(W,1.0/qn(W)); }
    for(int s=0;s<V;s++){ tmp[s*4]=LK(Us,s,0); } memcpy(Us,tmp,sizeof(q4)*4*V); }
  free(tmp); }
static void clover(q4*A,int s,int mu,int nu,double*F){ // imaginary part of sum of 4 leaves /4
  int smu=nb_dn[s*4+mu], snu=nb_dn[s*4+nu], smn=nb_dn[smu*4+nu];
  q4 P=plaq(A,s,mu,nu);
  // leaf at s-mu: U_nu(s) Udag_mu(s-mu+nu) Udag_nu(s-mu) U_mu(s-mu)
  int smup=nb_up[smu*4+nu];
  q4 P2=qm(qm(LK(A,s,nu),qc(LK(A,smup,mu))),qm(qc(LK(A,smu,nu)),LK(A,smu,mu)));
  q4 P3=qm(qm(qc(LK(A,smu,mu)),qc(LK(A,smn,nu))),qm(LK(A,smn,mu),LK(A,snu,nu)));
  int snup=nb_up[snu*4+mu];
  q4 P4=qm(qm(qc(LK(A,snu,nu)),LK(A,snu,mu)),qm(LK(A,snup,nu),qc(LK(A,s,mu))));
  q4 C=qadd(qadd(P,P2),qadd(P3,P4)); F[0]=C.b/4; F[1]=C.c/4; F[2]=C.d/4; }
static void shear_t(q4*A,double*Ot){ for(int t=0;t<T;t++) Ot[t]=0;
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); double F10[3],F20[3],F13[3],F23[3];
    clover(A,s,1,0,F10); clover(A,s,2,0,F20); clover(A,s,1,3,F13); clover(A,s,2,3,F23);
    Ot[x[0]] += F10[0]*F20[0]+F10[1]*F20[1]+F10[2]*F20[2] + F13[0]*F23[0]+F13[1]*F23[1]+F13[2]*F23[2]; } }

// D2(ii)/(iii): two-level (Luscher-Weisz) estimator of the registered shear correlator.
// Spatial links on slices t = 0 mod w are frozen during nsub sub-updates; then the Wilson law factorizes by slabs
// (collars = frozen slices), so sub-averages Obar(t) = E[O(t) | collars] (estimated) and cross-slab products are unbiased
// for C(t) (Lane B Prop C0: c_t = 0 for a separating collar pair). Output per outer config:
//  "A" raw Obar(t), "a" smeared Obar(t) (0 on frozen slices); "Q" raw same-slab sub-averaged O(t)O(t+d) for d=0..w-2,
//  "q" smeared same; layout t-major.
static int W; static int frozen(int s,int mu){ int x[4]; coords(s,x); return mu>0 && x[0]%W==0; }
static void sub_hb(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(frozen(s,mu)) continue; q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh); } }
static void sub_or(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(frozen(s,mu)) continue; q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); } }
int main(int argc,char**argv){
  if(argc<12){ fprintf(stderr,"usage: L T beta ntherm nouter nskip seed apeN apeAlpha w nsub\n"); return 1; }
  L=atoi(argv[1]); T=atoi(argv[2]); beta=atof(argv[3]); int nth=atoi(argv[4]), nme=atoi(argv[5]), nsk=atoi(argv[6]);
  rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL; int apeN=atoi(argv[8]); double apeA=atof(argv[9]); W=atoi(argv[10]); int nsub=atoi(argv[11]);
  if(T%W){ fprintf(stderr,"T must be a multiple of w\n"); return 1; }
  dims[0]=T; dims[1]=dims[2]=dims[3]=L; V=T*L*L*L; build();
  U=malloc(sizeof(q4)*4*V); Us=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  int D=W-1; double *Os=malloc(sizeof(double)*T), *Om=malloc(sizeof(double)*T);
  double *A=malloc(sizeof(double)*T), *Am=malloc(sizeof(double)*T), *Q=malloc(sizeof(double)*T*D), *Qm=malloc(sizeof(double)*T*D);
  for(int m=0;m<nme;m++){
    for(int i=0;i<nsk;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    for(int t=0;t<T;t++){ A[t]=Am[t]=0; for(int d=0;d<D;d++) Q[t*D+d]=Qm[t*D+d]=0; }
    for(int k=0;k<nsub;k++){
      sub_hb(); sub_or(); sub_or(); sub_or(); if(k%10==9) renorm();
      shear_t(U,Os); ape(apeN,apeA); shear_t(Us,Om);
      for(int t=0;t<T;t++){ if(t%W==0) continue; A[t]+=Os[t]; Am[t]+=Om[t];
        for(int d=0; d<D && (t+d)%W!=0 && (t%W)+d<W; d++){ Q[t*D+d]+=Os[t]*Os[t+d]; Qm[t*D+d]+=Om[t]*Om[t+d]; } } }
    printf("A"); for(int t=0;t<T;t++) printf(" %.6e",A[t]/nsub); printf("\n");
    printf("a"); for(int t=0;t<T;t++) printf(" %.6e",Am[t]/nsub); printf("\n");
    printf("Q"); for(int i=0;i<T*D;i++) printf(" %.6e",Q[i]/nsub); printf("\n");
    printf("q"); for(int i=0;i<T*D;i++) printf(" %.6e",Qm[i]/nsub); printf("\n"); fflush(stdout); }
  return 0; }
