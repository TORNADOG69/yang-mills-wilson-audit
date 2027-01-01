// SU(2) Wilson 4D; spatial slice; cost D^2 of a center wall = min_g sum_e |g_x - z U g_y U^+|^2, and lowest eigenvalue of the
// adjoint covariant Laplacian, before and after Wilson flow. usage: wall S T beta nconf seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct {double a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c+x.c*y.a+x.d*y.b-x.b*y.d, x.a*y.d+x.d*y.a+x.b*y.c-x.c*y.b};return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static inline Q add(Q x,Q y){Q r={x.a+y.a,x.b+y.b,x.c+y.c,x.d+y.d};return r;}
static inline Q sc(Q x,double s){Q r={x.a*s,x.b*s,x.c*s,x.d*s};return r;}
static inline double n2(Q x){return x.a*x.a+x.b*x.b+x.c*x.c+x.d*x.d;}
static inline Q unit(Q x){return sc(x,1/sqrt(n2(x)));}
static unsigned long long s0=88172645463325252ULL;
static inline double rnd(){s0^=s0<<13;s0^=s0>>7;s0^=s0<<17;return (s0>>11)*(1.0/9007199254740992.0);}
static double gs(){return sqrt(-2*log(1-rnd()))*cos(2*M_PI*rnd());}
int S,T,V;Q*U;int*nb,*nbm;
int dim(int m){return m==0?T:S;}
int idx(int*c){return ((c[0]*S+c[1])*S+c[2])*S+c[3];}
Q staple(Q*W,int x,int m){Q r={0,0,0,0};for(int v=0;v<4;v++)if(v!=m){int xm=nb[4*x+m],xv=nb[4*x+v];
 r=add(r,mul(mul(W[4*xm+v],dag(W[4*xv+m])),dag(W[4*x+v])));int y=nbm[4*x+v],ym=nb[4*y+m];
 r=add(r,mul(mul(dag(W[4*ym+v]),dag(W[4*y+m])),W[4*y+v]));}return r;}
void sweep(double beta,int or){for(int m=0;m<4;m++)for(int x=0;x<V;x++){Q st=staple(U,x,m);double k=sqrt(n2(st));Q w=dag(sc(st,1/k));
 if(or){U[4*x+m]=mul(mul(w,dag(U[4*x+m])),w);continue;}
 double al=beta*k,a0;do{double r1=1-rnd(),r2=rnd(),r3=1-rnd();double c=cos(2*M_PI*r2);double l=-(log(r1)+c*c*log(r3))/(2*al);a0=1-2*l;double r4=rnd();if(r4*r4<=1-l&&l<=1)break;}while(1);
 double s=sqrt(1-a0*a0),ct=2*rnd()-1,ph=2*M_PI*rnd(),sn=sqrt(1-ct*ct);Q h={a0,s*sn*cos(ph),s*sn*sin(ph),s*ct};U[4*x+m]=unit(mul(h,w));}}
Q ex(Q z){double t=sqrt(z.b*z.b+z.c*z.c+z.d*z.d);double f=t>1e-12?sin(t)/t:1;Q r={cos(t),f*z.b,f*z.c,f*z.d};return r;}
void flow(Q*W,double eps){ // Luscher RK3; dU/dt = Z U, Z = -Im(U staple) normalised so that A'' ~ Laplacian A
 static Q*Z=0,*Zn;if(!Z){Z=malloc(4*V*sizeof(Q));Zn=malloc(4*V*sizeof(Q));}
 double ca[3]={0,-17./36,3./4},cb[3]={1./4,8./9,-1.};
 // W1=exp(Z0/4)W; W2=exp(8/9 Z1-17/36 Z0)W1; W3=exp(3/4 Z2 -8/9 Z1+17/36 Z0)W2
 for(int k=0;k<3;k++){for(int i=0;i<4*V;i++){Q p=mul(W[i],staple(W,i/4,i%4));Zn[i]=(Q){0,-eps*p.b,-eps*p.c,-eps*p.d};}
  for(int i=0;i<4*V;i++){Q e;if(k==0){e=sc(Zn[i],.25);Z[i]=Zn[i];}else if(k==1){e=add(sc(Zn[i],8./9),sc(Z[i],-17./36));Z[i]=e;}else e=add(sc(Zn[i],.75),sc(Z[i],-1.));e.a=0;W[i]=mul(ex(e),W[i]);}}}
double plaq(Q*W){double s=0;for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int v=0;v<m;v++)s+=mul(mul(W[4*x+m],W[4*nb[4*x+m]+v]),mul(dag(W[4*nb[4*x+v]+m]),dag(W[4*x+v]))).a;return s/(6.*V);}
// slice t=0 : sites 0..S^3-1 , directions 1..3
Q nbsum(Q*W,Q*g,int x,double zz){Q r={0,0,0,0};for(int m=1;m<4;m++){int y=nb[4*x+m],w=nbm[4*x+m];double z=(m==1&&x/(S*S)==S-1)?zz:1,z2=(m==1&&x/(S*S)==0)?zz:1;
 r=add(r,sc(mul(mul(W[4*x+m],g[y]),dag(W[4*x+m])),z));r=add(r,sc(mul(mul(dag(W[4*w+m]),g[w]),W[4*w+m]),z2));}return r;}
