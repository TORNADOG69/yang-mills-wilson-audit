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

#define NOB 7
static Q loop(Q*U,int s,int m,int n,int a){Q w={{1,0,0,0}};int x=s;for(int i=0;i<a;i++){w=mul(w,LK(U,x,m));x=F(x,m);}for(int i=0;i<a;i++){w=mul(w,LK(U,x,n));x=F(x,n);}
 for(int i=0;i<a;i++){x=B(x,m);w=mul(w,dg(LK(U,x,m)));}for(int i=0;i<a;i++){x=B(x,n);w=mul(w,dg(LK(U,x,n)));}return w;}
static void meas(Q*U,double*o){ // obs: 0 P, 1 Sh, 2 T2, 3 S2, 4 T4, 5 S4, 6 C2
 memset(o,0,sizeof(double)*NOB*L); double cnt[NOB]; memset(cnt,0,sizeof cnt);
 for(int s=0;s<NS;s++){int t=co(s,0);
  for(int m=1;m<4;m++)for(int n=m+1;n<4;n++){Q p=loop(U,s,m,n,1);o[t]+=p.a[0];if(t==0)cnt[0]++;
   if(m==1&&n==2){o[L+t]+=p.a[0];} if(m==1&&n==3){o[L+t]-=p.a[0];}
   int om=co(s,m)&1,on=co(s,n)&1;
   if(om&&on){Q w=loop(U,s,m,n,2);o[2*L+t]+=w.a[0];o[3*L+t]+=(w.a[0]>0?1:-1);if(t==0)cnt[2]++;
     if(co(s,m)%4==1&&co(s,n)%4==1){Q v=loop(U,s,m,n,4);o[4*L+t]+=v.a[0];o[5*L+t]+=(v.a[0]>0?1:-1);if(t==0)cnt[4]++;}}
   if(!om&&!on){Q w=loop(U,s,m,n,2);o[6*L+t]+=w.a[0];if(t==0)cnt[6]++;}}}
 cnt[1]=cnt[0]/3;cnt[3]=cnt[2];cnt[5]=cnt[4];
 for(int ob=0;ob<NOB;ob++)for(int t=0;t<L;t++)o[ob*L+t]/=cnt[ob];}
static void putv(FILE*f,const char*tag,double*x,int n){fprintf(f,"%s",tag);for(int i=0;i<n;i++)fprintf(f," %.8g",x[i]);fprintf(f,"\n");}
int main(int argc,char**argv){L=atoi(argv[1]);beta=atof(argv[2]);int nV=atoi(argv[3]);rs=88172645463325252ULL^(unsigned long long)atoll(argv[4])*2654435761ULL;for(int i=0;i<50;i++)nx();
 const char*state=argv[5];FILE*out=fopen(argv[6],"a");int nb=atoi(argv[7]),ns=atoi(argv[8]),gap=atoi(argv[9]);
 NS=L*L*L*L;SH=malloc(sizeof(int)*NS*8);for(int s=0;s<NS;s++)for(int k=0;k<4;k++){F(s,k)=sh(s,k,1);B(s,k)=sh(s,k,-1);}
 size_t SZ=sizeof(Q)*NS*4; Q*M=malloc(SZ),*V=malloc(SZ),*R[4]; for(int i=0;i<4;i++)R[i]=malloc(SZ);
 FILE*st=fopen(state,"rb"); if(st&&fread(M,SZ,1,st)==1){fread(&rs,sizeof rs,1,st);fclose(st);} else { if(st)fclose(st); for(int i=0;i<NS*4;i++){M[i].a[0]=1;M[i].a[1]=M[i].a[2]=M[i].a[3]=0;} for(int t=0;t<400;t++)sfree(M);}
 int K=NOB*L; double *o=malloc(sizeof(double)*K), *m[4], *A[4]; for(int i=0;i<4;i++){m[i]=malloc(sizeof(double)*K);A[i]=malloc(sizeof(double)*NOB*L);}
 double *bw=malloc(sizeof(double)*NOB*3);
 for(int iv=0;iv<nV;iv++){
  for(int t=0;t<gap;t++)sfree(M);
  meas(M,o); putv(out,"F",o,K);
  getV(M,V); memcpy(R[0],M,SZ); randcons(R[1],V); randcons(R[3],V);
  for(int s=0;s<NS;s++)for(int mu=0;mu<4;mu++)if(!(co(s,mu)&1)){Q one={{1,0,0,0}};LK(R[2],s,mu)=one;LK(R[2],F(s,mu),mu)=LK(V,s,mu);}
  memset(bw,0,sizeof(double)*NOB*3);
  for(int r=1;r<4;r++)for(int t=0;t<nb;t++){scond(R[r],V); if(r==1&&(t%5==4)){meas(R[1],o);for(int ob=0;ob<NOB;ob++){double x=0;for(int tt=0;tt<L;tt++)x+=o[ob*L+tt]/L;bw[ob*3+(t*3)/nb]+=x/(nb/15.0);}}}
  putv(out,"W",bw,NOB*3);
  for(int r=0;r<4;r++){memset(m[r],0,sizeof(double)*K);memset(A[r],0,sizeof(double)*K);}
  for(int k=0;k<ns;k++)for(int r=0;r<4;r++){scond(R[r],V);meas(R[r],o);for(int i=0;i<K;i++)m[r][i]+=o[i]/ns;
    for(int ob=0;ob<NOB;ob++)for(int t=0;t<L;t++)for(int d=0;d<=L/2;d++){} // placeholder
    for(int ob=0;ob<NOB;ob++)for(int t=0;t<L;t++){ /* A[r][ob*L + d] for even and odd t stored as two halves of d */ }
    for(int ob=0;ob<NOB;ob++)for(int par=0;par<2;par++)for(int d=0;d<L/2;d++){double x=0;for(int t=par;t<L;t+=2)x+=o[ob*L+t]*o[ob*L+(t+d)%L];A[r][ob*L+par*(L/2)+d]+=x/(L/2)/ns;}}
  for(int r=0;r<4;r++){char tg[4];sprintf(tg,"M%d",r);putv(out,tg,m[r],K);sprintf(tg,"A%d",r);putv(out,tg,A[r],K);}
  fflush(out);
  st=fopen(state,"wb");fwrite(M,SZ,1,st);fwrite(&rs,sizeof rs,1,st);fclose(st);}
 return 0;}
