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
static int Lc; static signed char *sg; // sg[X*4+mu] coarse center sign
static int isP1(int s,int mu){ int x[4]; coords(s,x); for(int m=0;m<4;m++) if(x[m]&1) return 0; return 1; }
static int isPv(int s,int mu){ int x[4]; coords(s,x); for(int m=0;m<4;m++){ if(m==mu){ if(!(x[m]&1)) return 0; } else if(x[m]&1) return 0; } return 1; }
static int cidx(int s){ int x[4]; coords(s,x); return (((x[0]/2)*Lc+x[1]/2)*Lc+x[2]/2)*Lc+x[3]/2; }
static char *kind; // 0 free, 1 path1, 2 pivot
static void setpiv(int s,int mu){ int sp=nb_up[s*4+mu]; LK(U,sp,mu)=qs(qc(LK(U,s,mu)),(double)sg[cidx(s)*4+mu]); }
static void sweep(int hb){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ int k=kind[s*4+mu]; if(k==2) continue;
    q4 S=staple(U,s,mu); if(k==1){ int sp=nb_up[s*4+mu]; q4 S2=staple(U,sp,mu); S=qadd(S, qs(qc(S2),(double)sg[cidx(s)*4+mu])); }
    double kk=qn(S); q4 Vh=qc(qs(S,1.0/kk));
    if(hb){ q4 X=randsu2_hb(beta*kk); LK(U,s,mu)=qm(X,Vh); } else LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh);
    LK(U,s,mu)=qs(LK(U,s,mu),1.0/qn(LK(U,s,mu)));
    if(k==1) setpiv(s,mu); } }
