#include "common.h"
/* mem n beta theta sweeps : box side 2n, exterior flux theta/n^2; prints beta*E S, 1.5(E-V), and fraction of (12-plaq,time) with f_p>=b0/2, b0=theta0/n^2 */
int main(int c,char**v){int n=atoi(v[1]);L=2*n;double be=atof(v[2]),th=atof(v[3]),t0=atof(v[4]);int ns=atoi(v[5]);z[0]=1234567;z[1]=88172645463325252ULL;init();double b=th/(n*n),b0=t0/(n*n);
 for(int s=0;s<V;s++){double t=b*(X(s,0)-n);U[4*s+1]=(Q){{cos(t),0,0,sin(t)}};}
 double S0=act(),sm=0;long cnt=0,hit=0,ch=0;int m=0;
 for(int i=0;i<ns;i++){sweep(be,i%4!=0);if(i<ns/5)continue;sm+=act();m++;for(int s=0;s<V;s++){int in=1;for(int k=0;k<4;k++)in&=X(s,k)>=1&&X(s,k)<L-(k<2);if(!in)continue;cnt++;hit+=pl(s,0,1)>=b0*b0/8;}
  {int s=0;for(int k=0;k<4;k++)s+=n*st[k];ch+=pl(s,0,1)>=b0*b0/8;}}
 printf("n %d beta %g theta %g: beta(S_cl)=%.1f  beta(ES-S_cl)=%.1f  1.5(E-V)=%.1f  P(f>=b0/2): all int. plaq %.4f centre %.4f\n",n,be,th,be*S0,be*(sm/m-S0),1.5*(no-pow(2*n-1,4)),(double)hit/cnt,(double)ch/m);}
