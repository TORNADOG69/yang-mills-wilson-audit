/* E34: wall = array of centre slices of instantons (half winding in every cell of side R), SU(2) Wilson, frozen slice w=0, free at w=D.
   usage: half min  R n rho D            energies of fillings (+ all), (- all), (alternating), and smoothed exterior action
          half mc beta R n rho D therm meas skip seed start(+1/-1/0 hot/2 alternating) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];}Q;static int L,D,R;static Q*U;static double beta;
static unsigned long long s[2];static double rn(){unsigned long long a=s[0],b=s[1];s[0]=b;a^=a<<23;s[1]=a^b^(a>>17)^(b>>26);return ((s[1]+b)>>11)*1.1102230246251565e-16;}
static inline Q mul(Q x,Q y){Q z;double*a=x.a,*b=y.a;z.a[0]=a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3];z.a[1]=a[0]*b[1]+a[1]*b[0]-a[2]*b[3]+a[3]*b[2];z.a[2]=a[0]*b[2]+a[2]*b[0]-a[3]*b[1]+a[1]*b[3];z.a[3]=a[0]*b[3]+a[3]*b[0]-a[1]*b[2]+a[2]*b[1];return z;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static Q nrm(Q x){double n=0;for(int i=0;i<4;i++)n+=x.a[i]*x.a[i];n=sqrt(n);for(int i=0;i<4;i++)x.a[i]/=n;return x;}
static inline Q ad(Q x,Q y){for(int i=0;i<4;i++)x.a[i]+=y.a[i];return x;}
static inline int id(int x,int y,int z,int w){return ((w*L+z)*L+y)*L+x;}
static int nb(int i,int m,int d){int c[4]={i%L,i/L%L,i/L/L%L,i/L/L/L};if(m<3)c[m]=(c[m]+d+L)%L;else c[3]+=d;return c[3]<0||c[3]>D?-1:id(c[0],c[1],c[2],c[3]);}
#define K(i,m) U[4*(i)+(m)]
static int *up,*dn;
static Q staple(int i,int m){Q S={{0,0,0,0}};int e=up[4*i+m];for(int n=0;n<4;n++)if(n!=m){int a=up[4*i+n],b=dn[4*i+n];
  if(a>=0)S=ad(S,mul(mul(K(e,n),dg(K(a,m))),dg(K(i,n))));
  if(b>=0){int be=up[4*b+m];S=ad(S,mul(mul(dg(K(be,n)),dg(K(b,m))),K(b,n)));}}return S;}
static double plq(int i,int m,int n){int a=up[4*i+m],b=up[4*i+n];if(a<0||b<0)return 0;return 1-mul(mul(K(i,m),K(a,n)),dg(mul(K(i,n),K(b,m)))).a[0];}
static double act(int wall){double S=0;int V=L*L*L*(D+1);for(int i=0;i<V;i++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){if(!wall&&i<L*L*L&&n<3)continue;S+=plq(i,m,n);}return S;}
static int dir(int i,int m){return up[4*i+m]>=0&&!(m<3&&i<L*L*L);}
static Q hb(double k){/* a0 ~ sqrt(1-a0^2) exp(k a0) */double a0;if(k<1e-9)k=1e-9;for(;;){double r1=rn()+1e-300,r2=rn(),r3=rn()+1e-300,c=cos(2*M_PI*r2);double l=-(log(r1)+c*c*log(r3))/(2*k);double r=rn();if(r*r<=1-l){a0=1-2*l;if(a0>=-1)break;}}
  double r=sqrt(fmax(0,1-a0*a0)),ct=2*rn()-1,st=sqrt(1-ct*ct),p=2*M_PI*rn();Q q={{a0,r*st*cos(p),r*st*sin(p),r*ct}};return q;}
static void sweep(int mode){/*0 heat bath,1 overrelax,2 cool*/int V=L*L*L*(D+1);for(int m=0;m<4;m++)for(int par=0;par<2;par++)for(int i=0;i<V;i++){if(((i%L+i/L%L+i/L/L%L+i/L/L/L)&1)!=par||!dir(i,m))continue;Q S=staple(i,m);double k=0;for(int j=0;j<4;j++)k+=S.a[j]*S.a[j];k=sqrt(k);if(k<1e-12)continue;Q v=dg(nrm(S));
   if(mode==0)K(i,m)=mul(hb(beta*k),v);else if(mode==1)K(i,m)=mul(mul(v,dg(K(i,m))),v);else K(i,m)=v;}}
