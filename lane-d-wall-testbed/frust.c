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

// ---- center-sign frustration of #283 on each temporal layer ----
static double *bb; static int *sg;
static int sidx(int x1,int x2,int x3){ return ((x1%L+L)%L*L+(x2%L+L)%L)*L+(x3%L+L)%L; }
static double U_of(int*sig,int t){ double u=0; for(int s=0;s<L*L*L;s++) for(int i=0;i<3;i++){ int x[3]={s/(L*L),(s/L)%L,s%L}; int y[3]={x[0],x[1],x[2]}; y[i]++;
   double b=bb[s*3+i]; int o=sidx(y[0],y[1],y[2]); if(b*sig[s]*sig[o]<0) u+=fabs(b);} return u; }
static double anneal(int sweeps){ int N=L*L*L; for(int s=0;s<N;s++) sg[s]=1; // start at actual signs (sigma=+1)
  double Tm=2.0; for(int it=0;it<sweeps;it++){ double Tt=Tm*pow(0.002/Tm,(double)it/(sweeps-1));
    for(int s=0;s<N;s++){ int x[3]={s/(L*L),(s/L)%L,s%L}; double h=0;
      for(int i=0;i<3;i++){ int y[3]={x[0],x[1],x[2]}; y[i]++; h+=bb[s*3+i]*sg[sidx(y[0],y[1],y[2])];
        int z[3]={x[0],x[1],x[2]}; z[i]--; int zs=sidx(z[0],z[1],z[2]); h+=bb[zs*3+i]*sg[zs]; }
      // energy contribution E = -sum b s s' ; flip if favorable (Metropolis)
      double dE=2*sg[s]*h; if(dE<0 || rnd()<exp(-dE/Tt)) sg[s]=-sg[s]; } }
  return U_of(sg,0); }

static int *par; static int fnd(int a){ while(par[a]!=a){ par[a]=par[par[a]]; a=par[a]; } return a; }
static void uni(int a,int b){ a=fnd(a); b=fnd(b); if(a!=b) par[a]=b; }
// face id: s*3 + k, k=0:(0,1) 1:(0,2) 2:(1,2) plane in spatial coords; cube at s contains faces:
// (s,k) for all k, and (s+e_{normal(k)}, k)
static int normal_of(int k){ return k==0?2:(k==1?1:0); }
static void cluster_stats(char*bad,double*nbad,double*sumC2,double*maxC,double*conefill,double*npair){
  int N=L*L*L; for(int f=0;f<3*N;f++) par[f]=f;
  for(int s=0;s<N;s++){ int x[3]={s/(L*L),(s/L)%L,s%L}; int fl[6]; int n=0;
    for(int k=0;k<3;k++){ fl[n++]=s*3+k; int y[3]={x[0],x[1],x[2]}; y[normal_of(k)]++; fl[n++]=sidx(y[0],y[1],y[2])*3+k; }
    int first=-1; int cnt=0; for(int i=0;i<6;i++) if(bad[fl[i]]){ cnt++; if(first<0) first=fl[i]; else uni(first,fl[i]); }
    *npair += cnt*(cnt-1)/2; }
  int *sz=calloc(3*N,sizeof(int)); int *mn[3],*mx[3]; for(int c=0;c<3;c++){ mn[c]=malloc(sizeof(int)*3*N); mx[c]=malloc(sizeof(int)*3*N); for(int f=0;f<3*N;f++){mn[c][f]=1<<29; mx[c][f]=-(1<<29);} }
  for(int f=0;f<3*N;f++) if(bad[f]){ int r=fnd(f); sz[r]++; int s=f/3; int x[3]={s/(L*L),(s/L)%L,s%L}; for(int c=0;c<3;c++){ if(x[c]<mn[c][r]) mn[c][r]=x[c]; if(x[c]>mx[c][r]) mx[c][r]=x[c]; } }
  for(int f=0;f<3*N;f++) if(sz[f]){ *nbad+=sz[f]; *sumC2+=(double)sz[f]*sz[f]; if(sz[f]>*maxC) *maxC=sz[f];
      int d=0; for(int c=0;c<3;c++){ int w=mx[c][f]-mn[c][f]; if(w>d) d=w; } *conefill += 2.0*sz[f]*(d+1); }
  free(sz); for(int c=0;c<3;c++){ free(mn[c]); free(mx[c]); } }

static int *gp, *gpar_sgn; // union-find with parity
static int gf(int a,int*pp){ int p=0; while(gp[a]!=a){ p^=gpar_sgn[a]; a=gp[a]; } *pp=p; return a; }
static int cmpb(const void*A,const void*B){ double a=fabs(bb[*(int*)A]), b=fabs(bb[*(int*)B]); return a<b?1:(a>b?-1:0); }
// greedy: process bonds by decreasing |b|; bond wants sigma_x sigma_y = sgn b; conflicting bonds are left unsatisfied
static void greedy(double eta,double*Ug,double*Ustrong,double*weakmass){ int N=L*L*L; static int*ord=0; if(!ord) ord=malloc(sizeof(int)*3*N);
  for(int i=0;i<3*N;i++) ord[i]=i; qsort(ord,3*N,sizeof(int),cmpb); for(int v=0;v<N;v++){ gp[v]=v; gpar_sgn[v]=0; }
  for(int k=0;k<3*N;k++){ int e=ord[k]; int s=e/3,i=e%3; int x[3]={s/(L*L),(s/L)%L,s%L}; x[i]++; int o=sidx(x[0],x[1],x[2]);
    double b=bb[e]; int want=(b<0); int ps,po; int rs_=gf(s,&ps), ro=gf(o,&po);
    if(fabs(b)<eta) *weakmass+=fabs(b);
    if(rs_==ro){ if((ps^po)!=want){ *Ug+=fabs(b); if(fabs(b)>=eta) *Ustrong+=fabs(b);} }
    else { gp[rs_]=ro; gpar_sgn[rs_]=ps^po^want; } } }
