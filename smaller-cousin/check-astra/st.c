// generic: stiffness form on face angles, M = diag(b<c_p>) - b^2 <J_p J_q>, pinned links = 1. input: nl nf, then 4 ints per face (link index or -1), order U1 U2 U3^ U4^
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
typedef struct{double a,b,c,d;}Q;static uint64_t s[4];static inline uint64_t rl(uint64_t x,int k){return(x<<k)|(x>>(64-k));}
static inline double U(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return((r>>11)+.5)*0x1p-53;}
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q dg(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
int main(int c,char**v){FILE*f=fopen(v[1],"r");double b=atof(v[2]);long n=atol(v[3]);int seed=atoi(v[4]);int nl,nf;fscanf(f,"%d %d",&nl,&nf);int(*F)[4]=malloc(16*nf);int*deg=calloc(nl,4);int(*in)[6][2]=malloc(nl*48);
for(int p=0;p<nf;p++)for(int j=0;j<4;j++){fscanf(f,"%d",&F[p][j]);int l=F[p][j];if(l>=0){in[l][deg[l]][0]=p;in[l][deg[l]++][1]=j;}}
for(int i=0;i<4;i++)s[i]=(seed*7919ULL+i+1)*0x9e3779b97f4a7c15ULL^(0xbf58476d1ce4e5b9ULL*(i+3));for(int i=0;i<50;i++)U();
Q one={1,0,0,0},D={0,0,0,1};Q*u=malloc(nl*sizeof(Q));for(int i=0;i<nl;i++)u[i]=one;double*K=calloc((size_t)nf*nf,8),*J=malloc(8*nf);
for(long it=-n/10-20;it<n;it++){for(int rep=0;rep<2;rep++)for(int l=0;l<nl;l++){Q A={0,0,0,0};for(int k=0;k<deg[l];k++){int p=in[l][k][0],j=in[l][k][1];Q w=one;for(int m=1;m<4;m++){int jj=(j+m)%4,e=F[p][jj];if(e>=0)w=mul(w,jj>1?dg(u[e]):u[e]);}if(j>1)w=dg(w);A.a+=w.a;A.b+=w.b;A.c+=w.c;A.d+=w.d;}
 double r=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d),t=b*r,x0;if(t>1.7){double dl;do{double c2=cos(2*M_PI*U());dl=-(log(U())+log(U())*c2*c2)/t;}while(pow(U(),2)>1-dl/2);x0=1-dl;}else if(t<1e-9){do x0=2*U()-1;while(U()>sqrt(1-x0*x0));}else{do{double e=exp(-2*t);x0=1+log(e+U()*(1-e))/t;}while(U()>sqrt(fmax(0,1-x0*x0)));}
 double rr=sqrt(fmax(0,1-x0*x0)),z=2*U()-1,p=2*M_PI*U(),h=sqrt(1-z*z);Q w={x0,rr*h*cos(p),rr*h*sin(p),rr*z};if(r>1e-14){Q Ai=dg(A);Ai.a/=r;Ai.b/=r;Ai.c/=r;Ai.d/=r;u[l]=mul(w,Ai);}else u[l]=w;}
 if(it<0)continue;for(int p=0;p<nf;p++){Q w=one,y=one;int pin=0;for(int j=0;j<4;j++){int e=F[p][j];Q g=e>=0?(j>1?dg(u[e]):u[e]):one;w=mul(w,g);if(e==-1&&!pin){pin=1;y=mul(y,D);}y=mul(y,g);}J[p]=pin?b*y.a:0;if(pin)K[(size_t)p*nf+p]+=b*w.a;}
 // average over the 3 colour directions is not used; global conjugation is random through the updates
 for(int i=0;i<nf;i++)if(J[i]!=0)for(int j=0;j<nf;j++)K[(size_t)i*nf+j]-=J[i]*J[j];}
for(size_t i=0;i<(size_t)nf*nf;i++)K[i]/=n;f=fopen(v[5],"wb");fwrite(K,8,(size_t)nf*nf,f);fclose(f);}