static void flow(double eps){/* Euler step, plaquettes of the region only, every link moves (free faces) */int V=L*L*L*(D+1);Q*W=malloc(4*V*sizeof(Q));for(int i=0;i<V;i++)for(int m=0;m<4;m++){W[4*i+m]=K(i,m);if(up[4*i+m]<0)continue;Q P=mul(K(i,m),staple(i,m));double t[3],n=0;for(int j=0;j<3;j++){t[j]=-eps*P.a[j+1];n+=t[j]*t[j];}n=sqrt(n);double c=cos(n),q=n>1e-12?sin(n)/n:1;Q e={{c,q*t[0],q*t[1],q*t[2]}};W[4*i+m]=mul(e,K(i,m));}memcpy(U,W,4*V*sizeof(Q));free(W);}
static Q gg(double*x){double r=0;for(int j=0;j<4;j++)r+=x[j]*x[j];r=sqrt(r);Q q={{x[3]/r,x[0]/r,x[1]/r,x[2]/r}};return q;}
static Q link4(double*x,int m,double rho){/* path product of [g(y) g(y+dy)^+]^f, f = r^2/(r^2+rho^2) cut to 1 at R/2 */
  Q v={{1,0,0,0}};int N=40;for(int k=0;k<N;k++){double y[4],y1[4],yh[4];memcpy(y,x,32);memcpy(y1,x,32);memcpy(yh,x,32);y[m]+=(double)k/N+1e-9;y1[m]+=(k+1.)/N+1e-9;yh[m]+=(k+.5)/N;double r2=yh[0]*yh[0]+yh[1]*yh[1]+yh[2]*yh[2]+yh[3]*yh[3],h=R/2.;double u=fmax(0,1-r2/(h*h));double f=r2/(r2+rho*rho*u*u+1e-300);
   Q e=mul(gg(y),dg(gg(y1)));double w=acos(fmax(-1,fmin(1,e.a[0]))),s0=sin(w),sf=s0>1e-13?sin(f*w)/s0:f;e.a[0]=cos(f*w);for(int j=1;j<4;j++)e.a[j]*=sf;v=mul(v,e);}return v;}
static double SGN;static void setup(double rho,int mode){int V=L*L*L*(D+1);for(int i=0;i<V;i++){int c[4]={i%L,i/L%L,i/L/L%L,i/L/L/L};int cs=(c[0]/R+c[1]/R+c[2]/R)&1;for(int m=0;m<4;m++){Q one={{1,0,0,0}};K(i,m)=one;if(up[4*i+m]<0)continue;if(m<3&&c[m]%R==R-1)continue;double sg=mode==2?(cs?-1:1):mode;double x[4],y[4];for(int j=0;j<3;j++)x[j]=c[j]%R-(R-1)/2.;x[3]=c[3];double h=R/2.;if(m==3&&c[3]>=R/2+2)continue;
   /* sg=-1: time reflected */
   Q v;if(sg>0){memcpy(y,x,32);y[m]+=1;v=mul(mul(dg(gg(x)),link4(x,m,rho)),gg(y));}
   else{x[3]=-x[3];memcpy(y,x,32);if(m<3){y[m]+=1;v=mul(mul(dg(gg(x)),link4(x,m,rho)),gg(y));}else{y[3]-=1;v=dg(mul(mul(dg(gg(y)),link4(y,3,rho)),gg(x)));}}
   K(i,m)=v;(void)h;}}}
