// Referee check for Prop 3(b): same as ../screen.c but in general dimension D (compile -DD=5). boundary links frozen to constant field.
// referee: Haar-random frozen boundary (start 9 = boundary gauge-smooth random: exp of random low modes amplitude B1). usage L amp unused sweeps noise seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#ifndef D
#define D 5
#endif
typedef struct{float a[4];} Q;
static inline Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
int L,V,st[D];Q*U;char*fr;
#define X(s,m) (((s)/st[m])%(L+1))
static void act(double*tot,double*bd,double*in){*tot=*bd=*in=0;int lo=L/4,hi=L-L/4;
 for(int s=0;s<V;s++)for(int m=0;m<D;m++)if(X(s,m)<L)for(int n=m+1;n<D;n++)if(X(s,n)<L){
  Q q=mul(mul(U[D*s+m],U[D*(s+st[m])+n]),dg(mul(U[D*s+n],U[D*(s+st[n])+m])));double p=1-q.a[0];*tot+=p;
  int b=0,ok=1;for(int k=0;k<D;k++){int x=X(s,k),y=x+(k==m||k==n);if(k!=m&&k!=n&&(x==0||x==L))b=1;if(x<lo||y>hi)ok=0;}
  if(b)*bd+=p;if(ok)*in+=p;}}
static double gs(){double u=drand48(),v=drand48();return sqrt(-2*log(u+1e-300))*cos(6.283185307*v);}
int main(int c,char**v){L=atoi(v[1]);double B1=atof(v[2]),B2=atof(v[3]);int N=atoi(v[4]);double nz=atof(v[5]);srand48(atoi(v[6]));
 V=1;for(int m=0;m<D;m++){st[m]=V;V*=L+1;}U=calloc((size_t)D*V,sizeof(Q));fr=calloc((size_t)D*V,1);double h=L/2.;
 for(int s=0;s<V;s++)for(int m=0;m<D;m++){double t=0;if(m==1)t=B1*(X(s,0)-h);if(m==3)t=B2*(X(s,2)-h);
  Q q={{cos(t),0,0,sin(t)}};U[D*s+m]=q;int f=X(s,m)<L;for(int k=0;k<D;k++)if(k!=m&&(X(s,k)==0||X(s,k)==L))f=0;fr[D*s+m]=f;}
 for(int s=0;s<D*V;s++)if(!fr[s]){float n=0;for(int k=0;k<4;k++){U[s].a[k]=(k==0)*1.0+B1*gs();n+=U[s].a[k]*U[s].a[k];}n=1/sqrtf(n);for(int k=0;k<4;k++)U[s].a[k]*=n;}
 double a0,b0,i0;act(&a0,&b0,&i0);double w=1.7;
 for(int it=0;it<=N;it++){double T=(it<N/2)?nz*(1-2.*it/N):0;
  for(int par=0;par<2;par++)for(int m=0;m<D;m++)for(int s=0;s<V;s++){if(!fr[D*s+m])continue;int z0=0;for(int k=0;k<D;k++)z0+=X(s,k);if((z0&1)!=par)continue;
   double S[4]={0,0,0,0};for(int n=0;n<D;n++)if(n!=m){
     Q u=mul(mul(U[D*s+n],U[D*(s+st[n])+m]),dg(U[D*(s+st[m])+n]));int r=s-st[n];
     Q d=mul(mul(dg(U[D*r+n]),U[D*r+m]),U[D*(r+st[m])+n]);for(int k=0;k<4;k++)S[k]+=u.a[k]+d.a[k];}
   if(T>0)for(int k=0;k<4;k++)S[k]+=T*gs();
   double nn=0;for(int k=0;k<4;k++)nn+=S[k]*S[k];nn=sqrt(nn);if(nn<1e-12)continue;
   double om=(T>0)?1:w,z=0,n[4];for(int k=0;k<4;k++){n[k]=(1-om)*U[D*s+m].a[k]+om*S[k]/nn;z+=n[k]*n[k];}z=1/sqrt(z);for(int k=0;k<4;k++)U[D*s+m].a[k]=n[k]*z;}}
 double a,b,i;act(&a,&b,&i);
 printf("D %d L %d B %.3f %.3f N %d nz %.2f | const: free %.2f inner %.3f | min: free %.2f inner %.4f | frozen bdry %.2f\n",D,L,B1,B2,N,nz,a0-b0,i0,a-b,i,b);}