static q4 plq(int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu]; return qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))); }
int main(int argc,char**argv){ // Lc beta qfrac ntherm nmeas nskip seed vseed  (qfrac<0: full flux-pi pattern)
  Lc=atoi(argv[1]); beta=atof(argv[2]); double qf=atof(argv[3]); int hot=1, nth=atoi(argv[4]), nm=atoi(argv[5]), nsk=atoi(argv[6]); rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL;
  int L0=2*Lc; L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build(); U=malloc(sizeof(q4)*4*V); kind=malloc(4*V);
  int Nc=Lc*Lc*Lc*Lc; sg=malloc(4*Nc);
  for(int X=0;X<Nc;X++){ int c[4]; int t=X; c[3]=t%Lc; t/=Lc; c[2]=t%Lc; t/=Lc; c[1]=t%Lc; t/=Lc; c[0]=t;
    if(qf<0){ sg[X*4+0]=1; sg[X*4+1]=(c[0]&1)?-1:1; sg[X*4+2]=((c[0]+c[1])&1)?-1:1; sg[X*4+3]=((c[0]+c[1]+c[2])&1)?-1:1; } }
  if(qf>=0){ uint64_t sv=rs; rs=88172645463325252ULL^((uint64_t)atoll(argv[8])*0x9E3779B97F4A7C15ULL); for(int i=0;i<4*Nc;i++) sg[i]=(rnd()<qf)?-1:1; rs=sv^0x1234567ULL; }
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ kind[s*4+mu]=isP1(s,mu)?1:(isPv(s,mu)?2:0);
    q4 one={1,0,0,0}; if(hot){ double a=2*rnd()-1,b=2*rnd()-1,c=2*rnd()-1,d=2*rnd()-1; q4 r={a,b,c,d}; one=qs(r,1.0/qn(r)); } U[s*4+mu]=one; }
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) if(kind[s*4+mu]==1) setpiv(s,mu);
  // check coarse plaquettes
  { double cp=0; int n=0; for(int s=0;s<V;s++) if(isP1(s,0)){ for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ int a=s,b; q4 P={1,0,0,0};
      int x=s; for(int k=0;k<2;k++){ P=qm(P,LK(U,x,mu)); x=nb_up[x*4+mu]; } for(int k=0;k<2;k++){ P=qm(P,LK(U,x,nu)); x=nb_up[x*4+nu]; }
      for(int k=0;k<2;k++){ x=nb_dn[x*4+mu]; P=qm(P,qc(LK(U,x,mu))); } for(int k=0;k<2;k++){ x=nb_dn[x*4+nu]; P=qm(P,qc(LK(U,x,nu))); } cp+=P.a; n++; (void)a;(void)b; } }
    fprintf(stderr,"coarse 2x2 holonomy (expect -1): %.6f\n",cp/n); }
  q4 *UA=U, *UB=malloc(sizeof(q4)*4*V);
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ double a=2*rnd()-1,b=2*rnd()-1,c=2*rnd()-1,d=2*rnd()-1; q4 r={a,b,c,d}; UB[s*4+mu]=qs(r,1.0/qn(r)); }
  U=UB; for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) if(kind[s*4+mu]==1) setpiv(s,mu); U=UA;
  double fr=0; { long n=0; for(int X=0;X<Nc;X++){ int c[4]; int t=X; c[3]=t%Lc; t/=Lc; c[2]=t%Lc; t/=Lc; c[1]=t%Lc; t/=Lc; c[0]=t;
      for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ int d1[4]={c[0],c[1],c[2],c[3]}; d1[mu]=(d1[mu]+1)%Lc; int d2[4]={c[0],c[1],c[2],c[3]}; d2[nu]=(d2[nu]+1)%Lc;
        int Y1=((d1[0]*Lc+d1[1])*Lc+d1[2])*Lc+d1[3], Y2=((d2[0]*Lc+d2[1])*Lc+d2[2])*Lc+d2[3];
        int p=sg[X*4+mu]*sg[Y1*4+nu]*sg[Y2*4+mu]*sg[X*4+nu]; fr+=(p<0); n++; } } fr/=n; }
  fprintf(stderr,"frustrated coarse plaquette fraction %.4f\n",fr);
  double *na=malloc(sizeof(double)*Nc*6*3), *nb2=malloc(sizeof(double)*Nc*6*3);
  for(int i=0;i<nth;i++){ U=UA; sweep(1); sweep(0); sweep(0); U=UB; sweep(1); sweep(0); sweep(0); }
  for(int m=0;m<nm;m++){ for(int i=0;i<nsk;i++){ U=UA; sweep(1); sweep(0); sweep(0); U=UB; sweep(1); sweep(0); sweep(0); }
    double PP[2];
    for(int r=0;r<2;r++){ U=r?UB:UA; double *nx=r?nb2:na; double P=0;
      for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++) P+=plq(s,mu,nu).a; PP[r]=P/(6.0*V);
      for(int s=0;s<V;s++) if(isP1(s,0)){ int X=cidx(s); int pl=0; for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ q4 p=plq(s,mu,nu);
          double rr=sqrt(p.b*p.b+p.c*p.c+p.d*p.d); double *v=&nx[(X*6+pl)*3]; v[0]=p.b/rr; v[1]=p.c/rr; v[2]=p.d/rr; pl++; } } }
    // replica overlap per plane: q^2 = tr(M M^T)/N^2, M_ab = sum_X nA_a nB_b ; also self (A with A) "spin-glass" q_AA = tr(MAA^2)/N^2
    double qab=0,qaa=0,qbb=0;
    for(int pl=0;pl<6;pl++){ double M[3][3]={{0}},A[3][3]={{0}},B[3][3]={{0}};
      for(int X=0;X<Nc;X++){ double *a=&na[(X*6+pl)*3], *b=&nb2[(X*6+pl)*3]; for(int i2=0;i2<3;i2++) for(int j=0;j<3;j++){ M[i2][j]+=a[i2]*b[j]; A[i2][j]+=a[i2]*a[j]; B[i2][j]+=b[i2]*b[j]; } }
      for(int i2=0;i2<3;i2++) for(int j=0;j<3;j++){ qab+=M[i2][j]*M[i2][j]; } 
      // single-replica order: tr(A^2)-N^2/3... use local-axis "magnetization" invariant: max over staggered patterns not general; report tr(A^2)/N^2
      for(int i2=0;i2<3;i2++) for(int j=0;j<3;j++){ qaa+=A[i2][j]*A[i2][j]; qbb+=B[i2][j]*B[i2][j]; } }
    double N2=(double)Nc*Nc*6; printf("Q %.6f %.6f %.6f %.6f %.6f\n",PP[0],PP[1],qab/N2,qaa/N2,qbb/N2); fflush(stdout); }
  return 0; }