int main(int argc,char**argv){
  if(argc<8){ fprintf(stderr,"usage: L T beta ntherm nmeas nskip seed [annealSweeps]\n"); return 1; }
  L=atoi(argv[1]); T=atoi(argv[2]); beta=atof(argv[3]); int nth=atoi(argv[4]), nme=atoi(argv[5]), nsk=atoi(argv[6]);
  rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL; int asw=argc>8?atoi(argv[8]):400;
  dims[0]=T; dims[1]=dims[2]=dims[3]=L; V=T*L*L*L; build();
  U=malloc(sizeof(q4)*4*V); Us=malloc(sizeof(q4)*4*V); bb=malloc(sizeof(double)*3*L*L*L); sg=malloc(sizeof(int)*L*L*L); par=malloc(sizeof(int)*3*L*L*L); char*badf=malloc(3*L*L*L); gp=malloc(sizeof(int)*L*L*L); gpar_sgn=malloc(sizeof(int)*L*L*L); double etas[4]={0.1,0.2,0.3,0.5};
  for(int i=0;i<4*V;i++){ q4 one={1,0,0,0}; U[i]=one; }
  for(int i=0;i<nth;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); if(i%10==0) renorm(); }
  for(int m=0;m<nme;m++){
    for(int i=0;i<nsk;i++){ sweep_hb(); sweep_or(); sweep_or(); sweep_or(); } renorm();
    double sS[4]={0,0,0,0}, spb=0; double gU=0,gS[4]={0,0,0,0},gW[4]={0,0,0,0}; double cnb=0,cC2=0,cmax=0,ccone=0,cpair=0; double sumbad=0,sumUact=0,sumUmin=0,sum1mt=0,sum1mt2=0,sum1mabs=0,sumsp1mt=0; int nl=0;
    for(int t=0;t<T;t++){ int N=L*L*L; 
      for(int s=0;s<N;s++){ int x4[4]={t,s/(L*L),(s/L)%L,s%L}; int site=idx(x4);
        for(int i=0;i<3;i++){ double tp=plaq(U,site,0,i+1).a; bb[s*3+i]=tp; sum1mt+=1-tp; sum1mt2+=1-tp*tp; sum1mabs+=1-fabs(tp); }
        for(int i=0;i<3;i++) for(int j=i+1;j<3;j++) sumsp1mt+=1-plaq(U,site,i+1,j+1).a; }
      int bad=0; for(int s=0;s<N;s++){ int x[3]={s/(L*L),(s/L)%L,s%L};
        for(int i=0;i<3;i++) for(int j=i+1;j<3;j++){ int xi[3]={x[0],x[1],x[2]}; xi[i]++; int xj[3]={x[0],x[1],x[2]}; xj[j]++;
          double pr=bb[s*3+i]*bb[sidx(xi[0],xi[1],xi[2])*3+j]*bb[sidx(xj[0],xj[1],xj[2])*3+i]*bb[s*3+j]; bad+=(pr<0);
          int k=(i==0&&j==1)?0:((i==0&&j==2)?1:2); badf[s*3+k]=(pr<0); } }
      cluster_stats(badf,&cnb,&cC2,&cmax,&ccone,&cpair); for(int q=0;q<4;q++){ double u=0; greedy(etas[q],&u,&gS[q],&gW[q]); if(q==0) gU+=u; }
      { static double *bsave=0; if(!bsave) bsave=malloc(sizeof(double)*3*L*L*L); memcpy(bsave,bb,sizeof(double)*3*L*L*L);
        for(int q=0;q<4;q++){ for(int e=0;e<3*N;e++) bb[e]=fabs(bsave[e])<etas[q]?0.0:bsave[e]; sS[q]+=anneal(asw); }
        memcpy(bb,bsave,sizeof(double)*3*L*L*L);
        // spatially-bad cubes: either spatial plaquette of the face (slice t or t+1) with Re q < cos(0.5)
        for(int s2=0;s2<N;s2++){ int x4[4]={t,s2/(L*L),(s2/L)%L,s2%L}; int y4[4]={(t+1)%T,x4[1],x4[2],x4[3]};
          for(int i=0;i<3;i++) for(int j=i+1;j<3;j++){ double p1=plaq(U,idx(x4),i+1,j+1).a, p2=plaq(U,idx(y4),i+1,j+1).a; spb+= (p1<cos(0.5)||p2<cos(0.5)); } } }
      sumbad+=bad; for(int s=0;s<N;s++) sg[s]=1; sumUact+=U_of(sg,t); sumUmin+=anneal(asw); nl++; }
    double Ne=3.0*L*L*L*nl, Nf=3.0*L*L*L*nl;
    printf("F %.6f %.6f %.6f %.6f %.6f %.6f %.6f %.4f %.0f %.6f %.6f\n", sumbad/Nf, sumUact/Ne, sumUmin/Ne, sum1mt/Ne, sum1mt2/Ne, sum1mabs/Ne, sumsp1mt/Ne, cnb>0?cC2/cnb:0, cmax, ccone/Ne, cpair/Nf); printf("S"); for(int q=0;q<4;q++) printf(" %.6f",sS[q]/Ne); printf(" %.6f\n", spb/Nf); printf("G %.6f",gU/Ne); for(int q=0;q<4;q++) printf(" %.6f %.6f",gS[q]/Ne,gW[q]/Ne); printf("\n"); fflush(stdout); }
  return 0; }
