// B95 two-replica conditional correlator, see PLAN.md. usage: rep L beta nV seed mode outfile   mode 0: U'=constrained replica, 1: U'=independent free chain (identity check)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef struct{double a[4];}Q;
static int L,NS; static double beta; static unsigned long long rs;
static inline unsigned long long nx(){rs^=rs<<13;rs^=rs>>7;rs^=rs<<17;return rs;}
static inline double ru(){return ((nx()>>11)+.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q x,Q y){Q z;z.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];z.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];z.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];z.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return z;}
static inline Q dg(Q x){x.a[1]=-x.a[1];x.a[2]=-x.a[2];x.a[3]=-x.a[3];return x;}
static Q rq(){double y[4],n=0;for(;;){n=0;for(int i=0;i<4;i++){y[i]=2*ru()-1;n+=y[i]*y[i];}if(n<1&&n>1e-6)break;}Q q;n=sqrt(n);for(int i=0;i<4;i++)q.a[i]=y[i]/n;return q;}
static int co(int s,int k){for(int i=3;i>k;i--)s/=L;return s%L;}
static int sh(int s,int k,int d){int c[4],t=s;for(int i=3;i>=0;i--){c[i]=t%L;t/=L;}c[k]=(c[k]+d+L)%L;return ((c[0]*L+c[1])*L+c[2])*L+c[3];}
static int *SH;
#define F(s,k) SH[(s)*8+(k)]
#define B(s,k) SH[(s)*8+4+(k)]
#define LK(U,s,m) U[(s)*4+(m)]
static Q stap(Q*U,int s,int m){Q W={{0,0,0,0}};int sm=F(s,m);for(int n=0;n<4;n++)if(n!=m){int sn=F(s,n);Q t=mul(LK(U,sm,n),mul(dg(LK(U,sn,m)),dg(LK(U,s,n))));int b=B(s,n),bm=F(b,m);Q u=mul(dg(LK(U,bm,n)),mul(dg(LK(U,b,m)),LK(U,b,n)));for(int i=0;i<4;i++)W.a[i]+=t.a[i]+u.a[i];}return W;}
// sample U with density exp(beta <U,v>) on S^3; v not normalised
static Q hb(Q v){double k=sqrt(v.a[0]*v.a[0]+v.a[1]*v.a[1]+v.a[2]*v.a[2]+v.a[3]*v.a[3]);Q n;for(int i=0;i<4;i++)n.a[i]=v.a[i]/k;if(beta*k<1e-12){return rq();}
 double a=beta*k,e=exp(-2*a),x;for(;;){x=1+log(e+ru()*(1-e))/a;double t=ru();if(t*t<=1-x*x)break;}
 double s=sqrt(fmax(0,1-x*x)),ct=2*ru()-1,f=2*M_PI*ru(),q=sqrt(1-ct*ct);Q X={{x,s*ct,s*q*cos(f),s*q*sin(f)}};return mul(X,n);}
static void sfree(Q*U){for(int s=0;s<NS;s++)for(int m=0;m<4;m++){LK(U,s,m)=hb(dg(stap(U,s,m)));}}
static void scond0(Q*U,Q*V);static void sflip(Q*U);
static void scond(Q*U,Q*V){scond0(U,V);sflip(U);}
static void scond0(Q*U,Q*V){for(int s=0;s<NS;s++)for(int m=0;m<4;m++)if(!(co(s,m)&1)){int s2=F(s,m);Q W1=stap(U,s,m),W2=stap(U,s2,m);Q t=mul(LK(V,s,m),W2),v=dg(W1);for(int i=0;i<4;i++)v.a[i]+=t.a[i];
   LK(U,s,m)=hb(v);LK(U,s2,m)=mul(dg(LK(U,s,m)),LK(V,s,m));}}
