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
static void ape_cont(int n,double al){ q4*tmp=malloc(sizeof(q4)*4*V);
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

// Glueball 0++ and torelon (spatial Polyakov loop) time correlators on L^3 x T, APE-smeared spatial links.
static q4 Ploop(q4*A,int s,int i){ q4 P={1,0,0,0}; int c=s; for(int k=0;k<L;k++){ P=qm(P,LK(A,c,i)); c=nb_up[c*4+i]; } return P; }
// D4: coarse MK-flowed theory. Plaquette weight rho_M (tabulated log rho on x = Re q_p in [-1,1]); Metropolis link updates.
static double *LR; static int NX=4001;
static inline double lrho(double x){ double u=(x+1)*0.5*(NX-1); if(u<0)u=0; if(u>NX-1.000001)u=NX-1.000001; int i=(int)u; double f=u-i; return LR[i]*(1-f)+LR[i+1]*f; }
static double eps=0.5; static long acc=0, tot=0;
static void staples6(q4*A,int s,int mu,q4*St){ int k=0;
  for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
    int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu], sd=nb_dn[s*4+nu], spd=nb_dn[sp*4+nu];
    St[k++]=qm(qm(LK(A,sp,nu), qc(LK(A,sn,mu))), qc(LK(A,s,nu)));
    St[k++]=qm(qm(qc(LK(A,spd,nu)), qc(LK(A,sd,mu))), LK(A,sd,nu)); } }
static inline double reprod(q4 x,q4 y){ return x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d; }
static void sweep_metro(int hits){ q4 St[6];
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ staples6(U,s,mu,St); q4 u=LK(U,s,mu);
    double old=0; for(int k=0;k<6;k++) old+=lrho(reprod(u,St[k]));
    for(int h=0;h<hits;h++){ double r1=(2*rnd()-1)*eps, r2=(2*rnd()-1)*eps, r3=(2*rnd()-1)*eps;
      double n=sqrt(r1*r1+r2*r2+r3*r3); q4 R={cos(n), n>0?sin(n)*r1/n:0, n>0?sin(n)*r2/n:0, n>0?sin(n)*r3/n:0};
      if(rnd()<0.5){ R.b=-R.b; R.c=-R.c; R.d=-R.d; }
      q4 un=qm(R,u); double nw=0; for(int k=0;k<6;k++) nw+=lrho(reprod(un,St[k]));
      tot++; if(log(rnd()+1e-300) < nw-old){ u=un; old=nw; acc++; } }
    LK(U,s,mu)=u; } }
// D4': two-level 0++ correlator for a general (tabulated) plaquette weight. Spatial links on slices t = 0 mod W frozen in
// sub-updates. Outputs per outer config: "A" smeared spatial-plaquette sum per slice (sub-averaged), "B" raw same,
// "Q"/"q" same-slab conditional covariances (within-sub-sample, unbiased) (smeared / raw) O(t)O(t+d), d = 0..W-2, t-major. Frozen slices print 0.
static int W; static unsigned char *frz;
static void sub_metro(int hits){ q4 St[6];
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ if(frz[s*4+mu]) continue; staples6(U,s,mu,St); q4 u=LK(U,s,mu);
    double old=0; for(int k=0;k<6;k++) old+=lrho(reprod(u,St[k]));
    for(int h=0;h<hits;h++){ double r1=(2*rnd()-1)*eps, r2=(2*rnd()-1)*eps, r3=(2*rnd()-1)*eps;
      double n=sqrt(r1*r1+r2*r2+r3*r3); q4 R={cos(n), n>0?sin(n)*r1/n:0, n>0?sin(n)*r2/n:0, n>0?sin(n)*r3/n:0};
      if(rnd()<0.5){ R.b=-R.b; R.c=-R.c; R.d=-R.d; }
      q4 un=qm(R,u); double nw=0; for(int k=0;k<6;k++) nw+=lrho(reprod(un,St[k]));
      if(log(rnd()+1e-300) < nw-old){ u=un; old=nw; } }
    LK(U,s,mu)=u; } }
int main(int argc,char**argv){
  if(argc<13){ fprintf(stderr,"usage: L T table ntherm nouter nskip seed apeN apeAlpha hits w nsub\n"); return 1; }
  L=atoi(argv[1]); T=atoi(argv[2]); int nth=atoi(argv[4]), nme=atoi(argv[5]), nsk=atoi(argv[6]);
  rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL; int apeN=atoi(argv[8]); double apeA=atof(argv[9]); int hits=atoi(argv[10]);
  W=atoi(argv[11]); int nsub=atoi(argv[12]); if(T%W) return 3;
  LR=malloc(sizeof(double)*NX); FILE*f=fopen(argv[3],"r"); for(int i=0;i<NX;i++) if(fscanf(f,"%lf",&LR[i])!=1) return 2; fclose(f);
  dims[0]=T; dims[1]=dims[2]=dims[3]=L; V=T*L*L*L; build(); frz=calloc(4*V,1);
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=1;mu<4;mu++) frz[s*4+mu]=(x[0]%W==0); }
  U=malloc(sizeof(q4)*4*V); Us=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  for(int i=0;i<nth;i++){ sweep_metro(hits); if(i%10==0) renorm();
    if(i%20==19){ double ar=(double)acc/tot; eps*= (ar>0.5)?1.1:0.9; acc=tot=0; } }
  int D=W-1; double *Gs=malloc(sizeof(double)*T),*Gr=malloc(sizeof(double)*T),*A=malloc(sizeof(double)*T),*B=malloc(sizeof(double)*T);
  const int NO=3; double *H=malloc(sizeof(double)*NO*T*nsub), *Ab=malloc(sizeof(double)*NO*T), *KK=malloc(sizeof(double)*NO*NO*T*D);
  int lev[3]={apeN,apeN,2*apeN}; // cumulative: apeN, 2apeN, 4apeN
  for(int m=0;m<nme;m++){
    for(int i=0;i<nsk;i++) sweep_metro(hits); renorm();
    for(int k=0;k<nsub;k++){ sub_metro(hits); if(k%10==9) renorm();
      for(int o=0;o<NO;o++){ if(o==0) ape(lev[0],apeA); else ape_cont(lev[o],apeA);
        for(int t=0;t<T;t++) Gs[t]=0;
        for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int i=1;i<4;i++) for(int j=i+1;j<4;j++) Gs[x[0]]+=plaq(Us,s,i,j).a; }
        for(int t=0;t<T;t++) H[(o*T+t)*nsub+k]=Gs[t]; } }
    for(int o=0;o<NO;o++) for(int t=0;t<T;t++){ double a=0; for(int k=0;k<nsub;k++) a+=H[(o*T+t)*nsub+k]; Ab[o*T+t]=(t%W==0)?0:a/nsub; }
    for(int o=0;o<NO;o++) for(int p=0;p<NO;p++) for(int t=0;t<T;t++) for(int d=0;d<D;d++){ double c=0;
      if(!(t%W==0 || t+d>=T || (t+d)/W!=t/W || (t+d)%W==0))
        for(int k=0;k<nsub;k++) c+=(H[(o*T+t)*nsub+k]-Ab[o*T+t])*(H[(p*T+t+d)*nsub+k]-Ab[p*T+t+d]);
      KK[((o*NO+p)*T+t)*D+d]=c/(nsub-1); }
    printf("A"); for(int i=0;i<NO*T;i++) printf(" %.10e",Ab[i]); printf("\n");
    printf("K"); for(int i=0;i<NO*NO*T*D;i++) printf(" %.8e",KK[i]); printf("\n"); fflush(stdout); }
  return 0; }
