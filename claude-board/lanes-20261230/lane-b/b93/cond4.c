// B93 cond3.c = cond2.c plus coarse-data variants: mode 2 = conditioned on Haar-random (rough) coarse links V inside the block;
// mode 3 = conditioned on vortex-consistent V (thermal config with the vortex flip applied to ALL links before V is read). Modes >= 1 use pair updates.
// B93 cond4.c = cond3.c plus ext 6 (Lane F F16 soft wall: cold exterior, checkerboard -1 on exterior 1-links at x1=Xc) and a wall profile (plaquettes (1,nu) based at x1=Xc, by depth).
// B93 cond2.c = cond.c plus the vortex-sheet observable: (1,2) plaquette at (x1,x2)=(Xc,Yc), averaged over interior (x0,x3), printed as "sheet".
// B93 cond.c (from B80 prof.c): plaquette memory profile inside a block with frozen fine exterior, with or without the side-2
// coarse PRODUCT constraints V = U(x,mu) U(x+mu,mu) (x all-even) held at their thermal values inside the block (pair heat bath, midpoint gauge kept).
// Usage: cond LL beta ell ext mode therm burn meas nbin seed ; mode 0 unconditioned, 1 conditioned on V; ext 0 thermal, 1 cold, 2 hot,
// 4 center vortex (exterior U_2 at x2=Yc, x1>Xc flipped), 5 pure-gauge control (random gauge on exterior sites). Same seed => same thermal start.
// (prof header follows) B80 prof.c (built from couple.c helpers): mean plaquette profile vs depth inside a block with a frozen EXTREME exterior.
// Usage: prof LL beta ell ext therm burn meas nbin seed ; ext 0 thermal, 1 cold (all links 1), 2 hot (Haar), 3 thermal at beta=0.5 
// (old header follows) synchronous (quantile) coupling of two SU(2) Wilson heat-bath chains inside a block, exteriors frozen.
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
static double quant(double a,double u){
  static double sg[NG+1],cdf[NG+1]; double smax=2.0;
  for(int i=0;i<=NG;i++){ double t=(double)i/NG; sg[i]=smax*t*t; }
  cdf[0]=0; double prev=0;
  for(int i=1;i<=NG;i++){ double s=sg[i]; double fx=sqrt(fmax(s*(2-s),0))*exp(-a*s);
    double sm=0.5*(sg[i]+sg[i-1]); double fm=sqrt(fmax(sm*(2-sm),0))*exp(-a*sm);
    cdf[i]=cdf[i-1]+(sg[i]-sg[i-1])*(prev+4*fm+fx)/6; prev=fx; }
  double tgt=u*cdf[NG]; int lo=0,hi=NG; while(hi-lo>1){int m=(lo+hi)/2; if(cdf[m]<tgt) lo=m; else hi=m;}
  double fr=(tgt-cdf[lo])/(cdf[hi]-cdf[lo]+1e-300); return 1-(sg[lo]+fr*(sg[hi]-sg[lo])); }
static void hb(Q*X,int s,int mu,double u,double*dir){
  Q Wt=staple(X,s,mu); Q v=dag(Wt); double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]);
  double x0=quant(2*k,u); double sx=sqrt(fmax(1-x0*x0,0));
  Q w={{x0,sx*dir[0],sx*dir[1],sx*dir[2]}}; Q vh; for(int i=0;i<4;i++) vh.a[i]=v.a[i]/(k+1e-300);
  LK(X,s,mu)=mul(w,vh); }
static void rdir(double*d){ double n; do{n=0;for(int i=0;i<3;i++){d[i]=2*ran()-1;n+=d[i]*d[i];}}while(n>1||n<1e-12); n=sqrt(n); for(int i=0;i<3;i++) d[i]/=n; }