// exact V-preserving Z2 move: flip both links of a pair (U1,U2) -> (-U1,-U2); Metropolis with dS = -2 beta [(U1 W1)_0 + (U2 W2)_0]
static long nacc=0,ntry=0;
static inline double re(Q x,Q w){Q p=mul(x,w);return p.a[0];}
static void sflip(Q*U){for(int s=0;s<NS;s++)for(int m=0;m<4;m++)if(!(co(s,m)&1)){int s2=F(s,m);double E=re(LK(U,s,m),stap(U,s,m))+re(LK(U,s2,m),stap(U,s2,m));ntry++;
   if(E<0||ru()<exp(-2*beta*E)){nacc++;for(int i=0;i<4;i++){LK(U,s,m).a[i]=-LK(U,s,m).a[i];LK(U,s2,m).a[i]=-LK(U,s2,m).a[i];}}}}
static void getV(Q*U,Q*V){for(int s=0;s<NS;s++)for(int m=0;m<4;m++)if(!(co(s,m)&1))LK(V,s,m)=mul(LK(U,s,m),LK(U,F(s,m),m));}
static void randcons(Q*U,Q*V){for(int s=0;s<NS;s++)for(int m=0;m<4;m++)if(!(co(s,m)&1)){LK(U,s,m)=rq();LK(U,F(s,m),m)=mul(dg(LK(U,s,m)),LK(V,s,m));}}


// B96: bracket. Per V: replica A = exact U (continued), B = started FROM U (correlated, equilibrated), C = fresh Haar V-consistent start.
// All run NSW constrained sweeps; measurements binned in sweep windows. Observables per slice on APE-smeared spatial links (5 steps, alpha .5):
// 0 Ps smeared spatial plaquette, 1 T2s smeared 2x2 loop (odd offset), 2 S2s sign of it, 3 P unsmeared plaquette.
#define NOB 4
static Q *SM,*SM2;
static Q loop(Q*U,int s,int m,int n,int a){Q w={{1,0,0,0}};int x=s;for(int i=0;i<a;i++){w=mul(w,LK(U,x,m));x=F(x,m);}for(int i=0;i<a;i++){w=mul(w,LK(U,x,n));x=F(x,n);}
 for(int i=0;i<a;i++){x=B(x,m);w=mul(w,dg(LK(U,x,m)));}for(int i=0;i<a;i++){x=B(x,n);w=mul(w,dg(LK(U,x,n)));}return w;}
static void smear(Q*U){memcpy(SM,U,sizeof(Q)*NS*4);for(int it=0;it<5;it++){memcpy(SM2,SM,sizeof(Q)*NS*4);
 for(int s=0;s<NS;s++)for(int m=1;m<4;m++){Q W={{0,0,0,0}};int sm=F(s,m);for(int n=1;n<4;n++)if(n!=m){int sn=F(s,n);Q t=mul(LK(SM2,s,n),mul(LK(SM2,sn,m),dg(LK(SM2,sm,n))));int b=B(s,n),bm=F(b,m);Q u=mul(dg(LK(SM2,b,n)),mul(LK(SM2,b,m),LK(SM2,bm,n)));for(int i=0;i<4;i++)W.a[i]+=t.a[i]+u.a[i];}
  Q x=LK(SM2,s,m);double nn=0;for(int i=0;i<4;i++){x.a[i]=.5*x.a[i]+.5/4*W.a[i];nn+=x.a[i]*x.a[i];}nn=sqrt(nn);for(int i=0;i<4;i++)x.a[i]/=nn;LK(SM,s,m)=x;}}}
static void meas(Q*U,double*o){memset(o,0,sizeof(double)*NOB*L);smear(U);double c0=0,c1=0;
 for(int s=0;s<NS;s++){int t=co(s,0);for(int m=1;m<4;m++)for(int n=m+1;n<4;n++){Q p=loop(SM,s,m,n,1);o[t]+=p.a[0];Q q=loop(U,s,m,n,1);o[3*L+t]+=q.a[0];if(t==0)c0++;
   if((co(s,m)&1)&&(co(s,n)&1)){Q w=loop(SM,s,m,n,2);o[L+t]+=w.a[0];o[2*L+t]+=(w.a[0]>0?1:-1);if(t==0)c1++;}}}
 for(int t=0;t<L;t++){o[t]/=c0;o[3*L+t]/=c0;o[L+t]/=c1;o[2*L+t]/=c1;}}