double lam(Q*W,int n){Q*u=malloc(n*sizeof(Q)),*v=malloc(n*sizeof(Q));for(int i=0;i<n;i++)u[i]=(Q){0,gs(),gs(),gs()};double l=0,lo=1e9;
 for(int k=0;k<20000;k++){double s=0;for(int i=0;i<n;i++)s+=n2(u[i]);s=1/sqrt(s);for(int i=0;i<n;i++)u[i]=sc(u[i],s);l=0;
  for(int i=0;i<n;i++){Q q=nbsum(W,u,i,1);q.a=0;v[i]=add(sc(u[i],6),sc(q,-1));l+=u[i].b*v[i].b+u[i].c*v[i].c+u[i].d*v[i].d;}
  for(int i=0;i<n;i++)u[i]=add(u[i],sc(v[i],-.16));if(k%50==0){if(fabs(lo-l)<1e-5*l+1e-9)break;lo=l;}}
 free(u);free(v);return l;}
double wall(Q*W,int n,int starts){Q*g=malloc(n*sizeof(Q));double best=1e30;
 for(int st=0;st<starts;st++){Q c0=unit((Q){0,gs(),gs(),gs()});int p=S*rnd();double wd=(st%3+1)*S/3.;
  for(int i=0;i<n;i++){int x=i/(S*S);double d=x-p; if(d<0)d+=S; double th=M_PI*(d<wd?d/wd:1);double sg=(x<p)?-1:1;Q r=st%2?unit((Q){0,gs(),gs(),gs()}):c0;
   g[i]=sc(add((Q){cos(th),0,0,0},sc(r,sin(th))),-sg);g[i]=sc(g[i],-1);}
  double e=0,o=1e30;for(int k=0;k<4000;k++){for(int i=0;i<n;i++){Q q=nbsum(W,g,i,-1);if(k%5==4||k>3900)g[i]=unit(q);else{double d=(g[i].a*q.a+g[i].b*q.b+g[i].c*q.c+g[i].d*q.d)*2/n2(q);g[i]=unit(add(sc(q,d),sc(g[i],-1)));}}
   if(k%50==49){for(int i=0;i<n;i++)g[i]=unit(nbsum(W,g,i,-1));e=0;for(int i=0;i<n;i++){Q q=nbsum(W,g,i,-1);e+=6-(g[i].a*q.a+g[i].b*q.b+g[i].c*q.c+g[i].d*q.d);}if(fabs(o-e)<1e-6*e)break;o=e;}}
  if(e<best)best=e;}free(g);return best;}
int main(int ac,char**av){S=atoi(av[1]);T=atoi(av[2]);double beta=atof(av[3]);int nc=atoi(av[4]);s0^=(unsigned long long)atoi(av[5])*2654435761ULL;V=T*S*S*S;U=malloc(4*V*sizeof(Q));nb=malloc(4*V*sizeof(int));nbm=malloc(4*V*sizeof(int));
 for(int x=0;x<V;x++){int c[4]={x/(S*S*S),x/(S*S)%S,x/S%S,x%S};for(int m=0;m<4;m++){int o=c[m];c[m]=(o+1)%dim(m);nb[4*x+m]=idx(c);c[m]=(o+dim(m)-1)%dim(m);nbm[4*x+m]=idx(c);c[m]=o;}}
 for(int i=0;i<4*V;i++)U[i]=(Q){1,0,0,0};
 for(int k=0;k<300;k++){sweep(beta,0);sweep(beta,1);sweep(beta,1);}
 double fr[5]={0,.1,.2,.3,.4};double L[5]={0},L2[5]={0},D[5]={0},D2[5]={0},P[5]={0};Q*W=malloc(4*V*sizeof(Q));
 for(int c=0;c<nc;c++){for(int k=0;k<30;k++){sweep(beta,0);sweep(beta,1);sweep(beta,1);sweep(beta,1);}memcpy(W,U,4*V*sizeof(Q));double t=0;
  for(int f=0;f<5;f++){double tt=fr[f]*fr[f]*S*S/8;int ns=ceil((tt-t)/.05);for(int k=0;k<ns;k++)flow(W,(tt-t)/ns);t=tt;double l=lam(W,S*S*S),d=wall(W,S*S*S,6);L[f]+=l;L2[f]+=l*l;D[f]+=d;D2[f]+=d*d;P[f]+=1-plaq(W);}}
 for(int f=0;f<5;f++)printf("S %d beta %.2f r/S %.1f 1-P %.2e lam %.4g(%.1g) lam*S^2 %.3g D2 %.4g(%.2g) D2/S %.3g D2/S^2 %.3g\n",S,beta,fr[f],P[f]/nc,L[f]/nc,sqrt(fabs(L2[f]/nc-pow(L[f]/nc,2))/nc),L[f]/nc*S*S,D[f]/nc,sqrt(fabs(D2[f]/nc-pow(D[f]/nc,2))/nc),D[f]/nc/S,D[f]/nc/S/S);
}
