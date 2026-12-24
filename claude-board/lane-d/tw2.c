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
static q4 randsu2_hb(double k){ // sample X with density ~ sqrt(1-a^2) exp(k a) da, uniform direction
  double a;
  for(;;){ double u=rnd(); if(k>1e-8) a=1.0+log(u+(1-u)*exp(-2*k))/k; else a=2*u-1;
           if(rnd()*rnd()<=1.0 && rnd()<=sqrt(fmax(0,1-a*a))) break; }
  double r=sqrt(fmax(0,1-a*a)); double ct=2*rnd()-1, ph=2*M_PI*rnd(), st=sqrt(1-ct*ct);
  q4 X={a, r*st*cos(ph), r*st*sin(ph), r*ct}; return X; }
// D7: SU(2) Wilson on L^3 x T with optional spatial 't Hooft twist m = (1,1,1): plaquettes in spatial plane (i,j) with base
// x_i = x_j = L-1 carry z = -1 (for all x_k, t). Heat bath + overrelaxation with z-signed staples, z-signed spatial APE,
// two-level estimator (spatial links on slices t = 0 mod W frozen in sub-updates).
// Operators per slice: 0 A1 = sum of z-plaquettes (smeared), 1 E1 = s12 - s13, 2 E2 = s12 + s13 - 2 s23,
// 3..14 flux: Re tr P_i(x_perp) (smeared links) projected on antiperiodic momenta cos/sin(pi (x+1/2)/L) in both transverse dirs
// (twisted), or on zero momentum for i=0 combo and k = 2pi/L otherwise (untwisted: same weights, used only as a comparison).
static int TW;
static inline int zs(int s,int mu,int nu){ if(!TW||mu==0||nu==0) return 1; int x[4]; coords(s,x); return (x[mu]==L-1&&x[nu]==L-1)?-1:1; }
static q4 staple(q4*A,int s,int mu){ q4 S={0,0,0,0};
  for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
    int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
    S=qadd(S, qs(qm(qm(LK(A,sp,nu), qc(LK(A,sn,mu))), qc(LK(A,s,nu))), zs(s,mu,nu)));
    S=qadd(S, qs(qm(qm(qc(LK(A,spd,nu)), qc(LK(A,sd,mu))), LK(A,sd,nu)), zs(sd,mu,nu))); }
  return S; }
static double beta; static int W; static unsigned char *frz;
static void sweep(int sub){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(sub&&frz[s*4+mu]) continue; q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh); }
  for(int r=0;r<3;r++) for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(sub&&frz[s*4+mu]) continue; q4 S=staple(U,s,mu); double k=qn(S);
    q4 Vh=qc(qs(S,1.0/k)); LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); } }
static void renorm(){ for(int i=0;i<4*V;i++) U[i]=qs(U[i],1.0/qn(U[i])); }
static q4 plaq(q4*A,int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qs(qm(qm(LK(A,s,mu),LK(A,sp,nu)), qm(qc(LK(A,sn,mu)),qc(LK(A,s,nu)))), zs(s,mu,nu)); }
static void ape(int n,double al){ memcpy(Us,U,sizeof(q4)*4*V); q4*tmp=malloc(sizeof(q4)*4*V);
  for(int it=0;it<n;it++){ for(int s=0;s<V;s++) for(int mu=1;mu<4;mu++){
      q4 S={0,0,0,0}; for(int nu=1;nu<4;nu++){ if(nu==mu) continue;
        int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
        // staple paths U_nu(s) U_mu(s+nu) U_nu(s+mu)^+  and  U_nu(s-nu)^+ U_mu(s-nu) U_nu(s-nu+mu); sign = z of the plaquette they close
        S=qadd(S, qs(qm(qm(LK(Us,s,nu),LK(Us,sn,mu)),qc(LK(Us,sp,nu))), zs(s,mu,nu)));
        S=qadd(S, qs(qm(qm(qc(LK(Us,sd,nu)),LK(Us,sd,mu)),LK(Us,spd,nu)), zs(sd,mu,nu))); }
      q4 Wq=qadd(qs(LK(Us,s,mu),1-al), qs(S,al/4.0)); tmp[s*4+mu]=qs(Wq,1.0/qn(Wq)); }
    for(int s=0;s<V;s++){ tmp[s*4]=LK(Us,s,0); } memcpy(Us,tmp,sizeof(q4)*4*V); }
  free(tmp); }
