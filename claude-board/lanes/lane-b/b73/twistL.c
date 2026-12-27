// B73 (from B71 twist.c, side LL): temporal twisted ratios Z_m/Z on the 4D SU(2) Wilson torus 2 x LL^3 (time period 2), weight exp((beta/2) s_P Tr U_P).
// Snake: flip the plaquettes of the twist sheets one at a time; each ratio Z_k/Z_{k-1} = < I1(2|w'|)/|w'| / (I1(2|w|)/|w|) >_{k-1}
// by exact integration of one link of the flipped plaquette. Heat bath (Creutz/rejection) updates.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define D 4
#ifndef LL
#define LL 4
#endif
static int Ls[D]={2,LL,LL,LL};
#define NS (2*LL*LL*LL)
typedef struct {double a[4];} Q;
static Q U[NS][D]; static double sgn[NS][D][D]; static double beta;
static unsigned long long rs=88172645463325252ULL;
static double ran(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0);}
static Q mul(Q x,Q y){Q r; r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0]; return r;}
static Q dag(Q x){Q r={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return r;}
static int site(int*c){return c[0]+2*(c[1]+LL*(c[2]+LL*c[3]));}
static void coords(int s,int*c){c[0]=s%2; s/=2; c[1]=s%LL; s/=LL; c[2]=s%LL; c[3]=s/LL;}
static int sh(int s,int mu,int d){int c[D]; coords(s,c); c[mu]=(c[mu]+d+Ls[mu])%Ls[mu]; return site(c);}
// staple sum w (quaternion) for link (s,mu) such that sum_P c_P Re Tr(U P-rest) = 2 <U, w-ish>; we return W = sum c_P * Staple, Re Tr(U W) = 2 <u, conj(W)>
static Q staple(int s,int mu, int skip_s, int skip_mu, int skip_nu, Q *Askip){
  Q W={{0,0,0,0}};
  for(int nu=0;nu<D;nu++){ if(nu==mu) continue;
    int a=mu<nu?mu:nu, b=mu<nu?nu:mu;
    // forward plaquette base s
    Q f=mul(mul(U[sh(s,mu,1)][nu],dag(U[sh(s,nu,1)][mu])),dag(U[s][nu]));
    double c=0.5*beta*sgn[s][a][b];
    if(Askip && s==skip_s && a==skip_mu && b==skip_nu){ *Askip=f; }
    for(int i=0;i<4;i++) W.a[i]+=c*f.a[i];
    int sb=sh(s,nu,-1);
    Q g=mul(mul(dag(U[sh(sb,mu,1)][nu]),dag(U[sb][mu])),U[sb][nu]);
    c=0.5*beta*sgn[sb][a][b];
    if(Askip && sb==skip_s && a==skip_mu && b==skip_nu){ *Askip=g; }
    for(int i=0;i<4;i++) W.a[i]+=c*g.a[i];
  }
  return W;
}
// Re Tr(U W) = 2*(U W)_0 = 2 <u, conj(w)>  -> sample u with density exp(2 <u, v>), v = conj(W)
static void heat(int s,int mu){
  Q W=staple(s,mu,-1,-1,-1,NULL); Q v=dag(W); double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]);
  double a=2*k; double x0;
  if(a<1e-12){ // uniform
    double r[4],n=0; for(int i=0;i<4;i++){r[i]=0;} do{ n=0; for(int i=0;i<4;i++){r[i]=2*ran()-1;n+=r[i]*r[i];} }while(n>1||n<1e-12);
    n=sqrt(n); for(int i=0;i<4;i++) U[s][mu].a[i]=r[i]/n; return;}
  do{ x0=1+log(ran()*(1-exp(-2*a))+exp(-2*a))/a; }while(ran()>sqrt(1-x0*x0));
  double r[3],n; do{ n=0; for(int i=0;i<3;i++){r[i]=2*ran()-1;n+=r[i]*r[i];} }while(n>1||n<1e-12); n=sqrt(n);
  double sx=sqrt(1-x0*x0); Q w={{x0,sx*r[0]/n,sx*r[1]/n,sx*r[2]/n}};
  Q vh; for(int i=0;i<4;i++) vh.a[i]=v.a[i]/k;
  U[s][mu]=mul(w,vh);   // <w vh, vh> = Re(w) = x0
}
static double I1s(double x){ double t=x/2, term=t, s=term; for(int k=1;k<200;k++){ term*=(t*t)/(k*(k+1.0)); s+=term; if(term<1e-18*s) break;} return s;}
static double Zlink(Q v){ double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]); if(k<1e-12) return 1.0; return I1s(2*k)/k; }
static void sweep(){ for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++) heat(s,mu); }
int main(int argc,char**argv){
  beta=atof(argv[1]); int ntw=atoi(argv[2]); long nmeas=atol(argv[3]); int ntherm=1000; rs^=(unsigned long long)(beta*1e6)+ntw*7919+(argc>4?atol(argv[4])*104729ULL:0);
  for(int s=0;s<NS;s++) for(int mu=0;mu<D;mu++){ U[s][mu].a[0]=1; U[s][mu].a[1]=U[s][mu].a[2]=U[s][mu].a[3]=0; for(int nu=0;nu<D;nu++) sgn[s][mu][nu]=1; }
  // sheet list: twist in plane (0,i) for i=1..ntw: base sites with x0=0, x_i=0
  int list[3*LL*LL][3], nl=0;
  for(int i=1;i<=ntw;i++) for(int s=0;s<NS;s++){int c[D]; coords(s,c); if(c[0]==0 && c[i]==0){ list[nl][0]=s; list[nl][1]=0; list[nl][2]=i; nl++; }}
  double logR=0, var=0;
  for(int k=0;k<nl;k++){
    int ps=list[k][0], a=list[k][1], b=list[k][2];
    for(int t=0;t<ntherm;t++) sweep();
    // estimator via link (ps, a): its plaquette (ps;a,b) is the forward plaquette in direction b
    int NB=50; long per=nmeas/NB; double bm[50];
    for(int bb=0;bb<NB;bb++){ double acc=0;
      for(long m=0;m<per;m++){ sweep();
        // average the exact single-link estimator over the 4 links of the flipped plaquette (each is unbiased)
        int ls[4]={ps, sh(ps,a,1), sh(ps,b,1), ps}, lm[4]={a,b,a,b}; double e4=0;
        for(int q=0;q<4;q++){ Q A; Q W=staple(ls[q],lm[q],ps,a,b,&A); Q v=dag(W);
          Q W2=W; for(int i=0;i<4;i++) W2.a[i]-=beta*A.a[i]; Q v2=dag(W2); e4+=Zlink(v2)/Zlink(v); }
        acc+=e4/4; }
      bm[bb]=acc/per; }
    double mean=0; for(int bb=0;bb<NB;bb++) mean+=bm[bb]; mean/=NB; double vv=0; for(int bb=0;bb<NB;bb++) vv+=(bm[bb]-mean)*(bm[bb]-mean); vv/=(NB*(NB-1.0));
    logR+=log(mean); var+=vv/(mean*mean);
    sgn[ps][a][b]=-1;  // flip for next stage
  }
  printf("beta %.3f twisted_axes %d  Z_m/Z = %.6f  log = %.6f +- %.6f  eta = %.6f +- %.6f\n",beta,ntw,exp(logR),logR,sqrt(var),1-exp(logR),exp(logR)*sqrt(var));
}
