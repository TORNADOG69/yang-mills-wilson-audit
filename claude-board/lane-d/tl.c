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
// D33: two-level estimator for a localized 4D-bump-smeared q = F10.F20 + F13.F23 (clover). Spatial links on slices t % W == 0 are frozen during
// nsub sub-updates; slab k (times kW+1 .. kW+W-1) carries the bump centred at kW + W/2. Slabs are conditionally independent given the frozen
// slices, so products of slab averages in DIFFERENT slabs are unbiased. Output per outer config: for each slab separation d = 1..nslab/2,
// the translation average over spatial points and slab pairs of Abar_k(x) Abar_{k+d}(x), and the same-slab "contact" mean of A_k(x)^2.
static int W; static char *frz;
static void sweep_m(int hb){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(frz[s*4+mu]) continue; q4 S=staple(U,s,mu); double k=qn(S); q4 Vh=qc(qs(S,1.0/k));
    if(hb){ q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh); } else LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); } }
int main(int argc,char**argv){ // L T beta ntherm nouter nsub Wslab Rlat seed
  L=atoi(argv[1]); T=atoi(argv[2]); beta=atof(argv[3]); int nth=atoi(argv[4]), nout=atoi(argv[5]), nsub=atoi(argv[6]); W=atoi(argv[7]); double R=atof(argv[8]);
  rs^=(uint64_t)atoll(argv[9])*0x9E3779B97F4A7C15ULL;
  dims[0]=T; dims[1]=dims[2]=dims[3]=L; V=T*L*L*L; build(); U=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  frz=malloc(4*V); for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=0;mu<4;mu++) frz[s*4+mu]=(mu>0 && x[0]%W==0); }
  int ns=T/W, L3=L*L*L; int Ri=(int)ceil(R); int no=0; int (*off)[4]=malloc(sizeof(int[4])*20000); double *w=malloc(sizeof(double)*20000); double ws=0;
  for(int a=-Ri;a<=Ri;a++) for(int b=-Ri;b<=Ri;b++) for(int c=-Ri;c<=Ri;c++) for(int d=-Ri;d<=Ri;d++){ double r=sqrt(a*a+b*b+c*c+d*d)/R; if(r>=1) continue;
    if(abs(a)>W/2-1) { fprintf(stderr,"bump does not fit slab\n"); return 1; } off[no][0]=a; off[no][1]=b; off[no][2]=c; off[no][3]=d; w[no]=exp(-1.0/(1-r*r)); ws+=w[no]; no++; }
  for(int k=0;k<no;k++) w[k]/=ws; fprintf(stderr,"offsets %d slabs %d\n",no,ns);
  double *q=malloc(sizeof(double)*V), *A=malloc(sizeof(double)*ns*L3), *Ab=malloc(sizeof(double)*ns*L3), *cont=malloc(sizeof(double)*ns*L3);
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  for(int o=0;o<nout;o++){ for(int i=0;i<4;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    for(int i=0;i<ns*L3;i++){ Ab[i]=0; cont[i]=0; }
    for(int sub=0;sub<nsub;sub++){ sweep_m(1); sweep_m(0); sweep_m(0);
      for(int s=0;s<V;s++){ double F10[3],F20[3],F13[3],F23[3]; clover(U,s,1,0,F10); clover(U,s,2,0,F20); clover(U,s,1,3,F13); clover(U,s,2,3,F23);
        q[s]=F10[0]*F20[0]+F10[1]*F20[1]+F10[2]*F20[2] + F13[0]*F23[0]+F13[1]*F23[1]+F13[2]*F23[2]; }
      for(int k=0;k<ns;k++) for(int xs=0;xs<L3;xs++){ int x[4]; x[0]=k*W+W/2; x[3]=xs%L; x[2]=(xs/L)%L; x[1]=xs/(L*L); double acc=0;
        for(int j=0;j<no;j++){ int y[4]; for(int m=0;m<4;m++) y[m]=((x[m]+off[j][m])%dims[m]+dims[m])%dims[m]; acc+=w[j]*q[idx(y)]; }
        Ab[k*L3+xs]+=acc/nsub; cont[k*L3+xs]+=acc*acc/nsub; } }
    printf("O"); double c0=0; for(int i=0;i<ns*L3;i++) c0+=cont[i]; printf(" %.6e",c0/(ns*L3));
    for(int d=1;d<=ns/2;d++){ double c=0; long n=0; for(int k=0;k<ns;k++){ int k2=(k+d)%ns; if(d==ns-d && k2<k) continue; for(int xs=0;xs<L3;xs++){ c+=Ab[k*L3+xs]*Ab[k2*L3+xs]; n++; } } printf(" %.6e",c/n); }
    printf("\n"); fflush(stdout); }
  return 0; }
