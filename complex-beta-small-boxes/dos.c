// Histograms of S = sum over plaquettes of sign * (1/2 tr U_p)  [SU(2)]  or sign * cos(theta_p) [U(1)]
// on a periodic torus N0 x N1^3, weight exp(beta S). tw=1: center twist in the (0,1) plane.
// usage: dos group N0 N1 beta tw seed seconds outfile nblocks
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
typedef double D; static uint64_t s[4];
static inline uint64_t rl(uint64_t x,int k){return (x<<k)|(x>>(64-k));}
static inline uint64_t nx(){uint64_t r=rl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rl(s[3],45);return r;}
static inline D R(){return ((nx()>>11)+.5)*0x1p-53;}
static void seed(uint64_t z){for(int i=0;i<4;i++){z+=0x9e3779b97f4a7c15ULL;uint64_t x=z;x=(x^(x>>30))*0xbf58476d1ce4e5b9ULL;x=(x^(x>>27))*0x94d049bb133111ebULL;s[i]=x^(x>>31);}}
typedef struct{D a,b,c,d;} Q;
static inline Q mul(Q x,Q y){Q r={x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};return r;}
static inline Q cj(Q x){Q r={x.a,-x.b,-x.c,-x.d};return r;}
int L[4],V,*up,*dn; Q *U; D *sg; // sg[x*6+p]
static int pid(int m,int n){static const int t[4][4]={{0,0,1,2},{0,0,3,4},{1,3,0,5},{2,4,5,0}};return t[m][n];}
static inline Q sdot(Q x,D f){x.a*=f;x.b*=f;x.c*=f;x.d*=f;return x;}
static Q staple(int x,int m){Q A={0,0,0,0};
 for(int n=0;n<4;n++) if(n!=m){int p=pid(m,n),xm=up[4*x+m],xn=up[4*x+n],y=dn[4*x+n],ym=up[4*y+m];
  Q t=mul(mul(U[4*xm+n],cj(U[4*xn+m])),cj(U[4*x+n])); D f=sg[6*x+p]; A.a+=f*t.a;A.b+=f*t.b;A.c+=f*t.c;A.d+=f*t.d;
  t=mul(mul(cj(U[4*ym+n]),cj(U[4*y+m])),U[4*y+n]); f=sg[6*y+p]; A.a+=f*t.a;A.b+=f*t.b;A.c+=f*t.c;A.d+=f*t.d;}
 return A;} // weight exp(beta Re(U A))
int main(int c,char**v){int g=atoi(v[1]),N0=atoi(v[2]),N1=atoi(v[3]);D be=atof(v[4]);int tw=atoi(v[5]);seed(atoll(v[6]));D tmax=atof(v[7]);char*of=v[8];int nb=atoi(v[9]);
 L[0]=N0;L[1]=L[2]=L[3]=N1;V=N0*N1*N1*N1;up=malloc(16*V);dn=malloc(16*V);U=aligned_alloc(64,sizeof(Q)*4*V);sg=malloc(sizeof(D)*6*V);
 int st[4]={1,N0,N0*N1,N0*N1*N1};
 for(int x=0;x<V;x++){int q[4];for(int m=0;m<4;m++)q[m]=x/st[m]%L[m];for(int m=0;m<4;m++){up[4*x+m]=x+(((q[m]+1)%L[m])-q[m])*st[m];dn[4*x+m]=x+(((q[m]+L[m]-1)%L[m])-q[m])*st[m];}
  for(int p=0;p<6;p++)sg[6*x+p]=1; if(tw&&q[0]==0&&q[1]==0)sg[6*x+0]=-1;}
 for(int i=0;i<4*V;i++){Q o={1,0,0,0};U[i]=o;}
 int NP=6*V; D bw=.05; int nB=(int)(2*NP/bw)+2; D*h=calloc((size_t)nB*nb,sizeof(D));
 clock_t t0=clock(); long sw=0,therm=2000; int blk=0;
 while(1){ 
  for(int m=0;m<4;m++)for(int x=0;x<V;x++){ Q A=staple(x,m);
   if(g==2){ D k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d); Q W=sdot(cj(A),1/k); // maximizer
     int hb=(sw%2==0);
     if(hb){ D a=be*k,x0; while(1){D r1=R(),r2=R(),r3=R(),r4=R();D cc=cos(2*M_PI*r2);D l=-(log(r1)+cc*cc*log(r3))/(2*a); if(r4*r4<=1-l){x0=1-2*l;break;}}
      // KP: density sqrt(1-x^2) exp(a x)
      D r=sqrt(1-x0*x0),z=2*R()-1,ph=2*M_PI*R(),q=sqrt(1-z*z); Q X={x0,r*z,r*q*cos(ph),r*q*sin(ph)}; U[4*x+m]=mul(X,W);}
     else { Q o=U[4*x+m]; U[4*x+m]=mul(mul(W,cj(o)),W);} }
   else { // U(1): U=(cos,sin) in a,b
     D k=sqrt(A.a*A.a+A.b*A.b); D w=-atan2(A.b,A.a); D a=be*k,th;
     if(sw%2==0){ if(a<1e-6) th=2*M_PI*R()-M_PI; else { D ta=1+sqrt(1+4*a*a),rh=(ta-sqrt(2*ta))/(2*a),r=(1+rh*rh)/(2*rh); while(1){D z=cos(M_PI*R()),f=(1+r*z)/(r+z),cc=a*(r-f),u=R(); if(cc*(2-cc)-u>0||log(cc/u)+1-cc>=0){th=(R()<.5?-1:1)*acos(f>1?1:f<-1?-1:f);break;}}} th+=w; }
     else th=2*w-atan2(U[4*x+m].b,U[4*x+m].a);
     Q o={cos(th),sin(th),0,0};U[4*x+m]=o; } }
  sw++; 
  if(sw>therm){ D S=0; for(int x=0;x<V;x++)for(int m=0;m<4;m++)for(int n=m+1;n<4;n++){Q t=mul(mul(U[4*x+m],U[4*up[4*x+m]+n]),cj(mul(U[4*x+n],U[4*up[4*x+n]+m])));S+=sg[6*x+pid(m,n)]*t.a;}
   int b=(int)((S+NP)/bw); D el=(D)(clock()-t0)/CLOCKS_PER_SEC; blk=(int)(el/tmax*nb); if(blk>=nb)break; h[(size_t)blk*nB+b]+=1; }
  if(sw%200==0) for(int i=0;i<4*V;i++){Q*q=U+i;D n=1/sqrt(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);*q=sdot(*q,n);} }
 FILE*f=fopen(of,"wb"); D hd[4]={NP,bw,nB,nb}; fwrite(hd,8,4,f); fwrite(h,8,(size_t)nB*nb,f); fclose(f); printf("%s sweeps %ld\n",of,sw); }
