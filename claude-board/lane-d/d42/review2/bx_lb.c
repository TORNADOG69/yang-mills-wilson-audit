// D42: one box with FIXED boundary links, SU(2) (or Z2 subgroup) Wilson action beta*sum Re(U_p) (Re = 1/2 tr), d = 2..4.
// Box interior sites {1..n}^d inside a lattice {0..n+1}^d (no wrap). Internal links: both ends interior. Everything else fixed (boundary).
// Output: per boundary link j (that touches an internal plaquette) the linear response of every internal face <Re U_p> to
// U_j -> exp(eps tau_a) U_j (covariance with beta Re(tau_a U_j S_j)), and the profile vs distance; or finite-difference mode.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct { double a,b,c,d; } q4;
static inline q4 qm(q4 x,q4 y){ q4 r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a}; return r; }
static inline q4 qc(q4 x){ q4 r={x.a,-x.b,-x.c,-x.d}; return r; }
static inline q4 qadd(q4 x,q4 y){ q4 r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d}; return r; }
static inline q4 qs(q4 x,double s){ q4 r={x.a*s,x.b*s,x.c*s,x.d*s}; return r; }
static inline double qn(q4 x){ return sqrt(x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d); }
static uint64_t rs=88172645463325252ULL; static inline double rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static double gauss(){ double u=rnd()+1e-300,v=rnd(); return sqrt(-2*log(u))*cos(2*M_PI*v); }
static q4 haar(){ q4 x={gauss(),gauss(),gauss(),gauss()}; return qs(x,1.0/qn(x)); }
static q4 hb(double k){ double a; for(;;){ double u=rnd(); a=(k>1e-8)?1.0+log(u+(1-u)*exp(-2*k))/k:2*u-1; if(rnd()<=sqrt(fmax(0,1-a*a))) break; }
  double r=sqrt(fmax(0,1-a*a)), ct=2*rnd()-1, ph=2*M_PI*rnd(), st=sqrt(1-ct*ct); q4 X={a,r*st*cos(ph),r*st*sin(ph),r*ct}; return X; }
static int d,n,Lt,NS,NL,Z2; static double beta; static q4*U; static char*internal; static int (*pl)[4]; static char (*pd)[4]; static int np; static int *os,*on,(*oc)[2];
static int sid(int*x){ int s=0; for(int m=0;m<d;m++){ if(x[m]<0||x[m]>=Lt) return -1; s=s*Lt+x[m]; } return s; }
static void sco(int s,int*x){ for(int m=d-1;m>=0;m--){ x[m]=s%Lt; s/=Lt; } }
static int inter(int*x){ for(int m=0;m<d;m++) if(x[m]<1||x[m]>n) return 0; return 1; }
static q4 lk(int l,int dg){ return dg?qc(U[l]):U[l]; }
static q4 pcon(int p,int j){ q4 L={1,0,0,0},R={1,0,0,0}; for(int i=0;i<j;i++) L=qm(L,lk(pl[p][i],pd[p][i])); for(int i=j+1;i<4;i++) R=qm(R,lk(pl[p][i],pd[p][i])); q4 M=qm(R,L); return pd[p][j]?qc(M):M; }
static q4 staple(int l){ q4 S={0,0,0,0}; for(int o=os[l];o<os[l]+on[l];o++) S=qadd(S,pcon(oc[o][0],oc[o][1])); return S; } // Re(U_l S) = sum of Re plaquettes containing l
static double rep(int p){ q4 r={1,0,0,0}; for(int i=0;i<4;i++) r=qm(r,lk(pl[p][i],pd[p][i])); return r.a; }
static void sweep(int hbm){ for(int l=0;l<NL;l++){ if(!internal[l]) continue; q4 S=qs(staple(l),beta); double k=qn(S); q4 Vh=qc(qs(S,1.0/k));
    if(Z2){ double e=S.a; double pp=1.0/(1.0+exp(-2*e)); U[l].a=(rnd()<pp)?1:-1; U[l].b=U[l].c=U[l].d=0; continue; }
    if(hbm){ q4 X=hb(k); U[l]=qm(X,Vh);} else U[l]=qm(qm(Vh,qc(U[l])),Vh); } }
