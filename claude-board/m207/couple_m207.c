// M207: M189's copy of Lane B B80 couple.c (credit Lane B) plus a GAUGE-ORBIT coupling: before each coupled sweep, V is gauge-rotated at
// vertices whose links are all interior (depth>=1) to maximise sum Re tr(U_l^dag V_l) (relative Landau alignment, NALIGN passes).
// Valid coupling for gauge-invariant marginals: interior gauge rotations preserve the conditional law with frozen exterior.
// B80: synchronous (quantile) coupling of two SU(2) Wilson heat-bath chains inside a block, exteriors frozen.
// Usage: couple LL beta ell mode therm burn meas seed
// mode 1: V's exterior = an independent thermalized configuration (full exterior change)
// mode 2: V's exterior = U's exterior, except ONE outward boundary link at the centre of a face set to -U (antipodal)
// Output: per depth r (min over the plaquette's 4 sites of the distance to the block faces), mean |P_U - P_V| (coupled, upper bound
// on W1 of the plaquette law in metric |dP|), mean P_U, mean P_V, and the independent baseline E|P - P'| (two independent samples).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define D 4
typedef struct {double a[4];} Q;
static int LL,NS; static double beta;
static Q *U,*V,*W2;
static unsigned long long rs;
static double ran(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static Q mul(Q x,Q y){Q r; r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0]; return r;}
static Q dag(Q x){Q r={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return r;}
static void coords(int s,int*c){for(int i=0;i<D;i++){c[i]=s%LL;s/=LL;}}
static int site(int*c){int s=0;for(int i=D-1;i>=0;i--) s=s*LL+((c[i]%LL)+LL)%LL; return s;}
static int sh(int s,int mu,int d){int c[D]; coords(s,c); c[mu]+=d; return site(c);}
#define LK(X,s,mu) X[(s)*D+(mu)]
static Q staple(Q*X,int s,int mu){ Q W={{0,0,0,0}};
  for(int nu=0;nu<D;nu++){ if(nu==mu) continue;
    Q f=mul(mul(LK(X,sh(s,mu,1),nu),dag(LK(X,sh(s,nu,1),mu))),dag(LK(X,s,nu)));
    int sb=sh(s,nu,-1);
    Q g=mul(mul(dag(LK(X,sh(sb,mu,1),nu)),dag(LK(X,sb,mu))),LK(X,sb,nu));
    for(int i=0;i<4;i++) W.a[i]+=0.5*beta*(f.a[i]+g.a[i]); }
  return W; }
// quantile sampler of x0 with density ~ sqrt(1-x^2) e^{a x} on [-1,1], via tabulated CDF in s = 1-x (grid 600, geometric-ish)
#define NG 600
#define NA 1501
#define NU 1025
static double AMAX=30.0; static float QT[NA][NU];
static void build_table(void){ static double sg[NG+1],cdf[NG+1];
  for(int i=0;i<=NG;i++){ double t=(double)i/NG; sg[i]=2.0*t*t; }
  for(int ia=0;ia<NA;ia++){ double a=AMAX*ia/(NA-1); cdf[0]=0; double prev=0;
    for(int i=1;i<=NG;i++){ double s=sg[i]; double fx=sqrt(fmax(s*(2-s),0))*exp(-a*s);
      double sm=0.5*(sg[i]+sg[i-1]); double fm=sqrt(fmax(sm*(2-sm),0))*exp(-a*sm);
      cdf[i]=cdf[i-1]+(sg[i]-sg[i-1])*(prev+4*fm+fx)/6; prev=fx; }
    int lo=0; for(int iu=0;iu<NU;iu++){ double tgt=(double)iu/(NU-1)*cdf[NG]; while(lo<NG-1&&cdf[lo+1]<tgt) lo++;
      int hi=lo+1; double fr=(tgt-cdf[lo])/(cdf[hi]-cdf[lo]+1e-300); if(fr<0)fr=0; if(fr>1)fr=1;
      QT[ia][iu]=(float)(1-(sg[lo]+fr*(sg[hi]-sg[lo]))); } } }
static double quant(double a,double u){ if(a>AMAX) a=AMAX; double fa=a/AMAX*(NA-1); int ia=(int)fa; if(ia>NA-2) ia=NA-2; double ta=fa-ia;
  double fu=u*(NU-1); int iu=(int)fu; if(iu>NU-2) iu=NU-2; double tu=fu-iu;
  double q0=QT[ia][iu]*(1-tu)+QT[ia][iu+1]*tu, q1=QT[ia+1][iu]*(1-tu)+QT[ia+1][iu+1]*tu; return q0*(1-ta)+q1*ta; }
static void hb(Q*X,int s,int mu,double u,double*dir){
  Q Wt=staple(X,s,mu); Q v=dag(Wt); double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]);
  double x0=quant(2*k,u); double sx=sqrt(fmax(1-x0*x0,0));
  Q w={{x0,sx*dir[0],sx*dir[1],sx*dir[2]}}; Q vh; for(int i=0;i<4;i++) vh.a[i]=v.a[i]/(k+1e-300);
  LK(X,s,mu)=mul(w,vh); }
static void rdir(double*d){ double n; do{n=0;for(int i=0;i<3;i++){d[i]=2*ran()-1;n+=d[i]*d[i];}}while(n>1||n<1e-12); n=sqrt(n); for(int i=0;i<3;i++) d[i]/=n; }
static int c0,ell; // block sites with coords in [c0, c0+ell] each direction
static int inB(int s){int c[D];coords(s,c);for(int i=0;i<D;i++) if(c[i]<c0||c[i]>c0+ell) return 0; return 1;}
static int depth(int s){int c[D];coords(s,c);int d=1<<20;for(int i=0;i<D;i++){int a=c[i]-c0,b=c0+ell-c[i]; if(a<d)d=a; if(b<d)d=b;} return d;}
static int interior_link(int s,int mu){ return inB(s)&&inB(sh(s,mu,1)); }

