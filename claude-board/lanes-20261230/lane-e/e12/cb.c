// SU(2) Wilson heat bath, side-2 coarse squares. S = beta*sum_p(1-tr/2).
// mode 0: free ensemble, prints e, distribution of the coarse square holonomy, percolation-type cluster data
// mode 1: all (0,1)-squares at even x0,x1 and ALL x2,x3 bad (dense dissemination)
// mode 2: same but only even x2,x3 (sparse dissemination, coarse mid-link planes)
// mode 3: coupling beta-t on (0,1) plaquettes with x2,x3 even, beta elsewhere; prints <s_p> on the pattern
// mode 4: coupling beta-t on ALL (0,1) plaquettes
// usage: cb mode L beta cosphi_or_t ntherm nmeas seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{double a[4];}Q;
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline double rnd(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return ((r>>11)+.5)/9007199254740992.;}
static inline Q mul(Q x,Q y){Q z;double*a=x.a,*b=y.a;z.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];z.a[1]=a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2];z.a[2]=a[0]*b[2]+a[2]*b[0]+a[3]*b[1]-a[1]*b[3];z.a[3]=a[0]*b[3]+a[3]*b[0]+a[1]*b[2]-a[2]*b[1];return z;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
int L,V,mode;double beta,par;Q*U;int*nn,*np;
#define LK(x,m) U[4*(x)+(m)]
#define UP(x,m) nn[4*(x)+(m)]
#define DN(x,m) np[4*(x)+(m)]
static int co(int x,int m){for(int i=0;i<m;i++)x/=L;return x%L;}
static double bp(int x,int m,int n){if(m>n){int t=m;m=n;n=t;} if(m==0&&n==1){if(mode==3&&co(x,2)%2==0&&co(x,3)%2==0)return beta-par;if(mode==4)return beta-par;}return beta;}
static Q plaq(int x,int m,int n){return mul(mul(LK(x,m),LK(UP(x,m),n)),dg(mul(LK(x,n),LK(UP(x,n),m))));}
static double sq(int x,int m,int n){int a=UP(x,m),b=UP(a,m),c=UP(b,n),e=UP(x,n),f=UP(e,n),g=UP(f,m);
 return mul(mul(mul(LK(x,m),LK(a,m)),mul(LK(b,n),LK(c,n))),dg(mul(mul(LK(x,n),LK(e,n)),mul(LK(f,m),LK(g,m))))).a[0];}
static int con(int x){if(co(x,0)%2||co(x,1)%2)return 0;if(mode==2&&(co(x,2)%2||co(x,3)%2))return 0;return 1;}
static Q rq(){Q q;double n;do{n=0;for(int i=0;i<4;i++){q.a[i]=2*rnd()-1;n+=q.a[i]*q.a[i];}}while(n>1||n<1e-6);n=1/sqrt(n);for(int i=0;i<4;i++)q.a[i]*=n;return q;}
static void upd(int x,int m){Q A={{0,0,0,0}};for(int n=0;n<4;n++)if(n!=m){int xm=UP(x,m),xn=UP(x,n),d=DN(x,n),dm=UP(d,m);
  double b1=bp(x,m,n),b2=bp(d,m,n);Q p=mul(LK(xm,n),dg(mul(LK(x,n),LK(xn,m))));Q q=mul(dg(mul(LK(d,m),LK(dm,n))),LK(d,n));
  for(int i=0;i<4;i++)A.a[i]+=b1*p.a[i]+b2*q.a[i];}
 double k=sqrt(A.a[0]*A.a[0]+A.a[1]*A.a[1]+A.a[2]*A.a[2]+A.a[3]*A.a[3]);Q g;
 if(k<1e-9)g=rq();else{double a0;
  if(k<1.5){do{a0=1+log(exp(-2*k)+rnd()*(1-exp(-2*k)))/k;}while(rnd()*rnd()>=0&&rnd()>sqrt(fmax(0,1-a0*a0)));}
  else{double l2;do{double r1=log(rnd()),r2=log(rnd()),c=cos(2*M_PI*rnd()),r=rnd();l2=-(r1+c*c*r2)/(2*k);if(r*r<=1-l2)break;}while(1);a0=1-2*l2;}
  double r=sqrt(fmax(0,1-a0*a0)),z=2*rnd()-1,f=2*M_PI*rnd(),w=sqrt(1-z*z);Q h={{a0,r*w*cos(f),r*w*sin(f),r*z}};
  Q Ah=A;for(int i=0;i<4;i++)Ah.a[i]/=k;g=mul(h,dg(Ah));}
 if((mode==1||mode==2)&&m<2){int o=1-m; if(co(x,o)%2==0){ // boundary link
   int y=x;if(co(x,m)%2)y=DN(x,m);int y2=DN(DN(y,o),o);Q old=LK(x,m);LK(x,m)=g;
   if((con(y)&&sq(y,0,1)>par)||(con(y2)&&sq(y2,0,1)>par))LK(x,m)=old;return;}}
 LK(x,m)=g;}
