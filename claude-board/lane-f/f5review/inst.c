#include "common.h"
/* inst L rho sweeps: exterior links = instanton of size rho centred in the box. Fill 1: start from the instanton. Fill 2: boundary in singular gauge, interior links 1. Relax both. Continuum: S(full instanton)=2pi^2=19.74 */
Q ex(double*w){double t=sqrt(w[1]*w[1]+w[2]*w[2]+w[3]*w[3]);double f=t>1e-14?sin(t)/t:1;return (Q){{cos(t),f*w[1],f*w[2],f*w[3]}};}
double rho;
Q link(double*x,int m){Q r={{1,0,0,0}};int N=40;for(int k=0;k<N;k++){double y[4];for(int j=0;j<4;j++)y[j]=x[j];y[m]+=(k+.5)/N;double r2=0;for(int j=0;j<4;j++)r2+=y[j]*y[j];Q e={{0,0,0,0}};e.a[m]=1;Q xb=dg(*(Q*)y);Q A=mul(xb,e);double w[4]={0,0,0,0};for(int j=1;j<4;j++)w[j]=A.a[j]/(r2+rho*rho)/N;r=mul(r,ex(w));}return r;}
int main(int c,char**v){L=atoi(v[1]);rho=atof(v[2]);int ns=atoi(v[3]);init();double cen=L/2.+1e-3;
 for(int fill=1;fill<=2;fill++){for(int s=0;s<V;s++)for(int m=0;m<4;m++)if(X(s,m)<L){double x[4];for(int k=0;k<4;k++)x[k]=X(s,k)-cen;Q u=link(x,m);
   if(fill==2){Q g=*(Q*)x;double y[4];for(int k=0;k<4;k++)y[k]=x[k];y[m]+=1;Q h=*(Q*)y;double a=0,b=0;for(int k=0;k<4;k++){a+=x[k]*x[k];b+=y[k]*y[k];}for(int k=0;k<4;k++){g.a[k]/=sqrt(a);h.a[k]/=sqrt(b);}u=mul(mul(g,u),dg(h));if(fr[4*s+m])u=(Q){{1,0,0,0}};}
   U[4*s+m]=u;}
  double S0=act(),S1=0;for(int i=0;i<ns;i++){cool();if(i==ns-101)S1=act();}
  /* charge: naive clover-free: sum over s of eps tr with plaquette imag parts */
  double q=0;for(int s=0;s<V;s++){int in=1;for(int k=0;k<4;k++)in&=X(s,k)<L;if(!in)continue;double F[4][4][4];for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Q p=mul(mul(U[4*s+m],U[4*(s+st[m])+n]),dg(mul(U[4*s+n],U[4*(s+st[n])+m])));for(int k=1;k<4;k++)F[m][n][k]=p.a[k];}
   for(int k=1;k<4;k++)q+=F[0][1][k]*F[2][3][k]-F[0][2][k]*F[1][3][k]+F[0][3][k]*F[1][2][k];}
  double mx=0;for(int s=0;s<V;s++)for(int m=0;m<4;m++)if(X(s,m)<L)for(int n=m+1;n<4;n++)if(X(s,n)<L){double t=pl(s,m,n);if(t>mx)mx=t;}
  printf("L %d rho %.2f fill %d: start %.4f relaxed %.5f (last100 change %.1e) naive Q %.3f max s_p %.3f\n",L,rho,fill,S0,act(),act()-S1,q*2/(2*M_PI*M_PI)/1.0,mx);}
}
