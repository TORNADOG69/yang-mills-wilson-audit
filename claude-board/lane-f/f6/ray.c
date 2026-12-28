// Lane F, F6: Rayleigh upper bound on the relative gap of the single-link heat bath, 4D SU(2) Wilson, L^4 torus.
// g <= sum_e E Var_e(S) / Var(S), S = total action. Var_e(S) = k^2 (1 - 3m/a - m^2), a = beta k, m = I2(a)/I1(a). usage: ray L beta sec seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <time.h>
typedef struct{double a[4];}Q;
static inline Q mul(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static unsigned long long z[2];static inline double rnd(){unsigned long long s1=z[0],s0=z[1];z[0]=s0;s1^=s1<<23;z[1]=s1^s0^(s1>>17)^(s0>>26);return ((z[1]+s0)>>11)*0x1.0p-53+0x1.0p-54;}
int L,V;int*up,*dn;Q*U;
static double bes(double x,int n){double t=1,s;for(int i=1;i<=n;i++)t*=x/2/i;s=t;for(int k=1;k<200;k++){t*=x*x/4/k/(k+n);s+=t;if(t<1e-16*s)break;}return s;}
static void stap(int s,int m,double*S){for(int j=0;j<4;j++)S[j]=0;for(int n=0;n<4;n++)if(n!=m){Q u=mul(mul(U[4*s+n],U[4*up[4*s+n]+m]),dg(U[4*up[4*s+m]+n]));int r=dn[4*s+n];Q d=mul(mul(dg(U[4*r+n]),U[4*r+m]),U[4*up[4*r+m]+n]);for(int k=0;k<4;k++)S[k]+=u.a[k]+d.a[k];}}
int main(int c,char**v){L=atoi(v[1]);double be=atof(v[2]),sec=atof(v[3]);z[0]=atoi(v[4])*2654435761ULL+1;z[1]=88172645463325252ULL;for(int i=0;i<50;i++)rnd();
 V=L*L*L*L;up=malloc(4*V*sizeof(int));dn=malloc(4*V*sizeof(int));U=calloc(4*V,sizeof(Q));int st=1;for(int m=0;m<4;m++){for(int s=0;s<V;s++){int x=(s/st)%L;up[4*s+m]=s+(x==L-1?-(L-1)*st:st);dn[4*s+m]=s+(x==0?(L-1)*st:-st);}st*=L;}
 for(int i=0;i<4*V;i++)U[i].a[0]=1;clock_t t0=clock();long sw=0,n=0;double s1=0,s2=0,d1=0;double bs[64]={0},bq[64]={0},bd[64]={0};long bn[64]={0};
 while((double)(clock()-t0)/CLOCKS_PER_SEC<sec){int over=sw%2;double act=0,dir=0;
  for(int s=0;s<V;s++)for(int m=0;m<4;m++){double S[4];stap(s,m,S);double k=sqrt(S[0]*S[0]+S[1]*S[1]+S[2]*S[2]+S[3]*S[3]);if(k<1e-12)continue;Q h;for(int j=0;j<4;j++)h.a[j]=S[j]/k;Q*o=&U[4*s+m];
   if(over){double d=0;for(int j=0;j<4;j++)d+=o->a[j]*h.a[j];for(int j=0;j<4;j++)o->a[j]=2*d*h.a[j]-o->a[j];}
   else{double al=be*k,x0;if(al>1.5)for(;;){double r1=-log(rnd())/al,r2=-log(rnd())/al,cc=cos(6.283185307179586*rnd());double la=r1*cc*cc+r2,r=rnd();if(2*r*r<=2-la){x0=1-la;break;}}else for(;;){x0=2*rnd()-1;if(rnd()<exp(al*(x0-1))*sqrt(1-x0*x0))break;}
    double ct=2*rnd()-1,ph=6.283185307179586*rnd(),sr=sqrt(fmax(0,1-x0*x0)),sn=sqrt(1-ct*ct);Q x={{x0,sr*sn*cos(ph),sr*sn*sin(ph),sr*ct}};*o=mul(x,h);}}
  sw++;if(sw<150)continue;
  for(int s=0;s<V;s++)for(int m=0;m<4;m++){double S[4];stap(s,m,S);double k=sqrt(S[0]*S[0]+S[1]*S[1]+S[2]*S[2]+S[3]*S[3]),d=0;for(int j=0;j<4;j++)d+=U[4*s+m].a[j]*S[j];act-=d/4;if(sw%5==0){double a=be*k;double mm=a<1e-3?a/4:bes(a,2)/bes(a,1);dir+=k*k*(a<1e-3?.25:1-3*mm/a-mm*mm);}}
  int b=n%64;if(sw%5==0){bd[b]+=dir;}/* batches interleaved for dir, blocks for act below */
  s1+=act;s2+=act*act;if(sw%5==0)d1+=dir;n++;
 }
 long nd=0;for(long q=150;q<=sw;q++)if(q%5==0)nd++;double var=s2/n-(s1/n)*(s1/n);printf("L %d beta %.2f plaq %.5f  C=Var(S)/V %.4f  Dir/V %.4f  g<= %.4f  n %ld  L*(C=59)=%.0f L*(C=137)=%.0f\n",L,be,-s1/n/V/6,var/V,d1/nd/V,(d1/nd)/var,n,sqrt(59*var/(d1/nd)),sqrt(137*var/(d1/nd)));}