static int NALIGN=4;
static void align(Q*X,Q*Y){ // rotate Y towards X at interior vertices
  for(int it=0;it<NALIGN;it++) for(int s=0;s<NS;s++){ if(!inB(s)||depth(s)<1) continue;
    Q M={{0,0,0,0}};
    for(int mu=0;mu<D;mu++){ Q a=mul(LK(Y,s,mu),dag(LK(X,s,mu))); int sb=sh(s,mu,-1); Q b=mul(dag(LK(Y,sb,mu)),LK(X,sb,mu));
      for(int i=0;i<4;i++) M.a[i]+=a.a[i]+b.a[i]; }
    double n=sqrt(M.a[0]*M.a[0]+M.a[1]*M.a[1]+M.a[2]*M.a[2]+M.a[3]*M.a[3]); if(n<1e-12) continue;
    Q g=dag(M); for(int i=0;i<4;i++) g.a[i]/=n;
    for(int mu=0;mu<D;mu++){ LK(Y,s,mu)=mul(g,LK(Y,s,mu)); int sb=sh(s,mu,-1); LK(Y,sb,mu)=mul(LK(Y,sb,mu),dag(g)); } } }
static void sweep_all(Q*X){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++){ double d[3]; rdir(d); hb(X,s,mu,ran(),d);} }
static int ALIGNON=1;
static void sweep_block_coupled(Q*X,Q*Y){ if(ALIGNON) align(X,Y); for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(interior_link(s,mu)){
   double d[3]; rdir(d); double u=ran(); hb(X,s,mu,u,d); hb(Y,s,mu,u,d);} }
static void sweep_block(Q*X){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(interior_link(s,mu)){ double d[3]; rdir(d); hb(X,s,mu,ran(),d);} }
static double plaq(Q*X,int s,int mu,int nu){ Q p=mul(mul(LK(X,s,mu),LK(X,sh(s,mu,1),nu)),mul(dag(LK(X,sh(s,nu,1),mu)),dag(LK(X,s,nu)))); return p.a[0]; }
int main(int argc,char**argv){
  build_table();
  LL=atoi(argv[1]); beta=atof(argv[2]); ell=atoi(argv[3]); int mode=atoi(argv[4]); if(argc>9) ALIGNON=atoi(argv[9]); int th=atoi(argv[5]),burn=atoi(argv[6]),meas=atoi(argv[7]);
  rs=88172645463325252ULL^(unsigned long long)atoll(argv[8])*2654435761ULL; for(int i=0;i<100;i++) ran();
  NS=1; for(int i=0;i<D;i++) NS*=LL; c0=(LL-ell)/2;
  U=calloc(NS*D,sizeof(Q)); V=calloc(NS*D,sizeof(Q)); W2=calloc(NS*D,sizeof(Q));
  for(int i=0;i<NS*D;i++){U[i].a[0]=1;}
  for(int t=0;t<th;t++) sweep_all(U);
  memcpy(V,U,sizeof(Q)*NS*D);
  if(mode==1){ for(int t=0;t<th;t++) sweep_all(V); }
  // restore V's interior links to U's (only exterior differs)
  for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(interior_link(s,mu)) LK(V,s,mu)=LK(U,s,mu);
  if(mode==2){ int c[D]; for(int i=0;i<D;i++) c[i]=c0+ell/2; c[1]=c0; int s=site(c); int sb=sh(s,1,-1); // link (sb -> s) in direction 1, outward from face x1=c0
     for(int i=0;i<4;i++) LK(V,sb,1).a[i]=-LK(U,sb,1).a[i]; }
  memcpy(W2,U,sizeof(Q)*NS*D); // independent copy with U's exterior, for the baseline
  for(int t=0;t<burn;t++){ sweep_block_coupled(U,V); sweep_block(W2); }
  int maxd=ell/2+1; double sd[64]={0},su[64]={0},sv[64]={0},sb0[64]={0}; long cnt[64]={0};
  for(int t=0;t<meas;t++){ sweep_block_coupled(U,V); sweep_block(W2);
    for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) for(int nu=mu+1;nu<D;nu++){
      int s1=sh(s,mu,1),s2=sh(s,nu,1),s3=sh(s1,nu,1); if(!(inB(s)&&inB(s1)&&inB(s2)&&inB(s3))) continue;
      int r=depth(s); int r1=depth(s1),r2=depth(s2),r3=depth(s3); if(r1<r)r=r1; if(r2<r)r=r2; if(r3<r)r=r3;
      double pu=plaq(U,s,mu,nu),pv=plaq(V,s,mu,nu),pw=plaq(W2,s,mu,nu);
      sd[r]+=fabs(pu-pv); su[r]+=pu; sv[r]+=pv; sb0[r]+=fabs(pu-pw); cnt[r]++; } }
  printf("# LL=%d beta=%g ell=%d mode=%d therm=%d burn=%d meas=%d\n# r  n  E|PU-PV|_coupled  E PU  E PV  E|PU-PW|_indep\n",LL,beta,ell,mode,th,burn,meas);
  for(int r=0;r<maxd;r++) if(cnt[r]) printf("%d %ld %.5f %.5f %.5f %.5f\n",r,cnt[r],sd[r]/cnt[r],su[r]/cnt[r],sv[r]/cnt[r],sb0[r]/cnt[r]);
  return 0; }
