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
static int grp; // grp 0 = SU(2), 1 = U(1) embedded as a + b i
static void upd_link(int s,int mu){ q4 S=staple(U,s,mu);
  if(grp==0){ double k=qn(S); q4 Vh=qc(qs(S,1.0/k)); q4 X=randsu2_hb(beta*k); LK(U,s,mu)=qm(X,Vh);
              S=staple(U,s,mu); k=qn(S); Vh=qc(qs(S,1.0/k)); LK(U,s,mu)=qm(qm(Vh,qc(LK(U,s,mu))),Vh); }
  else { // U(1): link e^{i th}=(cos,sin,0,0); staple in same plane; Re(U S) = cos th S.a - sin th S.b ; exact heat bath via rejection on angle
    double k=sqrt(S.a*S.a+S.b*S.b), ph=atan2(-S.b,S.a); // Re(U S)=k cos(th - ph)
    double bk=beta*k, x;
    for(;;){ x=(2*rnd()-1)*M_PI; if(log(rnd()) <= bk*(cos(x)-1)) break; }
    double th=x+ph; q4 r={cos(th),sin(th),0,0}; LK(U,s,mu)=r; } }
static void renorm(){ for(int i=0;i<4*V;i++) U[i]=qs(U[i],1.0/qn(U[i])); }
static void sweep_all(){ for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) upd_link(s,mu); }
static double plaq(int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))).a; }
static double fobs(int c){ int sp=nb_up[c*4+0], sn=nb_up[c*4+1]; return qm(qm(LK(U,c,0),LK(U,sp,1)), qm(qc(LK(U,sn,0)),qc(LK(U,c,1)))).b; }
int main(int argc,char**argv){ // L grp beta nouter nskip nin_therm nin_meas dmax seed
  int L0=atoi(argv[1]); grp=atoi(argv[2]); beta=atof(argv[3]); int nout=atoi(argv[4]), nsk=atoi(argv[5]), nth=atoi(argv[6]), nm=atoi(argv[7]), dmax=atoi(argv[8]);
  rs^=(uint64_t)atoll(argv[9])*0x9E3779B97F4A7C15ULL;
  L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build(); U=malloc(sizeof(q4)*4*V); q4 *B=malloc(sizeof(q4)*4*V);
  for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  int cx[4]={L0/2,L0/2,L0/2,L0/2}; int c=idx(cx);
  for(int i=0;i<300;i++){ sweep_all(); if(i%10==0) renorm(); }
  // free-link lists per d
  int **fl=malloc(sizeof(int*)*(dmax+1)); int *nf=calloc(dmax+1,sizeof(int));
  for(int d=1;d<=dmax;d++){ fl[d]=malloc(sizeof(int)*4*V);
    for(int s=0;s<V;s++){ int x[4]; coords(s,x); int in=1; for(int m=0;m<4;m++) if(abs(x[m]-cx[m])>d) in=0; if(!in) continue;
      for(int mu=0;mu<4;mu++){ int y[4]; memcpy(y,x,sizeof y); y[mu]++; if(abs(y[mu]-cx[mu])>d) continue; fl[d][nf[d]++]=s*4+mu; } } }
  for(int o=0;o<nout;o++){ for(int i=0;i<nsk;i++) sweep_all(); renorm(); memcpy(B,U,sizeof(q4)*4*V);
    printf("O %.6f",fobs(c));
    for(int d=1;d<=dmax;d++){ double m[2];
      for(int r=0;r<2;r++){ memcpy(U,B,sizeof(q4)*4*V); double acc=0;
        for(int i=0;i<nth+nm;i++){ for(int k=0;k<nf[d];k++){ int l=fl[d][k]; upd_link(l/4,l%4); } if(i>=nth) acc+=fobs(c); }
        m[r]=acc/nm; }
      printf(" %.7f %.7f",m[0],m[1]); }
    printf("\n"); fflush(stdout); memcpy(U,B,sizeof(q4)*4*V); }
  return 0; }
