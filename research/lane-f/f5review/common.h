#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
typedef struct{double a[4];}Q;
static inline Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static unsigned long long z[2];static inline double rnd(){unsigned long long s1=z[0],s0=z[1];z[0]=s0;s1^=s1<<23;z[1]=s1^s0^(s1>>17)^(s0>>26);return ((z[1]+s0)>>11)*0x1.0p-53+0x1.0p-54;}
int L,V,st[4],no;Q*U;char*fr;int*od;
#define X(s,m) (((s)/st[m])%(L+1))
void init(){V=1;for(int m=0;m<4;m++){st[m]=V;V*=L+1;}U=calloc(4*V,sizeof(Q));fr=calloc(4*V,1);od=malloc(4*V*sizeof(int));no=0;
 for(int s=0;s<V;s++)for(int m=0;m<4;m++){int f=X(s,m)<L;for(int k=0;k<4;k++)if(k!=m&&(X(s,k)==0||X(s,k)==L))f=0;fr[4*s+m]=f;if(f)od[no++]=4*s+m;U[4*s+m]=(Q){{1,0,0,0}};}}
static inline double pl(int s,int m,int n){Q a=mul(U[4*s+m],U[4*(s+st[m])+n]),b=mul(U[4*s+n],U[4*(s+st[n])+m]);double d=0;for(int k=0;k<4;k++){double t=a.a[k]-b.a[k];d+=t*t;}return d/2;}
double act(){double t=0;for(int s=0;s<V;s++)for(int m=0;m<4;m++)if(X(s,m)<L)for(int n=m+1;n<4;n++)if(X(s,n)<L)t+=pl(s,m,n);return t;}
/* staple h unit, returns k */
static inline double staple(int l,Q*h){int s=l/4,mu=l&3;double S[4]={0,0,0,0};for(int n=0;n<4;n++)if(n!=mu){Q u=mul(mul(U[4*s+n],U[4*(s+st[n])+mu]),dg(U[4*(s+st[mu])+n]));int r=s-st[n];Q d=mul(mul(dg(U[4*r+n]),U[4*r+mu]),U[4*(r+st[mu])+n]);for(int k=0;k<4;k++)S[k]+=u.a[k]+d.a[k];}
 double k=0;for(int j=0;j<4;j++)k+=S[j]*S[j];k=sqrt(k);if(k>1e-12)for(int j=0;j<4;j++)h->a[j]=S[j]/k;return k;}
void sweep(double be,int over){for(int i=0;i<no;i++){Q h;double k=staple(od[i],&h);if(k<1e-12)continue;
 if(over){Q o=U[od[i]];double d=0;for(int j=0;j<4;j++)d+=o.a[j]*h.a[j];for(int j=0;j<4;j++)U[od[i]].a[j]=2*d*h.a[j]-o.a[j];}
 else{double al=be*k,la;for(;;){double r1=-log(rnd())/al,r2=-log(rnd())/al,cc=cos(6.283185307179586*rnd());la=r1*cc*cc+r2;double r=rnd();if(2*r*r<=2-la)break;}
  double x0=1-la,ct=2*rnd()-1,ph=6.283185307179586*rnd(),sr=sqrt(fmax(0,la*(2-la))),sn=sqrt(1-ct*ct);Q x={{x0,sr*sn*cos(ph),sr*sn*sin(ph),sr*ct}};U[od[i]]=mul(x,h);}}}
void cool(){for(int i=0;i<no;i++){Q h;double k=staple(od[i],&h);if(k>1e-12){Q o=U[od[i]];for(int j=0;j<4;j++)h.a[j]=o.a[j]+1.7*(h.a[j]-o.a[j]);double t=0;for(int j=0;j<4;j++)t+=h.a[j]*h.a[j];t=sqrt(t);for(int j=0;j<4;j++)U[od[i]].a[j]=h.a[j]/t;}}}