int main(int c,char**v){mode=atoi(v[1]);L=atoi(v[2]);beta=atof(v[3]);par=atof(v[4]);int nt=atoi(v[5]),nm=atoi(v[6]);uint64_t sd=atoi(v[7]);for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 V=L*L*L*L;U=malloc(4*V*sizeof(Q));nn=malloc(16*V);np=malloc(16*V);int st[4]={1,L,L*L,L*L*L};
 for(int x=0;x<V;x++)for(int m=0;m<4;m++){int k=co(x,m);nn[4*x+m]=x+((k+1)%L-k)*st[m];np[4*x+m]=x+((k+L-1)%L-k)*st[m];Q o={{1,0,0,0}};
  if(mode==1||mode==2){double t=0;if(m==1)t=M_PI/4*co(x,0);if(m==0&&co(x,0)==L-1)t=-M_PI/4*L*co(x,1);o.a[0]=cos(t);o.a[3]=sin(t);}LK(x,m)=o;}
 double E=0,E2=0,P=0,cnt=0;int nb=0;double be=0;long h[4]={0},hn=0;double big=0,S2=0;int*lab=malloc(6*V*sizeof(int)),*stk=malloc(6*V*sizeof(int));
 double cut[4]={0,-.5,-.75,-.9};int pm[6]={0,0,0,1,1,2},pn[6]={1,2,3,2,3,3};
 for(int it=0;it<nt+nm;it++){for(int m=0;m<4;m++)for(int x=0;x<V;x++)upd(x,m);
  if(it%50==0)for(int i=0;i<4*V;i++){double n=0;for(int j=0;j<4;j++)n+=U[i].a[j]*U[i].a[j];n=1/sqrt(n);for(int j=0;j<4;j++)U[i].a[j]*=n;}
  if(it<nt)continue;double e=0,p=0;int np_=0;for(int x=0;x<V;x++)for(int k=0;k<6;k++){double q=1-plaq(x,pm[k],pn[k]).a[0];e+=q;if(k==0&&(mode!=3||(co(x,2)%2==0&&co(x,3)%2==0))){p+=q;np_++;}}
  e/=6.*V;p/=np_;be+=e;if((it-nt+1)%(nm/20)==0){be/=nm/20;E+=be;E2+=be*be;be=0;nb++;}P+=p;cnt++;
  if(mode==0&&it%5==0){// coarse squares, bad flag cut par, clusters by shared coarse edge
   memset(lab,0,6*V*sizeof(int));int N=0,bad=0;for(int x=0;x<V;x++){int ok=1;for(int m=0;m<4;m++)if(co(x,m)%2)ok=0;if(!ok)continue;for(int k=0;k<6;k++){double w=sq(x,pm[k],pn[k]);N++;hn++;for(int j=0;j<4;j++)if(w<=cut[j])h[j]++;if(w<=par){lab[6*x+k]=1;bad++;}}}
   int mx=0;
   for(int i=0;i<6*V;i++)if(lab[i]==1){int sp=0,sz=0;stk[sp++]=i;lab[i]=2;while(sp){int j=stk[--sp];sz++;int x=j/6,k=j%6;int m=pm[k],n=pn[k];
     int ex[4]={x,UP(UP(x,n),n),x,UP(UP(x,m),m)},ed[4]={m,m,n,n};
     for(int q=0;q<4;q++)for(int kk=0;kk<6;kk++){int o=-1;if(pm[kk]==ed[q])o=pn[kk];else if(pn[kk]==ed[q])o=pm[kk];if(o<0)continue;int y=ex[q],y2=DN(DN(y,o),o);
      if(lab[6*y+kk]==1){lab[6*y+kk]=2;stk[sp++]=6*y+kk;}if(lab[6*y2+kk]==1){lab[6*y2+kk]=2;stk[sp++]=6*y2+kk;}}}
     if(sz>mx)mx=sz;}
   big+=(double)mx/N;S2++;}
 }
 E/=nb;E2=sqrt(fmax(0,E2/nb-E*E)/(nb-1));printf("mode %d L %d beta %.3f par %.3f e %.5f err %.5f pat %.5f",mode,L,beta,par,E,E2,P/cnt);
 if(mode==0){printf(" P(bad:0,-.5,-.75,-.9)");for(int j=0;j<4;j++)printf(" %.6f",(double)h[j]/hn);printf(" big %.4f",big/S2);}
 if(mode==1||mode==2){double w=-2;int ok=1;for(int x=0;x<V;x++)if(con(x)){double q=sq(x,0,1);if(q>par+1e-9)ok=0;if(q>w)w=q;}printf(" constraint %d",ok);}
 printf("\n");}
