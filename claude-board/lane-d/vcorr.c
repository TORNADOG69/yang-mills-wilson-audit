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
// D15: direct maximal center gauge (maximize sum_l tr_adj R(U_l)), center projection Z_l = sign(Re q_l),
// output fraction of l x l projected Z2 loops equal to -1 (l = 1..Lmax), MCG functional, negative-plaquette fraction.
static void rot(q4 q,double R[3][3]){ double a=q.a,b=q.b,c=q.c,d=q.d;
  R[0][0]=a*a+b*b-c*c-d*d; R[0][1]=2*(b*c-a*d); R[0][2]=2*(b*d+a*c);
  R[1][0]=2*(b*c+a*d); R[1][1]=a*a-b*b+c*c-d*d; R[1][2]=2*(c*d-a*b);
  R[2][0]=2*(b*d-a*c); R[2][1]=2*(c*d+a*b); R[2][2]=a*a-b*b-c*c+d*d; }
static double trRM(q4 q,double M[3][3]){ double R[3][3]; rot(q,R); double s=0; for(int i=0;i<3;i++) for(int j=0;j<3;j++) s+=R[i][j]*M[j][i]; return s; }
static q4 best(double M[3][3]){ // maximize tr(R(q) M): largest eigenvector of 4x4 quadratic form K
  double K[4][4]; q4 e[4]={{1,0,0,0},{0,1,0,0},{0,0,1,0},{0,0,0,1}};
  for(int i=0;i<4;i++) for(int j=0;j<4;j++){ q4 p=qadd(e[i],e[j]), m=qadd(e[i],qs(e[j],-1)); K[i][j]=(trRM(p,M)-trRM(m,M))/4; }
  double sh=0; for(int i=0;i<3;i++) for(int j=0;j<3;j++) sh+=fabs(M[i][j]); sh+=1;
  double v[4]={1,0.1,0.2,0.3};
  for(int it=0;it<60;it++){ double w[4]; for(int i=0;i<4;i++){ w[i]=sh*v[i]; for(int j=0;j<4;j++) w[i]+=K[i][j]*v[j]; }
    double n=sqrt(w[0]*w[0]+w[1]*w[1]+w[2]*w[2]+w[3]*w[3]); for(int i=0;i<4;i++) v[i]=w[i]/n; }
  q4 r={v[0],v[1],v[2],v[3]}; return r; }
static double mcg_sweep(){ double F=0;
  for(int s=0;s<V;s++){ double M[3][3]={{0}}, R[3][3];
    for(int mu=0;mu<4;mu++){ rot(LK(U,s,mu),R); for(int i=0;i<3;i++) for(int j=0;j<3;j++) M[i][j]+=R[i][j];
      rot(LK(U,nb_dn[s*4+mu],mu),R); for(int i=0;i<3;i++) for(int j=0;j<3;j++) M[i][j]+=R[j][i]; }
    q4 g=best(M);
    for(int mu=0;mu<4;mu++){ LK(U,s,mu)=qm(g,LK(U,s,mu)); int sd=nb_dn[s*4+mu]; LK(U,sd,mu)=qm(LK(U,sd,mu),qc(g)); } }
  for(int i=0;i<4*V;i++){ double R[3][3]; rot(U[i],R); F+=(R[0][0]+R[1][1]+R[2][2])/3; } return F/(4*V); }
int main(int argc,char**argv){ int L0=atoi(argv[1]); beta=atof(argv[2]); int nth=atoi(argv[3]), nc=atoi(argv[4]), nsk=atoi(argv[5]); rs^=(uint64_t)atoll(argv[6])*0x9E3779B97F4A7C15ULL; int nmcg=atoi(argv[7]);
  L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build(); U=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  signed char *Z=malloc(4*V);
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  for(int c=0;c<nc;c++){ for(int i=0;i<nsk;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    double neg=0; for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
      q4 P=qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))); neg+=(P.a<0); }
    double F=0; for(int k=0;k<nmcg;k++) F=mcg_sweep(); renorm();
    for(int i=0;i<4*V;i++) Z[i]=(U[i].a>=0)?1:-1;
    { static double *Sc=0,*Sv=0; if(!Sc){Sc=malloc(sizeof(double)*4*L0); Sv=malloc(sizeof(double)*4*L0);} for(int k=0;k<4*L0;k++){Sc[k]=0;Sv[k]=0;}
      for(int s=0;s<V;s++){ int x[4]; coords(s,x); for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
        q4 P=qm(qm(LK(U,s,mu),LK(U,sp,nu)), qm(qc(LK(U,sn,mu)),qc(LK(U,s,nu)))); int z=Z[s*4+mu]*Z[sp*4+nu]*Z[sn*4+mu]*Z[s*4+nu]; double v=(z<0);
        for(int tau=0;tau<4;tau++) if(tau!=mu&&tau!=nu){ Sc[tau*L0+x[tau]]+=P.a; Sv[tau*L0+x[tau]]+=v; } } }
      printf("C %.6f %.6f",F,neg/(6.0*V)); for(int k=0;k<4*L0;k++) printf(" %.4f",Sc[k]); for(int k=0;k<4*L0;k++) printf(" %.1f",Sv[k]); }
    printf("\n"); fflush(stdout); }
  return 0; }