int main(int argc,char**argv){ // d n beta bc nth nmeas seed [Z2] [fdlink fdeps]
  d=atoi(argv[1]); n=atoi(argv[2]); beta=atof(argv[3]); char*bc=argv[4]; int nth=atoi(argv[5]), nme=atoi(argv[6]); rs^=(uint64_t)atoll(argv[7])*0x9E3779B97F4A7C15ULL; Z2=(argc>8)?atoi(argv[8]):0;
  int fdl=(argc>9)?atoi(argv[9]):-1; double fde=(argc>10)?atof(argv[10]):0;
  Lt=n+2; NS=1; for(int m=0;m<d;m++) NS*=Lt; NL=NS*d; U=malloc(sizeof(q4)*NL); internal=calloc(NL,1);
  for(int s=0;s<NS;s++){ int x[4]; sco(s,x); for(int mu=0;mu<d;mu++){ int y[4]; memcpy(y,x,16); y[mu]++; int l=s*d+mu; internal[l]=(inter(x)&&sid(y)>=0&&inter(y)); } }
  // boundary configuration on all links
  for(int s=0;s<NS;s++){ int x[4]; sco(s,x); for(int mu=0;mu<d;mu++){ int l=s*d+mu; q4 one={1,0,0,0}; U[l]=one;
    if(!strcmp(bc,"hot")) U[l]=haar();
    if(!strcmp(bc,"center") && mu==0 && x[1]==0) U[l]=qs(one,-1);
    if(!strcmp(bc,"twist") && mu==1){ double th=M_PI/2*x[0]; q4 r={cos(th),0,0,sin(th)}; U[l]=r; }
    if(!strcmp(bc,"axis")){ q4 r=haar(); double al=M_PI/2; double nn=sqrt(r.b*r.b+r.c*r.c+r.d*r.d); q4 v={cos(al),sin(al)*r.b/nn,sin(al)*r.c/nn,sin(al)*r.d/nn}; U[l]=v; }
    if(!strcmp(bc,"hash") && ((((uint64_t)l*2654435761ULL)>>16)&1)) U[l]=qs(one,-1);
    if(!strncmp(bc,"flux",4) || !strncmp(bc,"naflux",6)){ int na=(bc[0]=='n'); double th=atof(bc+(na?6:4)); int ph=0; for(int m=0;m<mu;m++) ph+=x[m];
      if(mu>0){ q4 r={cos(th*ph),0,0,0}; double s_=sin(th*ph); if(na){ if(mu==1) r.b=s_; else if(mu==2) r.c=s_; else r.d=s_; } else r.d=s_; U[l]=r; } }
    if(!strncmp(bc,"vortex",6)){ int c=(n+1)/2; if(mu==2 && x[2]==c && x[3]>c) U[l]=qs(one,-1); }
    if(!strncmp(bc,"vmf",3)){ double kk=atof(bc+3); U[l]=hb(kk); }
    { char *pp=strchr(bc,'+'); if(pp) U[l]=qm(hb(atof(pp+1)),U[l]); }
    if(Z2){ U[l].b=U[l].c=U[l].d=0; U[l].a=(U[l].a>=0)?1:-1; }
    if(internal[l]) U[l]=Z2?one:haar(); } }
  // plaquettes (all with links inside the lattice), keep those with an internal link
  pl=malloc(sizeof(int[4])*NS*6); pd=malloc(4*NS*6); np=0; char *face=malloc(NS*6); int *pc=malloc(sizeof(int)*NS*6*4);
  for(int s=0;s<NS;s++){ int x[4]; sco(s,x); for(int mu=0;mu<d;mu++) for(int nu=mu+1;nu<d;nu++){ int y[4],z[4]; memcpy(y,x,16); memcpy(z,x,16); y[mu]++; z[nu]++; int sp=sid(y), sn=sid(z); if(sp<0||sn<0) continue;
      int a[4]={s*d+mu, sp*d+nu, sn*d+mu, s*d+nu}; int anyi=0, alli=1; for(int i=0;i<4;i++){ if(internal[a[i]]) anyi=1; else alli=0; } if(!anyi) continue;
      for(int i=0;i<4;i++) pl[np][i]=a[i]; pd[np][0]=0; pd[np][1]=0; pd[np][2]=1; pd[np][3]=1; face[np]=alli;
      for(int m=0;m<d;m++) pc[np*4+m]=2*x[m]+(m==mu)+(m==nu); np++; } }
  int *cnt=calloc(NL,sizeof(int)); for(int p=0;p<np;p++) for(int i=0;i<4;i++) cnt[pl[p][i]]++; os=malloc(sizeof(int)*NL); on=calloc(NL,sizeof(int)); int tot=0; for(int l=0;l<NL;l++){ os[l]=tot; tot+=cnt[l]; } oc=malloc(sizeof(int[2])*tot);
  for(int p=0;p<np;p++) for(int i=0;i<4;i++){ int l=pl[p][i]; oc[os[l]+on[l]][0]=p; oc[os[l]+on[l]][1]=i; on[l]++; }
  int nf=0, *fl=malloc(sizeof(int)*np); for(int p=0;p<np;p++) if(face[p]) fl[nf++]=p;
  int nb=0, *bl=malloc(sizeof(int)*NL); for(int l=0;l<NL;l++) if(!internal[l] && on[l]>0) bl[nb++]=l;
  int nint=0; for(int l=0;l<NL;l++) nint+=internal[l];
  fprintf(stderr,"d %d n %d internal links %d boundary links %d faces %d\n",d,n,nint,nb,nf);
  if(fdl>=0){ int j=bl[fdl]; q4 r={cos(fde),sin(fde),0,0}; U[j]=qm(r,U[j]); if(Z2 && fde!=0) U[j]=qs(U[j],-1); } // finite-difference: rotate boundary link j about tau_1 by angle fde (Z2: flip)
  for(int i=0;i<nth;i++){ sweep(1); sweep(0); sweep(0); }
  // face selection: sel=0 all faces; sel=1 central line along axis 0 (doubled coords of axes 1..d-1 within [n, n+2])
  int sel=(argc>11)?atoi(argv[11]):0; int nbat=(argc>12)?atoi(argv[12]):10;
  int nline=0; int (*lines)[16]=malloc(sizeof(int[16])*4*64); int lmu[256]; int ly[256][4];
  if(sel==2){ int c=(n+1)/2; for(int mu=0;mu<d;mu++){ int t[4]; for(int code=0; code<(1<<(d-1)); code++){ int k=0; for(int m=0;m<d;m++){ if(m==mu){ t[m]=0; continue; } t[m]=c+((code>>k)&1); k++; }
      if(n<2) continue; int x[4]; memcpy(x,t,16); for(int st=0; st<=n; st++){ x[mu]=st; lines[nline][st]=sid(x)*d+mu; } lmu[nline]=mu; memcpy(ly[nline],t,16); nline++; } } }
  int ns=0, *fs=malloc(sizeof(int)*nf); for(int i=0;i<nf;i++){ int ok=1; if(sel==1) for(int m=1;m<d;m++){ int c=pc[fl[i]*4+m]; if(c<n||c>n+2) ok=0; } if(ok) fs[ns++]=fl[i]; }
  if(sel==2){ ns=4*nline; printf("F %d",ns); for(int i=0;i<ns;i++){ int L_=i/4; for(int m=0;m<d;m++) printf("%c%d",m?',':' ',m==lmu[L_]?-1:2*ly[L_][m]); } printf("\n"); }
  else { printf("F %d",ns); for(int i=0;i<ns;i++){ for(int m=0;m<d;m++) printf("%c%d",m?',':' ',pc[fs[i]*4+m]); } printf("\n"); }
  printf("J %d",nb); for(int i=0;i<nb;i++){ int s=bl[i]/d, mu=bl[i]%d; int x[4]; sco(s,x); for(int m=0;m<d;m++) printf("%c%d",m?',':' ',2*x[m]+(m==mu)); } printf("\n");
  int K=3*nb; double *Fv=malloc(sizeof(double)*(ns+4*256)), *Dv=malloc(sizeof(double)*K);
  double *sF=calloc(ns,sizeof(double)), *sD=calloc(K,sizeof(double)), *sFD=calloc((size_t)ns*K,sizeof(double)), *sFF=calloc(ns,sizeof(double));
  q4*Usum=calloc(NL,sizeof(q4)); long nacc=0; int per=nme/nbat; printf("B %d %d\n",nbat,per); fflush(stdout);
  for(int b=0;b<nbat;b++){ memset(sF,0,sizeof(double)*ns); memset(sFF,0,sizeof(double)*ns); memset(sD,0,sizeof(double)*K); memset(sFD,0,sizeof(double)*ns*K);
   for(int m=0;m<per;m++){ sweep(1); sweep(0); sweep(0); if(!Z2 && m%20==0) for(int l=0;l<NL;l++) if(internal[l]) U[l]=qs(U[l],1.0/qn(U[l])); for(int l=0;l<NL;l++) if(internal[l]) Usum[l]=qadd(Usum[l],U[l]); nacc++;
    if(sel==2){ for(int L_=0;L_<nline;L_++){ q4 r={1,0,0,0}; for(int st=0;st<=n;st++) r=qm(r,U[lines[L_][st]]); Fv[4*L_]=r.a; Fv[4*L_+1]=r.b; Fv[4*L_+2]=r.c; Fv[4*L_+3]=r.d; } }
    else for(int i=0;i<ns;i++) Fv[i]=rep(fs[i]);
    for(int i=0;i<ns;i++){ sF[i]+=Fv[i]; sFF[i]+=Fv[i]*Fv[i]; }
    for(int i=0;i<nb;i++){ int j=bl[i]; q4 S=staple(j); q4 US=qm(U[j],S); q4 t1={0,1,0,0},t2={0,0,1,0},t3={0,0,0,1};
      Dv[3*i]=beta*qm(t1,US).a; Dv[3*i+1]=beta*qm(t2,US).a; Dv[3*i+2]=beta*qm(t3,US).a; }
    for(int k=0;k<K;k++) sD[k]+=Dv[k];
    for(int i=0;i<ns;i++){ double f=Fv[i]; double *r=sFD+(size_t)i*K; for(int k=0;k<K;k++) r[k]+=f*Dv[k]; } }
   fwrite(sF,sizeof(double),ns,stdout); fwrite(sFF,sizeof(double),ns,stdout); fwrite(sD,sizeof(double),K,stdout); fwrite(sFD,sizeof(double),(size_t)ns*K,stdout); fflush(stdout); }
  
  { // review2: lower bound on link-metric c_B(y) for a perpendicular boundary link y at a flat surface site v (only boundary link at v):
    // rotating y = gauge rotation at v (F2) => c_B(y) >= sum over internal links e at v whose other end is not in V° of |E U_e|
    double best=0, mean=0; int cntv=0;
    for(int i=0;i<nb;i++){ int j=bl[i], s=j/d, mu=j%d; int x[4],y[4]; sco(s,x); memcpy(y,x,16); y[mu]++; int v[4]; int vi;
      if(inter(x)) { memcpy(v,x,16); } else if(sid(y)>=0 && inter(y)) { memcpy(v,y,16); } else continue;
      int nbl=0; for(int m=0;m<d;m++) nbl+=(v[m]==1)+(v[m]==n); if(nbl!=1) continue;
      double tot=0; for(int m=0;m<d;m++) for(int sg=-1;sg<=1;sg+=2){ int w[4]; memcpy(w,v,16); w[m]+=sg; if(!inter(w)) continue;
        int deep=1; for(int k=0;k<d;k++) if(w[k]<2||w[k]>n-1) deep=0; if(deep) continue;   // other end in V°: marginal Haar-invariant, skip
        int l = (sg>0)? sid(v)*d+m : sid(w)*d+m; q4 e=qs(Usum[l],1.0/nacc); tot+=qn(e); }
      vi=sid(v); (void)vi; mean+=tot; cntv++; if(tot>best) best=tot; }
    // noise floor: |E U_e| of a link whose other end is in V° (should be 0)
    double nz=0; int cz=0; for(int l=0;l<NL;l++) if(internal[l]){ int s=l/d,m=l%d,x[4],y[4]; sco(s,x); memcpy(y,x,16); y[m]++; int dx=1,dy=1; for(int k=0;k<d;k++){ if(x[k]<2||x[k]>n-1) dx=0; if(y[k]<2||y[k]>n-1) dy=0; } if(dx||dy){ nz+=qn(qs(Usum[l],1.0/nacc)); cz++; } }
    fprintf(stderr,"LB flat-surface perpendicular links: %d; max sum|E U_e| %.4f mean %.4f ; noise |E U| on links touching V°: %.4f (n=%d)\n",cntv,best,cntv?mean/cntv:0,cz?nz/cz:0,cz);
  }
  return 0; }