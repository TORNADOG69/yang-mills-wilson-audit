// Lane F, F4: interior response to an exterior constant 12-flux b (frozen cold boundary, box L^4, thermal inside).
// usage: resp group(2=SU2,1=U1) L beta bs2 seconds seed ; prints batches of the centred (L/2)x(L/2) 12-loop, averaged over central planes
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
typedef struct{double a[4];}Q;
static inline Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static unsigned long long z[2];static inline double rnd(){unsigned long long s1=z[0],s0=z[1];z[0]=s0;s1^=s1<<23;z[1]=s1^s0^(s1>>17)^(s0>>26);return ((z[1]+s0)>>11)*0x1.0p-53+0x1.0p-54;}
int L,V,st[4];Q*U;char*fr;
#define X(s,m) (((s)/st[m])%(L+1))
int main(int c,char**v){int g=atoi(v[1]);L=atoi(v[2]);double be=atof(v[3]),b=atof(v[4])/(L*L);double sec=atof(v[5]);z[0]=atoi(v[6])*2654435761ULL+1;z[1]=88172645463325252ULL;for(int i=0;i<50;i++)rnd();
 V=1;for(int m=0;m<4;m++){st[m]=V;V*=L+1;}U=calloc(4*V,sizeof(Q));fr=calloc(4*V,1);int*od=malloc(4*V*sizeof(int)),no=0;
 for(int s=0;s<V;s++)for(int m=0;m<4;m++){double t=m==1?b*(X(s,0)-L/2.):0;Q q={{cos(t),0,0,sin(t)}};U[4*s+m]=q;int f=X(s,m)<L;for(int k=0;k<4;k++)if(k!=m&&(X(s,k)==0||X(s,k)==L))f=0;fr[4*s+m]=f;if(f)od[no++]=4*s+m;}
 clock_t t0=clock();double bt=0;int bn=0,nb=0;double sum=0,sq=0;long sw=0;int m=L/2,lo=L/4;double plq=0;long np=0;
 while((double)(clock()-t0)/CLOCKS_PER_SEC<sec){int over=(sw%4)!=0;
  for(int i=0;i<no;i++){int s=od[i]/4,mu=od[i]&3;double S[4]={0,0,0,0};for(int n=0;n<4;n++)if(n!=mu){Q u=mul(mul(U[4*s+n],U[4*(s+st[n])+mu]),dg(U[4*(s+st[mu])+n]));int r=s-st[n];Q d=mul(mul(dg(U[4*r+n]),U[4*r+mu]),U[4*(r+st[mu])+n]);for(int k=0;k<4;k++)S[k]+=u.a[k]+d.a[k];}
   double k=0;for(int j=0;j<4;j++)k+=S[j]*S[j];k=sqrt(k);if(k<1e-12)continue;Q h;for(int j=0;j<4;j++)h.a[j]=S[j]/k;
   if(over){Q o=U[od[i]];double d=0;for(int j=0;j<4;j++)d+=o.a[j]*h.a[j];for(int j=0;j<4;j++)U[od[i]].a[j]=2*d*h.a[j]-o.a[j];}
   else if(g==2){double al=be*k,x0;for(;;){double r1=-log(rnd())/al,r2=-log(rnd())/al,cc=cos(6.283185307179586*rnd());double la=r1*cc*cc+r2;double r=rnd();if(2*r*r<=2-la){x0=1-la;break;}}
     double ct=2*rnd()-1,ph=6.283185307179586*rnd(),sr=sqrt(fmax(0,1-x0*x0)),sn=sqrt(1-ct*ct);Q x={{x0,sr*sn*cos(ph),sr*sn*sin(ph),sr*ct}};U[od[i]]=mul(x,h);}
   else {double al=be*k;/* U1: von Mises by Metropolis hits */double t=atan2(U[od[i]].a[3],U[od[i]].a[0]),t1=atan2(h.a[3],h.a[0]);for(int q=0;q<4;q++){double n=t+3.0/sqrt(1+al)*(2*rnd()-1);if(rnd()<exp(al*(cos(n-t1)-cos(t-t1))))t=n;}Q x={{cos(t),0,0,sin(t)}};U[od[i]]=x;}}
  sw++;if(sw<200||sw%4)continue;
  double w=0;int nw=0;for(int p=L/2-1;p<=L/2+1;p++)for(int q=L/2-1;q<=L/2+1;q++){int s=lo+lo*st[1]+p*st[2]+q*st[3];Q a={{1,0,0,0}},d={{1,0,0,0}};int r=s;for(int i=0;i<m;i++){a=mul(a,U[4*r]);r+=st[0];}for(int i=0;i<m;i++){a=mul(a,U[4*r+1]);r+=st[1];}r=s;for(int i=0;i<m;i++){d=mul(d,U[4*r+1]);r+=st[1];}for(int i=0;i<m;i++){d=mul(d,U[4*r]);r+=st[0];}Q e=mul(a,dg(d));w+=e.a[0];nw++;}
  bt+=w/nw;if(++bn==20){double y=bt/20;sum+=y;sq+=y*y;nb++;bt=0;bn=0;}}
 double av=sum/nb,er=sqrt((sq/nb-av*av)/(nb-1));printf("g %d L %d beta %.3f bs2 %.2f bm2 %.3f W %.5f %.5f sweeps %ld\n",g,L,be,b*L*L,b*m*m,av,er,sw);}