static void sig(double*o){/* per cell sum of B.E at the wall */int n=L/R;for(int k=0;k<n*n*n;k++)o[k]=0;for(int i=0;i<L*L*L;i++){double t=0;for(int m=0;m<3;m++){int j=(m+1)%3,k=(m+2)%3;double B[3]={0,0,0},E[3]={0,0,0};
   int ij=up[4*i+j],ik=up[4*i+k],dj=dn[4*i+j],dk=dn[4*i+k];Q p=mul(mul(K(i,j),K(ij,k)),dg(mul(K(i,k),K(ik,j))));for(int a=0;a<3;a++)B[a]+=p.a[a+1];
   int djk=up[4*dj+k];p=mul(mul(K(i,k),dg(K(djk,j))),mul(dg(K(dj,k)),K(dj,j)));for(int a=0;a<3;a++)B[a]+=p.a[a+1];
   int djdk=dn[4*dj+k];p=mul(mul(dg(K(dj,j)),dg(K(djdk,k))),mul(K(djdk,j),K(dk,k)));for(int a=0;a<3;a++)B[a]+=p.a[a+1];
   int dkj=up[4*dk+j];p=mul(mul(dg(K(dk,k)),K(dk,j)),mul(K(dkj,k),dg(K(i,j))));for(int a=0;a<3;a++)B[a]+=p.a[a+1];
   int w=up[4*i+3],im=up[4*i+m],dm=dn[4*i+m],wdm=up[4*dm+3];p=mul(mul(K(i,m),K(im,3)),dg(mul(K(i,3),K(w,m))));for(int a=0;a<3;a++)E[a]+=p.a[a+1];
   p=mul(mul(K(i,3),dg(K(wdm,m))),mul(dg(K(dm,3)),K(dm,m)));for(int a=0;a<3;a++)E[a]+=p.a[a+1];
   for(int a=0;a<3;a++)t+=B[a]*E[a]/8;}
  int c=(i%L)/R+n*((i/L%L)/R+n*((i/L/L%L)/R));o[c]+=t;}}
int main(int c,char**v){int mc=!strcmp(v[1],"mc");int o=mc?3:2;if(mc)beta=atof(v[2]);R=atoi(v[o]);int n=atoi(v[o+1]);double rho=atof(v[o+2]);D=atoi(v[o+3]);L=R*n;int V=L*L*L*(D+1);U=malloc(4*V*sizeof(Q));up=malloc(16*V);dn=malloc(16*V);for(int i=0;i<V;i++)for(int m=0;m<4;m++){up[4*i+m]=nb(i,m,1);dn[4*i+m]=nb(i,m,-1);}
 double*sg=malloc(n*n*n*8);
 if(!mc){for(int k=0;k<3;k++){int mode=k==0?1:k==1?-1:2;setup(rho,mode);double w=act(1)-act(0);double a=act(0);sig(sg);printf("fill %2d wall/cell %.3f start %.3f",mode,w/(n*n*n),a/(n*n*n));double b=0;for(int it=0;it<=4000;it++){if(it==100||it==1000||it==4000){b=act(0);sig(sg);printf(" | %d: %.4f sig %.3f %.3f",it,b/(n*n*n),sg[0],sg[1]);}sweep(2);}
   printf("\n   smoothed as an exterior (max over grid cells of side s, half-shifted): ");Q*sv=malloc(4*V*sizeof(Q));memcpy(sv,U,4*V*sizeof(Q));double tt=0,e=.0625;for(int q=2;q<=L&&q<=2*D&&L%q==0;q*=2){while(tt<q*q/16.-1e-9){flow(e);tt+=e;}double mx=0;for(int sh=0;sh<2;sh++){int nc=L/q;double*A=calloc(nc*nc*nc*(D/q+2),8);for(int i=0;i<V;i++){int x[4]={i%L,i/L%L,i/L/L%L,i/L/L/L};for(int j=0;j<3;j++)x[j]=((x[j]+sh*q/2)%L)/q;x[3]/=q;for(int m=0;m<4;m++)for(int l=m+1;l<4;l++)A[x[0]+nc*(x[1]+nc*(x[2]+nc*x[3]))]+=plq(i,m,l);}for(int j=0;j<nc*nc*nc*(D/q+2);j++)if(A[j]>mx)mx=A[j];free(A);}printf(" S_%d=%.3f",q,mx);}
   printf("\n");free(sv);}return 0;}
 int th=atoi(v[7]),me=atoi(v[8]),sk=atoi(v[9]);s[0]=atoi(v[10])*7919+12345;s[1]=987654321;for(int i=0;i<50;i++)rn();int st=atoi(v[11]);setup(rho,st==0?1:st);if(st==0)for(int i=0;i<V;i++)for(int m=0;m<4;m++)if(dir(i,m)){Q q;for(int j=0;j<4;j++)q.a[j]=rn()-.5;K(i,m)=nrm(q);}
 for(int t=0;t<th+me*sk;t++){sweep(0);sweep(1);sweep(1);if(t>=th&&(t-th)%sk==0){sig(sg);double M=0,A=0,s2=0;int N=n*n*n;for(int k=0;k<N;k++){int p=(k%n+k/n%n+k/n/n)&1;M+=sg[k];A+=p?-sg[k]:sg[k];s2+=sg[k]*sg[k];}printf("%.5f %.5f %.5f %.6f\n",M/N,A/N,s2/N,act(0)/N);}}
 return 0;}
