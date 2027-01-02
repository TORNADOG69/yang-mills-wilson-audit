// Pinned-box stiffness of constant abelian flux. d-dim box side L, boundary links pinned to exp(i s3 t B x1) in direction 2, B=1/L^2.
// K = -(d/dt)^2 log Z at t=0 = <S''> - <S'^2>.  Classical value: beta (d=4). SU(2) heat bath or U(1) metropolis.
// Face plaquettes carry weight 2^-(number of transverse coordinates on the boundary).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
typedef struct{double a,b,c,d;}Q;
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double U(){return((nx()>>11)+.5)*0x1p-53;}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q dg(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static int d,L,N,V;static Q*u;static int *P;static int st[6];
static inline int C(int x,int m){return (x/st[m])%N;}
int main(int c,char**v){d=atoi(v[1]);L=atoi(v[2]);double b=atof(v[3]);long n=atol(v[4]);int ab=atoi(v[5]);long seed=atol(v[6]);double T=atof(v[7]);int hot=atoi(v[8]);
 for(int i=0;i<4;i++){uint64_t z=(seed*1000003ULL+(uint64_t)(b*1e6)+L*104729+d*77+ab)+(i+1)*0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 N=L+1;V=1;for(int m=0;m<d;m++){st[m]=V;V*=N;}u=malloc(sizeof(Q)*V*d);for(int i=0;i<V*d;i++){u[i]=(Q){1,0,0,0};}
 int*in=malloc(4*V*d),ni=0;char*pin=malloc(V*d);
 for(int x=0;x<V;x++)for(int m=0;m<d;m++){int ok=C(x,m)<L;int bd=0;for(int k=0;k<d;k++)if(k!=m){int y=C(x,k);if(y==0||y==L)bd=1;}pin[x*d+m]=ok?bd:2;if(ok&&!bd)in[ni++]=x*d+m;}
 double B=1.0/L/L;for(int x=0;x<V;x++)if(C(x,1)<L){double th=T*B*C(x,0);if(pin[x*d+1]==1||!hot)u[x*d+1]=(Q){cos(th),0,0,sin(th)};}if(hot)for(int q=0;q<ni;q++){double a=U()*2*M_PI;u[in[q]]=ab?(Q){cos(a),0,0,sin(a)}:(Q){0,cos(a),sin(a),0};}int nb=50;double k1=0,k2=0,c1=0;long per=n/nb;double sc=0,sv=0;double *bk=calloc(nb,8);
 // P(t) at t = T1 by reweighting not needed
 double step=1.0/sqrt(b+.3);long acc=0,tr=0;
 for(long it=-n/10;it<n;it++){
  for(int rep=0;rep<(ab?3:1);rep++)for(int q=0;q<ni;q++){int l=in[q],x=l/d,m=l%d;Q A={0,0,0,0};
   for(int k=0;k<d;k++)if(k!=m){ // staples; interior link has all neighbours inside, all weights 1 (transverse coords of plaquette interior)
     int xm=x+st[m],xk=x+st[k],xb=x-st[k];Q a=mul(mul(u[xm*d+k],dg(u[xk*d+m])),dg(u[x*d+k]));Q e=mul(mul(dg(u[(xb+st[m])*d+k]),dg(u[xb*d+m])),u[xb*d+k]);
     A.a+=a.a+e.a;A.b+=a.b+e.b;A.c+=a.c+e.c;A.d+=a.d+e.d;}
   // weight exp(b * re(U A))
   if(!ab){double r=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),al=b*r,x0;
     if(al>1.7){double dl;do{double c2=cos(2*M_PI*U());dl=-(log(U())+log(U())*c2*c2)/al;}while(pow(U(),2)>1-dl/2);x0=1-dl;}
     else{do{double e=exp(-2*al);x0=1+log(e+U()*(1-e))/(al<1e-9?1e-9:al);if(al<1e-9)x0=2*U()-1;}while(U()>sqrt(1-x0*x0));}
     double rr=sqrt(fmax(0,1-x0*x0)),z=2*U()-1,p=2*M_PI*U(),h=sqrt(1-z*z);Q w={x0,rr*h*cos(p),rr*h*sin(p),rr*z};Q Ai=dg(A);if(r>1e-14){Ai.a/=r;Ai.b/=r;Ai.c/=r;Ai.d/=r;u[l]=mul(w,Ai);}else u[l]=w;}
   else{double th=step*3*(U()-.5);if(U()<.1)th=2*M_PI*U();Q g={cos(th),0,0,sin(th)};Q nw=mul(g,u[l]);double o=u[l].a*A.a-u[l].d*A.d,w=nw.a*A.a-nw.d*A.d;if(U()<exp(b*(w-o)))u[l]=nw;}
  }
  if(it<0)continue;
  double S1=0,S2=0;Q D={0,0,0,1};
  for(int x=0;x<V;x++){if(C(x,1)>=L)continue;for(int m=0;m<d;m++)if(m!=1&&C(x,m)<L){
    int y=x+st[m];double c0=pin[x*d+1]==1?B*C(x,0):0,cc=pin[y*d+1]==1?B*C(y,0):0;if(c0==0&&cc==0)continue;
    double w=1;for(int k=0;k<d;k++)if(k!=1&&k!=m){int z=C(x,k);if(z==0||z==L)w*=.5;}
    Q um=u[x*d+m],u2=u[y*d+1],un=dg(u[(x+st[1])*d+m]),u0=dg(u[x*d+1]);
    Q X=mul(um,u2),Y=mul(un,u0);double t0=mul(X,Y).a;
    Q XD=mul(um,mul(D,u2));Q YD=mul(un,mul(u0,dg(D)));
    double p1=cc*mul(XD,Y).a+c0*mul(X,YD).a, p2=-(cc*cc+c0*c0)*t0+2*cc*c0*mul(XD,YD).a;
    S1-=b*w*p1;S2-=b*w*p2;}}
  sc+=S1;sv+=0;c1+=S1;
  if((it+1)%per==0){int j=(it+1)/per-1;if(j<nb){double k=(sc-sv)/per;k1+=k;k2+=k*k;}sc=sv=0;}
 }
 k1/=nb;k2/=nb;printf("%d %d %.3f %d %.3f %d %.5f %.5f\n",d,L,b,ab,T,hot,k1,sqrt((k2-k1*k1)/(nb-1)));}
