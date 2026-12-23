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
// D11: Swendsen-type b = 2 blocking V_mu(x') = Proj[ U U + w sum_nu (staple-shaped length-4 paths) ], iterated.
// Prints per config, per level k: <1/2 tr U_p> (coarse plaquette), <(1/2 tr U_p)^2>, and the fraction of negative plaquettes.
static q4 proj(q4 x){ return qs(x,1.0/qn(x)); }
static q4* block(q4*A,int Lf,int*Lc_out,double w){ int Lc=Lf/2; int Vf=Lf*Lf*Lf*Lf, Vc=Lc*Lc*Lc*Lc; (void)Vf;
  int sv=L; L=Lf; dims[0]=dims[1]=dims[2]=dims[3]=Lf; free(nb_up); free(nb_dn); V=Vf; build();
  q4*C=malloc(sizeof(q4)*4*Vc);
  for(int c=0;c<Vc;c++){ int y[4],t=c; for(int k=3;k>=0;k--){y[k]=t%Lc;t/=Lc;} int x[4]; for(int k=0;k<4;k++) x[k]=2*y[k];
    int s=((x[0]*Lf+x[1])*Lf+x[2])*Lf+x[3];
    for(int mu=0;mu<4;mu++){ int s1=nb_up[s*4+mu]; q4 S=qm(LK(A,s,mu),LK(A,s1,mu));
      for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
        int a=nb_up[s*4+nu], a1=nb_up[a*4+mu], a2=nb_up[a1*4+mu]; int e=nb_up[s1*4+mu]; (void)e;
        int b=nb_dn[s*4+nu], b1=nb_up[b*4+mu], b2=nb_up[b1*4+mu];
        int end=nb_up[s1*4+mu];
        q4 up=qm(qm(qm(LK(A,s,nu),LK(A,a,mu)),LK(A,a1,mu)),qc(LK(A,end,nu)));
        q4 dn=qm(qm(qm(qc(LK(A,b,nu)),LK(A,b,mu)),LK(A,b1,mu)),LK(A,nb_dn[end*4+nu],nu));
        (void)a2;(void)b2; S=qadd(S,qs(qadd(up,dn),w)); }
      C[c*4+mu]=proj(S); } }
  *Lc_out=Lc; (void)sv; return C; }
static q4 plq(q4*A,int s,int mu,int nu){ int sp=nb_up[s*4+mu], sn=nb_up[s*4+nu];
  return qm(qm(LK(A,s,mu),LK(A,sp,nu)), qm(qc(LK(A,sn,mu)),qc(LK(A,s,nu)))); }
// o: 0 <c>, 1 <c^2>, 2 neg, 3 G1 (same plane, shift 1 perpendicular), 4 G2 (shift 2 perpendicular), 5 G3 (same plane shift 1 in-plane, shares a link), 6 G4 (orthogonal planes sharing link)
static void meas(q4*A,int Ll,double*o){ L=Ll; dims[0]=dims[1]=dims[2]=dims[3]=Ll; V=Ll*Ll*Ll*Ll; free(nb_up); free(nb_dn); build();
  double *P=malloc(sizeof(double)*V*16); for(int k=0;k<7;k++) o[k]=0; long n=0,n1=0,n3=0,n4=0;
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=0;nu<4;nu++) if(mu!=nu) P[s*16+mu*4+nu]=plq(A,s,mu,nu).a;
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){ double c=P[s*16+mu*4+nu]; o[0]+=c; o[1]+=c*c; o[2]+=(c<0); n++;
    for(int r=0;r<4;r++){ if(r==mu||r==nu) continue; int s1=nb_up[s*4+r], s2=nb_up[s1*4+r]; o[3]+=c*P[s1*16+mu*4+nu]; o[4]+=c*P[s2*16+mu*4+nu]; n1++;
      o[6]+=c*P[s*16+mu*4+r]; n4++; }
    int sm=nb_up[s*4+mu]; o[5]+=c*P[sm*16+mu*4+nu]; n3++; }
  o[0]/=n; o[1]/=n; o[2]/=n; o[3]/=n1; o[4]/=n1; o[5]/=n3; o[6]/=n4; free(P); }