static q4 Ploop(q4*A,int s,int i){ q4 P={1,0,0,0}; int c=s; for(int k=0;k<L;k++){ P=qm(P,LK(A,c,i)); c=nb_up[c*4+i]; } return P; }
#define NOP 16
static void measure(double*O){ // O[op*T+t]
  for(int i=0;i<NOP*T;i++) O[i]=0; double pi=acos(-1.0);
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); int t=x[0];
    double p12=plaq(Us,s,1,2).a, p13=plaq(Us,s,1,3).a, p23=plaq(Us,s,2,3).a;
    O[0*T+t]+=p12+p13+p23; O[1*T+t]+=p12-p13; O[2*T+t]+=p12+p13-2*p23;
    for(int i=1;i<4;i++){ if(x[i]!=0) continue; int j=(i%3)+1, k=((i+1)%3)+1; double pl=Ploop(Us,s,i).a;
      double kk = TW ? pi/L : 2*pi/L; double sh = TW ? 0.5 : 0.0;
      double cj=cos(kk*(x[j]+sh)), sj=sin(kk*(x[j]+sh)), ck=cos(kk*(x[k]+sh)), sk=sin(kk*(x[k]+sh));
      int b=3+(i-1)*4; O[(b+0)*T+t]+=pl*cj*ck; O[(b+1)*T+t]+=pl*cj*sk; O[(b+2)*T+t]+=pl*sj*ck; O[(b+3)*T+t]+=pl*sj*sk; }
    if(x[1]==0&&x[2]==0&&x[3]==0){ q4 h=qm(qm(Ploop(Us,s,1),Ploop(Us,s,2)),Ploop(Us,s,3)); O[15*T+t]+=h.a; } } } // tau = 1/2 tr(h1 h2 h3)
int main(int argc,char**argv){
  if(argc<12){ fprintf(stderr,"usage: L T beta twist ntherm nouter nskip seed apeN w nsub\n"); return 1; }
  L=atoi(argv[1]); T=atoi(argv[2]); beta=atof(argv[3]); TW=atoi(argv[4]); int nth=atoi(argv[5]), nme=atoi(argv[6]), nsk=atoi(argv[7]);
  rs^=(uint64_t)atoll(argv[8])*0x9E3779B97F4A7C15ULL; int apeN=atoi(argv[9]); W=atoi(argv[10]); int nsub=atoi(argv[11]); double al=0.5;
  if(T%W) return 3; dims[0]=T; dims[1]=dims[2]=dims[3]=L; V=T*L*L*L; build(); frz=calloc((size_t)4*V,1);
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=1;mu<4;mu++) frz[s*4+mu]=(x[0]%W==0); }
  U=malloc(sizeof(q4)*4*V); Us=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  for(int i=0;i<nth;i++){ sweep(0); if(i%10==0) renorm(); }
  int D=W-1; double *H=malloc(sizeof(double)*NOP*T*nsub), *O=malloc(sizeof(double)*NOP*T), *Ab=malloc(sizeof(double)*NOP*T), *K=malloc(sizeof(double)*NOP*T*D);
  for(int m=0;m<nme;m++){
    for(int i=0;i<nsk;i++) sweep(0); renorm(); double pls=0;
    for(int k=0;k<nsub;k++){ sweep(1); if(k%10==9) renorm(); ape(apeN,al); measure(O); for(int i=0;i<NOP*T;i++) H[(size_t)i*nsub+k]=O[i]; }
    for(int i=0;i<NOP*T;i++){ double a=0; for(int k=0;k<nsub;k++) a+=H[(size_t)i*nsub+k]; Ab[i]=a/nsub; }
    for(int o=0;o<NOP;o++) for(int t=0;t<T;t++) for(int d=0;d<D;d++){ double c=0;
      if(!(t%W==0 || t+d>=T || (t+d)/W!=t/W || (t+d)%W==0)) for(int k=0;k<nsub;k++) c+=(H[(size_t)(o*T+t)*nsub+k]-Ab[o*T+t])*(H[(size_t)(o*T+t+d)*nsub+k]-Ab[o*T+t+d]);
      K[(o*T+t)*D+d]=c/(nsub-1); }
    for(int o=0;o<NOP;o++) for(int t=0;t<T;t++) if(t%W==0) Ab[o*T+t]=0;
    for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++) pls+=plaq(U,s,mu,nu).a;
    printf("A"); for(int i=0;i<NOP*T;i++) printf(" %.10e",Ab[i]); printf("\n");
    printf("K"); for(int i=0;i<NOP*T*D;i++) printf(" %.8e",K[i]); printf("\n");
    printf("X %.6f\n",pls/(6.0*V)); fflush(stdout); }
  return 0; }
