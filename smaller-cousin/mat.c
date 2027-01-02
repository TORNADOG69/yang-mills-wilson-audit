// Full stiffness matrix of a pinned box: K_ll' = <d2S> - <dS dS'> for abelian shifts theta_l of pinned boundary links (d dims, side L, uniform beta), SU(2).
// writes K (nbd x nbd) and the classical matrix over all links, plaquette weights 2^-k on faces.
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
int main(int c,char**v){int d=atoi(v[1]),L=atoi(v[2]);double b=atof(v[3]);long n=atol(v[4]);int ab=atoi(v[5]);FILE*o=fopen(v[6],"wb");
 for(int i=0;i<4;i++){uint64_t z=((c>7?atol(v[7]):0)*1000003ULL+(uint64_t)(b*1e6)+L*104729+d*77)+(i+1)*0x9e3779b97f4a7c15ULL;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 int N=L+1,V=1,st[6];for(int m=0;m<d;m++){st[m]=V;V*=N;}
 #define C(x,m) (((x)/st[m])%N)
 Q*u=calloc(V*d,sizeof(Q));int*id=calloc(V*d,4),nl=0,nb=0,*in=calloc(V*d,4),ni=0;
 for(int i=0;i<V*d;i++){u[i].a=1;id[i]=-1;}
 for(int p=0;p<2;p++)for(int x=0;x<V;x++)for(int m=0;m<d;m++)if(C(x,m)<L){int bd=0;for(int k=0;k<d;k++)if(k!=m&&(C(x,k)==0||C(x,k)==L))bd=1;if(p==0&&bd)id[x*d+m]=nl++;if(p==1&&!bd){id[x*d+m]=nl++;in[ni++]=x*d+m;}if(p==0)nb=nl;}
 int np=0;int(*pl)[4]=malloc(16*V*d*d);double*pw=malloc(8*V*d*d);char*al=malloc(V*d*d);
 for(int x=0;x<V;x++)for(int m=0;m<d;m++)for(int k=m+1;k<d;k++)if(C(x,m)<L&&C(x,k)<L){int*q=pl[np];q[0]=x*d+m;q[1]=(x+st[m])*d+k;q[2]=(x+st[k])*d+m;q[3]=x*d+k;double w=1;for(int j=0;j<d;j++)if(j!=m&&j!=k&&(C(x,j)==0||C(x,j)==L))w/=2;pw[np]=w;al[np]=1;for(int j=0;j<4;j++)if(id[q[j]]>=nb)al[np]=0;np++;}
 double*K=calloc((size_t)nb*nb,8),*cl=calloc((size_t)nl*nl,8),*J=malloc(8*nb);static const int sg[4]={1,1,-1,-1};
 for(int p=0;p<np;p++)for(int i=0;i<4;i++)for(int j=0;j<4;j++)cl[(size_t)id[pl[p][i]]*nl+id[pl[p][j]]]+=b*pw[p]*sg[i]*sg[j];
 double step=1/sqrt(b+.3);Q D={0,0,0,1};
 for(long it=-n/10;it<n;it++){for(int rep=0;rep<(ab?4:2);rep++)for(int q=0;q<ni;q++){int l=in[q],x=l/d,m=l%d;Q A={0,0,0,0};
   for(int k=0;k<d;k++)if(k!=m){int xm=x+st[m],xk=x+st[k],xb=x-st[k];Q a=mul(mul(u[xm*d+k],dg(u[xk*d+m])),dg(u[x*d+k]));Q e=mul(mul(dg(u[(xb+st[m])*d+k]),dg(u[xb*d+m])),u[xb*d+k]);A.a+=a.a+e.a;A.b+=a.b+e.b;A.c+=a.c+e.c;A.d+=a.d+e.d;}
   if(!ab){double r=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),t=b*r,x0;
     if(t>1.7){double dl;do{double c2=cos(2*M_PI*U());dl=-(log(U())+log(U())*c2*c2)/t;}while(pow(U(),2)>1-dl/2);x0=1-dl;}
     else if(t<1e-9){do x0=2*U()-1;while(U()>sqrt(1-x0*x0));}else{do{double e=exp(-2*t);x0=1+log(e+U()*(1-e))/t;}while(U()>sqrt(fmax(0,1-x0*x0)));}
     double rr=sqrt(fmax(0,1-x0*x0)),z=2*U()-1,p=2*M_PI*U(),h=sqrt(1-z*z);Q w={x0,rr*h*cos(p),rr*h*sin(p),rr*z};Q Ai=dg(A);if(r>1e-14){Ai.a/=r;Ai.b/=r;Ai.c/=r;Ai.d/=r;u[l]=mul(w,Ai);}else u[l]=w;}
   else{double th=step*3*(U()-.5);if(U()<.1)th=2*M_PI*U();Q g={cos(th),0,0,sin(th)};Q nw=mul(g,u[l]);double oo=u[l].a*A.a-u[l].d*A.d,w=nw.a*A.a-nw.d*A.d;if(U()<exp(b*(w-oo)))u[l]=nw;}}
  if(it<0)continue;memset(J,0,8*nb);
  for(int p=0;p<np;p++){if(al[p])continue;Q q[4];int f[4];for(int j=0;j<4;j++){q[j]=u[pl[p][j]];if(j>1)q[j]=dg(q[j]);f[j]=id[pl[p][j]]<nb;}
   if(!(f[0]||f[1]||f[2]||f[3]))continue;double bw=b*pw[p];double t0=mul(mul(q[0],q[1]),mul(q[2],q[3])).a;
   for(int i=0;i<4;i++)if(f[i]){Q w[4];memcpy(w,q,sizeof w);w[i]=mul(D,w[i]);double g=sg[i]*mul(mul(w[0],w[1]),mul(w[2],w[3])).a;int a=id[pl[p][i]];J[a]-=bw*g;K[(size_t)a*nb+a]+=bw*t0;
     for(int j=i+1;j<4;j++)if(f[j]){Q y[4];memcpy(y,w,sizeof y);y[j]=mul(D,y[j]);double h=sg[i]*sg[j]*mul(mul(y[0],y[1]),mul(y[2],y[3])).a;int e=id[pl[p][j]];K[(size_t)a*nb+e]-=bw*h;K[(size_t)e*nb+a]-=bw*h;}}}
  for(int i=0;i<nb;i++)if(J[i]!=0)for(int j=0;j<nb;j++)K[(size_t)i*nb+j]-=J[i]*J[j];}
 for(size_t i=0;i<(size_t)nb*nb;i++)K[i]/=n;
 for(int p=0;p<np;p++)if(al[p])for(int i=0;i<4;i++)for(int j=0;j<4;j++)K[(size_t)id[pl[p][i]]*nb+id[pl[p][j]]]+=b*pw[p]*sg[i]*sg[j];
 int h[2]={nb,nl};fwrite(h,4,2,o);fwrite(K,8,(size_t)nb*nb,o);fwrite(cl,8,(size_t)nl*nl,o);fclose(o);}
