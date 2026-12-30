// SU(2) Wilson heat bath + overrelaxation on l^3 x t with temporal Z2 twist k=(k1,k2,k3); writes S=sum (1/2)tr U_p (twist signs included)
// usage: hb l t k1 k2 k3 beta ntherm nmeas seed outfile
// compile: gcc -O3 -march=native -ffast-math -o hb su2_twisted_heatbath_20261230.c -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q dag(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline double u(){return((nx()>>11)+.5)*(1./9007199254740992.);}
int N,D[4],*nb[4][2],*co[4];Q*U;int k[4];
static inline double sg(int x,int m,int n){ // twist sign of plaquette (m,n) at base x
  if(m>n){int q=m;m=n;n=q;} return (m==0&&k[n]&&co[0][x]==0&&co[n][x]==0)?-1.:1.;}
static Q rnd(double b){ // density exp(b a0) on SU(2)
  double a0; if(b<1.2){do{a0=2*u()-1;}while(sqrt(1-a0*a0)*exp(b*(a0-1))<u());}
  else for(;;){double r1=u(),r2=u(),r3=u(),c=cos(2*M_PI*r2);double l2=-(log(r1)+c*c*log(r3))/b;if(l2>2)continue;double r=u();if(r*r<=1-.5*l2){a0=1-l2;break;}}
  double r=sqrt(1-a0*a0),z=2*u()-1,p=2*M_PI*u(),q=sqrt(1-z*z);Q o={a0,r*z,r*q*cos(p),r*q*sin(p)};return o;}
static Q staple(int x,int m){Q S={0,0,0,0};for(int n=0;n<4;n++)if(n!=m){
  int xm=nb[m][0][x],xn=nb[n][0][x],xd=nb[n][1][x];
  Q A=mul(mul(U[4*xm+n],dag(U[4*xn+m])),dag(U[4*x+n]));double e=sg(x,m,n);
  Q B=mul(mul(dag(U[4*nb[m][0][xd]+n]),dag(U[4*xd+m])),U[4*xd+n]);double f=sg(xd,m,n);
  S.a+=e*A.a+f*B.a;S.b+=e*A.b+f*B.b;S.c+=e*A.c+f*B.c;S.d+=e*A.d+f*B.d;}return S;}
int main(int c,char**v){int l=atoi(v[1]);if(l<2||atoi(v[2])<2){fprintf(stderr,"extents must be >= 2\n");return 1;}D[0]=atoi(v[2]);D[1]=D[2]=D[3]=l;for(int i=1;i<4;i++)k[i]=atoi(v[2+i]);double be=atof(v[6]);int nt=atoi(v[7]),nm=atoi(v[8]);uint64_t sd=atoll(v[9]);
 for(int i=0;i<4;i++){sd+=0x9e3779b97f4a7c15ULL;uint64_t z=sd;z=(z^(z>>30))*0xbf58476d1ce4e5b9ULL;z=(z^(z>>27))*0x94d049bb133111ebULL;s[i]=z^(z>>31);}
 N=D[0]*l*l*l;U=malloc(4*N*sizeof(Q));for(int m=0;m<4;m++){co[m]=malloc(N*4);nb[m][0]=malloc(N*4);nb[m][1]=malloc(N*4);}
 for(int x=0;x<N;x++){int y=x,cc[4];for(int m=0;m<4;m++){cc[m]=y%D[m];y/=D[m];co[m][x]=cc[m];}
  for(int m=0;m<4;m++)for(int d=0;d<2;d++){int q[4]={cc[0],cc[1],cc[2],cc[3]};q[m]=(q[m]+(d?D[m]-1:1))%D[m];nb[m][d][x]=q[0]+D[0]*(q[1]+D[1]*(q[2]+D[2]*q[3]));}}
 for(int i=0;i<4*N;i++){Q o={1,0,0,0};U[i]=o;}
 FILE*f=fopen(v[10],"wb");
 // all extents must be >= 2 (checked at start)
 for(int it=0;it<nt+nm;it++){
  for(int x=0;x<N;x++)for(int m=0;m<4;m++){Q S=staple(x,m);double n=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);if(n<1e-12){U[4*x+m]=rnd(0);continue;}
   Q w={S.a/n,S.b/n,S.c/n,S.d/n};U[4*x+m]=mul(rnd(be*n),dag(w));}
  for(int r=0;r<2;r++)for(int x=0;x<N;x++)for(int m=0;m<4;m++){Q S=staple(x,m);double n=sqrt(S.a*S.a+S.b*S.b+S.c*S.c+S.d*S.d);if(n<1e-12)continue;Q w={S.a/n,-S.b/n,-S.c/n,-S.d/n};U[4*x+m]=mul(mul(w,dag(U[4*x+m])),w);}
  if(it%200==0)for(int i=0;i<4*N;i++){Q q=U[i];double n=1/sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);U[i].a*=n;U[i].b*=n;U[i].c*=n;U[i].d*=n;}
  if(it>=nt){double T=0;for(int x=0;x<N;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++)T+=sg(x,m,n)*mul(mul(U[4*x+m],U[4*nb[m][0][x]+n]),mul(dag(U[4*nb[n][0][x]+m]),dag(U[4*x+n]))).a;float o=T;fwrite(&o,4,1,f);}
 }fclose(f);return 0;}