static void hbv(Q*X,int s,int mu,Q v){ // sample X(s,mu) with density exp(2<u,v>)
  double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]); double a=2*k,x0; double d[3];
  if(a<1e-9){ double r[4],n; do{n=0;for(int i=0;i<4;i++){r[i]=2*ran()-1;n+=r[i]*r[i];}}while(n>1||n<1e-12); n=sqrt(n); for(int i=0;i<4;i++) LK(X,s,mu).a[i]=r[i]/n; return; }
  do{ x0=1+log(ran()*(1-exp(-2*a))+exp(-2*a))/a; }while(ran()>sqrt(fmax(1-x0*x0,0)));
  rdir(d); double sx=sqrt(fmax(1-x0*x0,0)); Q w={{x0,sx*d[0],sx*d[1],sx*d[2]}}; Q vh; for(int i=0;i<4;i++) vh.a[i]=v.a[i]/k; LK(X,s,mu)=mul(w,vh); }
static int c0,ell,mode;
static int inB(int s){int c[D];coords(s,c);for(int i=0;i<D;i++) if(c[i]<c0||c[i]>c0+ell) return 0; return 1;}
static int depth(int s){int c[D];coords(s,c);int d=1<<20;for(int i=0;i<D;i++){int a=c[i]-c0,b=c0+ell-c[i]; if(a<d)d=a; if(b<d)d=b;} return d;}
static int ilink(int s,int mu){ return inB(s)&&inB(sh(s,mu,1)); }
static int alleven(int s){int c[D];coords(s,c);for(int i=0;i<D;i++) if(c[i]&1) return 0; return 1;}
static Q *Vc; // coarse products, indexed by first-of-pair link
static void sweep(Q*X){
  for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++){ if(!ilink(s,mu)) continue;
    if(mode>=1){
      if(alleven(s)){ int s2=sh(s,mu,1); // pair (s,mu),(s2,mu), both inside since block faces are even
        Q W1=staple(X,s,mu), W2=staple(X,s2,mu); Q V=LK(Vc,s,mu); Q t=mul(V,W2); Q v=dag(W1); for(int i=0;i<4;i++) v.a[i]+=t.a[i];
        hbv(X,s,mu,v); LK(X,s2,mu)=mul(dag(LK(X,s,mu)),V); continue; }
      int sm=sh(s,mu,-1); if(alleven(sm)&&ilink(sm,mu)) continue; // second of a pair: handled above
    }
    Q W=staple(X,s,mu); hbv(X,s,mu,dag(W)); } }
