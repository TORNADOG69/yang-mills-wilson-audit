// Lane F, F2 check. Minimise the Wilson action in an L^4 box (links on the boundary fixed) with constant-flux boundary data.
// usage: screen L B12 B34 group sweeps noise seed   (group 2 = SU(2), 1 = U(1) subgroup only)
// out: total action, inner-half action, abelian (constant field) values for comparison
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];} Q;
static inline Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
int L,V;int st[4];Q*U;char*fr;
#define X(s,m) (((s)/st[m])%(L+1))
static double plq(int s,int m,int n){Q p=mul(mul(U[4*s+m],U[4*(s+st[m])+n]),dg(mul(U[4*s+n],U[4*(s+st[n])+m])));return 1-p.a[0];}
static void act(double*tot,double*in){*tot=*in=0;int lo=L/4,hi=L-L/4;
 for(int s=0;s<V;s++)for(int m=0;m<4;m++)if(X(s,m)<L)for(int n=m+1;n<4;n++)if(X(s,n)<L){double p=plq(s,m,n);*tot+=p;
  int ok=1;for(int k=0;k<4;k++){int x=X(s,k),y=x+(k==m||k==n);if(x<lo||y>hi)ok=0;}if(ok)*in+=p;}}
static double gs(){double u=drand48(),v=drand48();return sqrt(-2*log(u+1e-300))*cos(6.283185307*v);}
int main(int c,char**v){L=atoi(v[1]);double B1=atof(v[2]),B2=atof(v[3]);int g=atoi(v[4]),N=atoi(v[5]);double nz=atof(v[6]);srand48(atoi(v[7]));
 V=1;for(int m=0;m<4;m++){st[m]=V;V*=L+1;}U=calloc(4*V,sizeof(Q));fr=calloc(4*V,1);
 double h=L/2.;
 for(int s=0;s<V;s++)for(int m=0;m<4;m++){double t=0;if(m==1)t=B1*(X(s,0)-h);if(m==3)t=B2*(X(s,2)-h);
  Q q={{cos(t),0,0,sin(t)}};U[4*s+m]=q;int f=X(s,m)<L;for(int k=0;k<4;k++)if(k!=m&&(X(s,k)==0||X(s,k)==L))f=0;fr[4*s+m]=f;}
 double a0,i0;act(&a0,&i0);
 double w=1.7;
 for(int it=0;it<=N;it++){
  double T=(it<N/2)?nz*(1-2.*it/N):0;
  for(int par=0;par<2;par++)for(int m=0;m<4;m++)for(int s=0;s<V;s++){if(!fr[4*s+m])continue;if(((X(s,0)+X(s,1)+X(s,2)+X(s,3))&1)!=par)continue;
   double S[4]={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){
     Q u=mul(mul(U[4*s+n],U[4*(s+st[n])+m]),dg(U[4*(s+st[m])+n]));int r=s-st[n];
     Q d=mul(mul(dg(U[4*r+n]),U[4*r+m]),U[4*(r+st[m])+n]);for(int k=0;k<4;k++)S[k]+=u.a[k]+d.a[k];}
   if(T>0){for(int k=0;k<4;k++)if(g==2||k==0||k==3)S[k]+=T*gs();}
   double nn=0;for(int k=0;k<4;k++)nn+=S[k]*S[k];nn=sqrt(nn);if(nn<1e-12)continue;
   Q n;double om=(T>0)?1:w;double z=0;for(int k=0;k<4;k++){n.a[k]=(1-om)*U[4*s+m].a[k]+om*S[k]/nn;z+=n.a[k]*n.a[k];}z=1/sqrt(z);for(int k=0;k<4;k++)n.a[k]*=z;U[4*s+m]=n;}
  if(it==N){double a,i;act(&a,&i);printf("L %d B %.4f %.4f g %d N %d nz %.2f | const field tot %.3f inner %.3f | min tot %.3f inner %.4f | BL2 %.1f\n",L,B1,B2,g,N,nz,a0,i0,a,i,(B1)*L*L);}
 }}