// M72 Schwinger-Dyson effective couplings (main): for each link, staples W_p, q=U W_p, c=Re q, v=Im q (grad c = -v up to sign),
// a=(4c^2-1)/3, grad a=(8/3)c grad c, Lap c=-3c, Lap a=(8/3)(1-4c^2). <Lap O_i> = -bF <gradO_i.G_F> - bA <gradO_i.G_A>.
static void sdm(q4*A,int Ll,double*o){ L=Ll; dims[0]=dims[1]=dims[2]=dims[3]=Ll; V=Ll*Ll*Ll*Ll; free(nb_up); free(nb_dn); build();
  for(int k=0;k<6;k++) o[k]=0; long n=0;
  for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ double GF[3]={0,0,0},GA[3]={0,0,0}; double lapF=0,lapA=0; q4 Ul=LK(A,s,mu);
    for(int nu=0;nu<4;nu++){ if(nu==mu) continue; int xm=nb_up[s*4+mu], xn=nb_up[s*4+nu], xdn=nb_dn[s*4+nu], xmdn=nb_dn[xm*4+nu];
      q4 W[2]; W[0]=qm(qm(LK(A,xm,nu),qc(LK(A,xn,mu))),qc(LK(A,s,nu))); W[1]=qm(qm(qc(LK(A,xmdn,nu)),qc(LK(A,xdn,mu))),LK(A,xdn,nu));
      for(int j=0;j<2;j++){ q4 q=qm(Ul,W[j]); double c=q.a, v[3]={q.b,q.c,q.d};
        for(int i=0;i<3;i++){ GF[i]+=v[i]; GA[i]+=(8.0/3.0)*c*v[i]; } lapF+=-3*c; lapA+=(8.0/3.0)*(1-4*c*c); } }
    double ff=0,fa=0,aa=0; for(int i=0;i<3;i++){ ff+=GF[i]*GF[i]; fa+=GF[i]*GA[i]; aa+=GA[i]*GA[i]; }
    o[0]+=lapF; o[1]+=lapA; o[2]+=ff; o[3]+=fa; o[4]+=aa; n++; }
  for(int k=0;k<5;k++) o[k]/=n; }

// M78: per-time-slice (direction 0 = time) Z2 monopole counts in spatial cubes (dirs 1,2,3) and spatial plaquette sums, on lattice A of size Ll
static void moslice(q4*A,int Ll,double*mo,double*pl){ L=Ll; dims[0]=dims[1]=dims[2]=dims[3]=Ll; V=Ll*Ll*Ll*Ll; free(nb_up); free(nb_dn); build();
  for(int t=0;t<Ll;t++){mo[t]=0;pl[t]=0;}
  for(int s=0;s<V;s++){ int x[4]; coords(s,x); int t=x[0];
    double sg=1; int d[3]={1,2,3};
    for(int a=0;a<3;a++) for(int b=a+1;b<3;b++){ int m=d[a],n=d[b]; int c=3-a-b; int r=d[c];
      double p0=plq(A,s,m,n).a, p1=plq(A,nb_up[s*4+r],m,n).a; sg*=(p0<0?-1:1)*(p1<0?-1:1); pl[t]+=p0; }
    if(sg<0) mo[t]+=1; } }
int main(int argc,char**argv){ int L0=atoi(argv[1]); beta=atof(argv[2]); int nth=atoi(argv[3]), nc=atoi(argv[4]), nsk=atoi(argv[5]);
  rs^=(uint64_t)atoll(argv[6])*0x9E3779B97F4A7C15ULL; double w=atof(argv[7]);
  L=L0; T=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; build();
  U=malloc(sizeof(q4)*4*V); for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  for(int c=0;c<nc;c++){ for(int i=0;i<nsk;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    double o[7]; meas(U,L0,o); printf("k0 %d",L0); for(int q=0;q<7;q++) printf(" %.7f",o[q]); { double z[6]; sdm(U,L0,z); printf(" SD"); for(int q=0;q<5;q++) printf(" %.7f",z[q]); }
    q4*A=U; int Ll=L0, k=0; while(Ll>=4){ int Lc; q4*B=block(A,Ll,&Lc,w); if(A!=U) free(A); A=B; Ll=Lc; k++; meas(A,Ll,o); printf(" | k%d %d",k,Ll); for(int q=0;q<7;q++) printf(" %.7f",o[q]); { double z[6]; sdm(A,Ll,z); printf(" SD"); for(int q=0;q<5;q++) printf(" %.7f",z[q]); if(getenv("MOSL") && Ll>=8){ double mo[64],pl[64]; moslice(A,Ll,mo,pl); printf(" MO"); for(int t=0;t<Ll;t++) printf(" %.0f",mo[t]); printf(" PL"); for(int t=0;t<Ll;t++) printf(" %.4f",pl[t]); } } }
    if(A!=U) free(A); printf("\n"); fflush(stdout);
    L=L0; dims[0]=dims[1]=dims[2]=dims[3]=L0; V=L0*L0*L0*L0; free(nb_up); free(nb_dn); build(); }
  return 0; }
