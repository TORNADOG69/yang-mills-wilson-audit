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
static q4 plaq(q4*A,int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qm(qm(LK(A,s,mu),LK(A,sp,nu)), qm(qc(LK(A,sn,mu)),qc(LK(A,s,nu)))); }
static double beta, kap; static q4 *Vc; static int Lc;   // coarse soft links Vc[(coarse site)*4+mu]
// paths: for coarse link c=(X,mu): 7 paths of fine factors (link id, dagger)
typedef struct { int n; int id[4]; char dg[4]; } path_t;
static path_t *paths; // [c*7+p]
typedef struct { int c,p,j; } occ_t; static occ_t *occ; static int *occ_start, *occ_n;
static int fsite(int*x){ int y[4]; for(int m=0;m<4;m++) y[m]=((x[m]%L)+L)%L; return idx(y); }
static q4 pprod(q4*A,path_t*P,int from,int to){ q4 r={1,0,0,0}; for(int j=from;j<to;j++){ q4 u=A[P->id[j]]; if(P->dg[j]) u=qc(u); r=qm(r,u);} return r; }
static q4 avgA(q4*A,int c){ q4 S={0,0,0,0}; for(int p=0;p<7;p++) S=qadd(S,pprod(A,&paths[c*7+p],0,paths[c*7+p].n)); return qs(S,1.0/7); }
static q4 fstaple(q4*A,int l){ int s=l/4, mu=l%4; q4 S=qs(staple(A,s,mu),beta);
  for(int o=occ_start[l];o<occ_start[l]+occ_n[l];o++){ occ_t*O=&occ[o]; path_t*P=&paths[O->c*7+O->p];
    q4 Lp=pprod(A,P,0,O->j), Rp=pprod(A,P,O->j+1,P->n); q4 M=qm(qm(Rp,qc(Vc[O->c])),Lp); if(P->dg[O->j]) M=qc(M); S=qadd(S,qs(M,kap/7)); }
  return S; }
static double logN(double x){ if(x<1e-8) return 0; double t=x/2, term=t, sum=t; for(int k=1;k<200;k++){ term*=t*t/(k*(k+1.0)); sum+=term; if(term<1e-17*sum) break; } return log(2*sum/x); }
static long nacc=0,ntry=0;
static double ncorr(q4*A,int l){ double r=0; int seen[8],ns=0; for(int o=occ_start[l];o<occ_start[l]+occ_n[l];o++){ int c=occ[o].c,dup=0; for(int i=0;i<ns;i++) if(seen[i]==c) dup=1; if(dup) continue; seen[ns++]=c; r+=logN(kap*qn(avgA(A,c))); } return r; }
static void fsweep(q4*A,int hb){ for(int l=0;l<4*V;l++){ q4 S=fstaple(A,l); double k=qn(S); q4 Vh=qc(qs(S,1.0/k)); q4 old=A[l];
    double n0=ncorr(A,l);
    if(hb){ q4 X=randsu2_hb(k); A[l]=qm(X,Vh);} else A[l]=qm(qm(Vh,qc(A[l])),Vh);
    double n1=ncorr(A,l); ntry++; if(log(rnd())<n0-n1) nacc++; else A[l]=old; } }
static void vsweep(q4*A){ int nc=Lc*Lc*Lc*Lc*4; for(int c=0;c<nc;c++){ q4 Av=avgA(A,c); double k=qn(Av); q4 X=randsu2_hb(kap*k); Vc[c]=qm(X,qs(Av,1.0/k)); } }
static void nrm(q4*A,int n){ for(int i=0;i<n;i++) A[i]=qs(A[i],1.0/qn(A[i])); }
static void slicep(q4*A,double*p){ for(int t=0;t<L;t++) p[t]=0; for(int s=0;s<V;s++){ int x[4]; coords(s,x); double a=0;
    for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++) a+=plaq(A,s,mu,nu).a; p[x[0]]+=a/(6.0*L*L*L); } }