static void putv(FILE*f,const char*tag,double*x,int n){fprintf(f,"%s",tag);for(int i=0;i<n;i++)fprintf(f," %.8g",x[i]);fprintf(f,"\n");}
#define NW 5
static const int WE[NW+1]={0,50,150,350,750,1500};
int main(int argc,char**argv){L=atoi(argv[1]);beta=atof(argv[2]);int nV=atoi(argv[3]);rs=88172645463325252ULL^(unsigned long long)atoll(argv[4])*2654435761ULL;for(int i=0;i<50;i++)nx();
 const char*state=argv[5];FILE*out=fopen(argv[6],"a");int gap=atoi(argv[7]);int nsw=WE[NW];
 NS=L*L*L*L;SH=malloc(sizeof(int)*NS*8);for(int s=0;s<NS;s++)for(int k=0;k<4;k++){F(s,k)=sh(s,k,1);B(s,k)=sh(s,k,-1);}
 size_t SZ=sizeof(Q)*NS*4;SM=malloc(SZ);SM2=malloc(SZ);Q*M=malloc(SZ),*V=malloc(SZ),*R[3];for(int i=0;i<3;i++)R[i]=malloc(SZ);
 FILE*st=fopen(state,"rb");if(st&&fread(M,SZ,1,st)==1){if(fread(&rs,sizeof rs,1,st)){};fclose(st);}else{if(st)fclose(st);for(int i=0;i<NS*4;i++){M[i].a[0]=1;M[i].a[1]=M[i].a[2]=M[i].a[3]=0;}for(int t=0;t<400;t++)sfree(M);}
 int K=NOB*L,H=L/2;double*o=malloc(sizeof(double)*K);
 double *m=calloc(3*NW*K,sizeof(double)),*A=calloc(3*NW*NOB*2*H,sizeof(double));int cntw[NW];
 for(int iv=0;iv<nV;iv++){for(int t=0;t<gap;t++)sfree(M);meas(M,o);putv(out,"F",o,K);
  getV(M,V);memcpy(R[0],M,SZ);memcpy(R[1],M,SZ);randcons(R[2],V);memset(m,0,sizeof(double)*3*NW*K);memset(A,0,sizeof(double)*3*NW*NOB*2*H);memset(cntw,0,sizeof cntw);
  int w=0;for(int k=0;k<nsw;k++){while(k>=WE[w+1])w++;cntw[w]++;
   for(int r=0;r<3;r++){scond0(R[r],V);if(k%5==4){meas(R[r],o);for(int i=0;i<K;i++)m[(r*NW+w)*K+i]+=o[i];
     for(int ob=0;ob<NOB;ob++)for(int par=0;par<2;par++)for(int d=0;d<H;d++){double x=0;for(int t=par;t<L;t+=2)x+=o[ob*L+t]*o[ob*L+(t+d)%L];A[((r*NW+w)*NOB+ob)*2*H+par*H+d]+=x/H;}}}}
  for(int r=0;r<3;r++)for(int w2=0;w2<NW;w2++){double n=cntw[w2]/5.0;for(int i=0;i<K;i++)m[(r*NW+w2)*K+i]/=n;for(int i=0;i<NOB*2*H;i++)A[(r*NW+w2)*NOB*2*H+i]/=n;
   char tg[8];sprintf(tg,"M%d_%d",r,w2);putv(out,tg,m+(r*NW+w2)*K,K);sprintf(tg,"A%d_%d",r,w2);putv(out,tg,A+(r*NW+w2)*NOB*2*H,NOB*2*H);}
  fflush(out);st=fopen(state,"wb");fwrite(M,SZ,1,st);fwrite(&rs,sizeof rs,1,st);fclose(st);}
 return 0;}