static double plaq(Q*X,int s,int mu,int nu){ Q p=mul(mul(LK(X,s,mu),LK(X,sh(s,mu,1),nu)),mul(dag(LK(X,sh(s,nu,1),mu)),dag(LK(X,s,nu)))); return p.a[0]; }
static Q rq(){ double r[4],n; do{n=0;for(int j=0;j<4;j++){r[j]=2*ran()-1;n+=r[j]*r[j];}}while(n>1||n<1e-12); n=sqrt(n); Q q; for(int j=0;j<4;j++) q.a[j]=r[j]/n; return q; }
int main(int argc,char**argv){
  LL=atoi(argv[1]); beta=atof(argv[2]); ell=atoi(argv[3]); int ext=atoi(argv[4]); mode=atoi(argv[5]); int th=atoi(argv[6]),burn=atoi(argv[7]),meas=atoi(argv[8]),nbin=atoi(argv[9]);
  rs=88172645463325252ULL^(unsigned long long)atoll(argv[10])*2654435761ULL; for(int i=0;i<100;i++) ran();
  NS=1; for(int i=0;i<D;i++) NS*=LL; c0=(LL-ell)/2; if(c0&1||ell&1){fprintf(stderr,"need even c0 and ell\n");return 1;}
  U=calloc(NS*D,sizeof(Q)); Vc=calloc(NS*D,sizeof(Q)); for(int i=0;i<NS*D;i++) U[i].a[0]=1;
  int m0=mode; mode=0; for(int t=0;t<th;t++) for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++){ Q W=staple(U,s,mu); hbv(U,s,mu,dag(W)); } mode=m0;
  int Xc=c0+ell/2,Yc=c0+ell/2;
  if(mode==3){ for(int s=0;s<NS;s++){ int c[D]; coords(s,c); if(c[2]==Yc && c[1]>Xc && c[1]<LL-1 && ilink(s,2)) for(int i=0;i<4;i++) LK(U,s,2).a[i]=-LK(U,s,2).a[i]; } }
  if(mode==2){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(alleven(s)&&ilink(s,mu)){ LK(U,s,mu)=rq(); LK(U,sh(s,mu,1),mu)=rq(); } }
  for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(alleven(s)&&ilink(s,mu)) LK(Vc,s,mu)=mul(LK(U,s,mu),LK(U,sh(s,mu,1),mu));
  if(ext==1){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(!ilink(s,mu)){ Q one={{1,0,0,0}}; LK(U,s,mu)=one; } }
  if(ext==2){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(!ilink(s,mu)) LK(U,s,mu)=rq(); }
  if(ext==4){ for(int s=0;s<NS;s++){ int c[D]; coords(s,c); if(c[2]==Yc && c[1]>Xc && c[1]<LL-1 && !ilink(s,2)) for(int i=0;i<4;i++) LK(U,s,2).a[i]=-LK(U,s,2).a[i]; } }
  if(ext==6){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(!ilink(s,mu)){ Q one={{1,0,0,0}}; LK(U,s,mu)=one; int c[D]; coords(s,c); if(mu==1&&c[1]==Xc&&((c[0]+c[2]+c[3])&1)) LK(U,s,mu).a[0]=-1; } }
  if(ext==5){ Q*g=malloc(sizeof(Q)*NS); for(int s=0;s<NS;s++){ if(inB(s)){Q one={{1,0,0,0}}; g[s]=one;} else g[s]=rq(); }
    for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) if(!ilink(s,mu)) LK(U,s,mu)=mul(mul(g[s],LK(U,s,mu)),dag(g[sh(s,mu,1)])); }
  for(int t=0;t<burn;t++) sweep(U);
  int maxd=ell/2+1; double SH[256]={0}; long CS=0; double S[64][256], WS[64][256]; long WC[64]; memset(WS,0,sizeof WS); memset(WC,0,sizeof WC); long C[64]; memset(S,0,sizeof S); memset(C,0,sizeof C); int per=meas/nbin;
  for(int t=0;t<meas;t++){ sweep(U);
    for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) for(int nu=mu+1;nu<D;nu++){
      int s1=sh(s,mu,1),s2=sh(s,nu,1),s3=sh(s1,nu,1); if(!(inB(s)&&inB(s1)&&inB(s2)&&inB(s3))) continue;
      int r=depth(s),q; if((q=depth(s1))<r)r=q; if((q=depth(s2))<r)r=q; if((q=depth(s3))<r)r=q;
      S[r][t/per]+=plaq(U,s,mu,nu); if(t<per) C[r]++;
      { int c[D]; coords(s,c); if((mu==1||nu==1)&&c[1]==Xc){ WS[r][t/per]+=plaq(U,s,mu,nu); if(t<per) WC[r]++; } } }
    for(int x0=c0+1;x0<c0+ell;x0++) for(int x3=c0+1;x3<c0+ell;x3++){ int cc[D]={x0,Xc,Yc,x3}; SH[t/per]+=plaq(U,site(cc),1,2); if(t<per) CS++; } }
  printf("# LL=%d beta=%g ell=%d ext=%d mode=%d therm=%d burn=%d meas=%d nbin=%d\n# r  <P>(r)  err\n",LL,beta,ell,ext,mode,th,burn,meas,nbin);
  for(int r=0;r<maxd;r++) if(C[r]){ double m=0,m2=0; for(int b=0;b<nbin;b++){ double x=S[r][b]/C[r]; m+=x; m2+=x*x;} m/=nbin; m2/=nbin;
    printf("%d %.6f %.6f\n",r,m,sqrt(fmax(m2-m*m,0)/(nbin-1))); }
  for(int r=0;r<maxd;r++) if(WC[r]){ double m=0,m2=0; for(int b=0;b<nbin;b++){ double x=WS[r][b]/WC[r]; m+=x; m2+=x*x;} m/=nbin; m2/=nbin; printf("wall %d %.6f %.6f\n",r,m,sqrt(fmax(m2-m*m,0)/(nbin-1))); }
  { double m=0,m2=0; for(int b=0;b<nbin;b++){ double x=SH[b]/CS; m+=x; m2+=x*x;} m/=nbin; m2/=nbin; printf("sheet %.6f %.6f\n",m,sqrt(fmax(m2-m*m,0)/(nbin-1))); }
  return 0; }