int main(int argc,char**argv){ // L beta kappa ntherm nouter nsub seed
  L=atoi(argv[1]); beta=atof(argv[2]); kap=atof(argv[3]); int nth=atoi(argv[4]), nout=atoi(argv[5]), nsub=atoi(argv[6]); rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL;
  T=L; dims[0]=dims[1]=dims[2]=dims[3]=L; V=L*L*L*L; build(); Lc=L/2; int nc=Lc*Lc*Lc*Lc*4;
  U=malloc(sizeof(q4)*4*V); q4*U1=malloc(sizeof(q4)*4*V),*U2=malloc(sizeof(q4)*4*V); Vc=malloc(sizeof(q4)*nc);
  for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; } for(int c=0;c<nc;c++){ q4 one={1,0,0,0}; Vc[c]=one; }
  paths=malloc(sizeof(path_t)*nc*7); int *cnt=calloc(4*V,sizeof(int));
  for(int c=0;c<nc;c++){ int mu=c%4, cs=c/4; int X[4]; X[3]=cs%Lc; X[2]=(cs/Lc)%Lc; X[1]=(cs/(Lc*Lc))%Lc; X[0]=cs/(Lc*Lc*Lc); int b[4]; for(int m=0;m<4;m++) b[m]=2*X[m];
    int p=0; path_t*P=&paths[c*7+p++]; P->n=2; int y[4]; memcpy(y,b,16); P->id[0]=fsite(y)*4+mu; P->dg[0]=0; y[mu]++; P->id[1]=fsite(y)*4+mu; P->dg[1]=0;
    for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
      P=&paths[c*7+p++]; P->n=4; memcpy(y,b,16); P->id[0]=fsite(y)*4+nu; P->dg[0]=0; y[nu]++; P->id[1]=fsite(y)*4+mu; P->dg[1]=0; y[mu]++; P->id[2]=fsite(y)*4+mu; P->dg[2]=0; y[mu]++; y[nu]--; P->id[3]=fsite(y)*4+nu; P->dg[3]=1;
      P=&paths[c*7+p++]; P->n=4; memcpy(y,b,16); y[nu]--; P->id[0]=fsite(y)*4+nu; P->dg[0]=1; P->id[1]=fsite(y)*4+mu; P->dg[1]=0; y[mu]++; P->id[2]=fsite(y)*4+mu; P->dg[2]=0; y[mu]++; P->id[3]=fsite(y)*4+nu; P->dg[3]=0; } }
  for(int i=0;i<nc*7;i++) for(int j=0;j<paths[i].n;j++) cnt[paths[i].id[j]]++;
  occ_start=malloc(sizeof(int)*4*V); occ_n=calloc(4*V,sizeof(int)); int tot=0; for(int l=0;l<4*V;l++){ occ_start[l]=tot; tot+=cnt[l]; } occ=malloc(sizeof(occ_t)*tot);
  for(int i=0;i<nc*7;i++) for(int j=0;j<paths[i].n;j++){ int l=paths[i].id[j]; occ_t o={i/7,i%7,j}; occ[occ_start[l]+occ_n[l]++]=o; }
  fprintf(stderr,"occ %d (%.2f per link)\n",tot,tot/(4.0*V));
  for(int i=0;i<nth;i++){ fsweep(U,1); fsweep(U,0); fsweep(U,0); vsweep(U); if(i%10==0) nrm(U,4*V); }
  double *p1=malloc(sizeof(double)*L),*p2=malloc(sizeof(double)*L);
  for(int o=0;o<nout;o++){ for(int i=0;i<2;i++){ fsweep(U,1); fsweep(U,0); fsweep(U,0); vsweep(U);} nrm(U,4*V);
    memcpy(U1,U,sizeof(q4)*4*V); memcpy(U2,U,sizeof(q4)*4*V);
    for(int i=0;i<nsub;i++){ fsweep(U1,1); fsweep(U1,0); fsweep(U1,0); } nrm(U1,4*V);
    for(int i=0;i<nsub;i++){ fsweep(U2,1); fsweep(U2,0); fsweep(U2,0); } nrm(U2,4*V);
    slicep(U1,p1); slicep(U2,p2); double m1=0; for(int t=0;t<L;t++) m1+=(p1[t]+p2[t])/(2*L);
    printf("O %.8f",m1); for(int r=0;r<=L/2;r++){ double a11=0,a12=0; for(int t=0;t<L;t++){ int t2=(t+r)%L; a11+=0.5*(p1[t]*p1[t2]+p2[t]*p2[t2]); a12+=0.5*(p1[t]*p2[t2]+p2[t]*p1[t2]); } printf(" %.10e %.10e",a11/L,a12/L); }
    printf("\n"); fflush(stdout); }
  fprintf(stderr,"acc %.4f\n",(double)nacc/ntry); return 0; }
