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
    for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++) C[s*16+mu*4+nu]=pl(s,mu,nu);
    double th[6]={0.0,0.25,0.5,0.6,0.7,0.8}; long cnt[6]={0}; long nb=0; double pfrac[6]={0};
    for(int s=0;s<V;s++){ int x[4]; coords(s,x); if((x[0]|x[1]|x[2]|x[3])&1) continue; nb++;
      double mn=2; for(int d=0;d<16;d++){ int y=s; for(int m=0;m<4;m++) if(d>>m&1) y=nb_up[y*4+m];
        for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double c=C[y*16+mu*4+nu]; if(c<mn) mn=c; } }
      for(int t=0;t<6;t++) if(mn<th[t]) cnt[t]++; }
    for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double c=C[s*16+mu*4+nu]; for(int t=0;t<6;t++) if(c<th[t]) pfrac[t]+=1.0/(6*V); }
    // conditional: threshold c*=0 and 0.25; block status, neighbours along +-mu (8 blocks)
    { int Lb=L0/2, Nb=Lb*Lb*Lb*Lb; static char *st=0; if(!st) st=malloc(Nb*2);
      for(int s=0;s<V;s++){ int x[4]; coords(s,x); if((x[0]|x[1]|x[2]|x[3])&1) continue; int B=(((x[0]/2)*Lb+x[1]/2)*Lb+x[2]/2)*Lb+x[3]/2;
        double mn=2; for(int d=0;d<16;d++){ int y=s; for(int m=0;m<4;m++) if(d>>m&1) y=nb_up[y*4+m]; for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double c=C[y*16+mu*4+nu]; if(c<mn) mn=c; } }
        st[B*2]=(mn<0); st[B*2+1]=(mn<0.25); }
      for(int t=0;t<2;t++){ long hk[9]={0},nk[9]={0};
        for(int B=0;B<Nb;B++){ int c[4]; int u=B; c[3]=u%Lb; u/=Lb; c[2]=u%Lb; u/=Lb; c[1]=u%Lb; u/=Lb; c[0]=u; int k=0;
          for(int m=0;m<4;m++) for(int sg2=-1;sg2<=1;sg2+=2){ int d[4]={c[0],c[1],c[2],c[3]}; d[m]=(d[m]+sg2+Lb)%Lb; int Bn=((d[0]*Lb+d[1])*Lb+d[2])*Lb+d[3]; k+=st[Bn*2+t]; }
          nk[k]++; hk[k]+=st[B*2+t]; }
        printf("C%d",t); for(int k=0;k<9;k++) printf(" %ld %ld",hk[k],nk[k]); printf(" "); } }
    for(int t=0;t<6;t++) printf("%.5f %.6f ",(double)cnt[t]/nb,pfrac[t]); printf("\n"); fflush(stdout); }
  return 0; }
