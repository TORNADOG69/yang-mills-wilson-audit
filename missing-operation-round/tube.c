// SU(2) Wilson, periodic T x S^3 (optional center twist in planes 12 and 34). Mean total action S=sum_p (1/2)tr U_p.
// tube: args T X N beta sweeps seed twist(0/1, in the N x N plane); winding-loop correlator with lowest twisted momentum   density exp(beta*S). Kennedy-Pendleton heat bath + 1 overrelaxation.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef struct{float a,b,c,d;}Q;
static uint64_t s[2];static inline uint64_t rn(){uint64_t x=s[0],y=s[1];s[0]=y;x^=x<<23;s[1]=x^y^(x>>17)^(y>>26);return s[1]+y;}
static inline double u(){return ((rn()>>11)+.5)*(1.0/9007199254740992.0);}
static inline Q mul(Q p,Q q){return (Q){p.a*q.a-p.b*q.b-p.c*q.c-p.d*q.d,p.a*q.b+p.b*q.a+p.c*q.d-p.d*q.c,p.a*q.c-p.b*q.d+p.c*q.a+p.d*q.b,p.a*q.d+p.b*q.c-p.c*q.b+p.d*q.a};}
static inline Q cj(Q p){return (Q){p.a,-p.b,-p.c,-p.d};}
static double C[50][128];
int main(int c,char**v){int L[4]={atoi(v[1]),atoi(v[2]),atoi(v[3]),atoi(v[3])};double be=atof(v[4]);long N=atol(v[5]);s[0]=atol(v[6])*0x9E3779B97F4A7C15ULL+1;s[1]=~s[0]*0xBF58476D1CE4E5B9ULL;int tw=atoi(v[7]);for(int i=0;i<50;i++)rn();
 int V=L[0]*L[1]*L[2]*L[3];int(*up)[4]=malloc(V*16),(*dn)[4]=malloc(V*16);Q(*U)[4]=malloc(V*64);float(*sg)[4][4]=malloc(V*64);
 for(int i=0;i<V;i++){int x[4],k=i;for(int m=0;m<4;m++){x[m]=k%L[m];k/=L[m];}int st=1;for(int m=0;m<4;m++){up[i][m]=i+(x[m]==L[m]-1?-(L[m]-1)*st:st);dn[i][m]=i-(x[m]==0?-(L[m]-1)*st:st);st*=L[m];U[i][m]=(Q){1,0,0,0};}
  for(int m=0;m<4;m++)for(int n=0;n<4;n++)sg[i][m][n]=1; if(tw){if(x[2]==0&&x[3]==0)sg[i][2][3]=sg[i][3][2]=-1;}}
 if(be<1e-9)be=1e-9; double sum=0,sum2=0,bs=0;long nb=0,bl=N/50;if(bl<1)bl=1;double bm=0,b2=0;long cnt=0;long th=N/10+50;
 for(long t=-th;t<N;t++){
  for(int pass=0;pass<2;pass++)for(int i=0;i<V;i++)for(int m=0;m<4;m++){Q A={0,0,0,0};
    for(int n=0;n<4;n++)if(n!=m){int j=up[i][m],k=up[i][n],d=dn[i][n],e=dn[j][n];
      Q x=mul(mul(U[j][n],cj(U[k][m])),cj(U[i][n]));float g=sg[i][m][n];A.a+=g*x.a;A.b+=g*x.b;A.c+=g*x.c;A.d+=g*x.d;
      x=mul(mul(cj(U[e][n]),cj(U[d][m])),U[d][n]);g=sg[d][m][n];A.a+=g*x.a;A.b+=g*x.b;A.c+=g*x.c;A.d+=g*x.d;}
    float r=sqrtf(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);if(r<1e-6f){continue;}Q W={A.a/r,A.b/r,A.c/r,A.d/r};
    if(pass){U[i][m]=mul(mul(cj(W),cj(U[i][m])),cj(W));}
    else{double k=be*r,a0;if(k>1.5){double dd;do{double l1=log(u()),l3=log(u()),cs=cos(6.283185307179586*u());dd=-(l1+cs*cs*l3)/k;double w=u();if(w*w<=1-dd/2)break;}while(1);a0=1-dd;}
      else{do{a0=2*u()-1;}while(u()*exp(k)>exp(k*a0)*1.0||0|| (u()>sqrt(1-a0*a0)));}
      double rr=sqrt(fmax(0,1-a0*a0)),z=2*u()-1,ph=6.283185307179586*u(),q=rr*sqrt(1-z*z);Q X={a0,q*cos(ph),q*sin(ph),rr*z};U[i][m]=mul(X,cj(W));}
    Q*q=&U[i][m];float nn=1/sqrtf(q->a*q->a+q->b*q->b+q->c*q->c+q->d*q->d);q->a*=nn;q->b*=nn;q->c*=nn;q->d*=nn;}
  if(t<0)continue;
  int T=L[0],X=L[1],M=L[2];static double re[2][128],im[2][128];
  for(int p=0;p<2;p++)for(int tt=0;tt<T;tt++){re[p][tt]=im[p][tt]=0;for(int x1=0;x1<X;x1++)for(int y=0;y<M;y++){
     int w=p?3:2,o=p?2:3;int st[4]={1,L[0],L[0]*L[1],L[0]*L[1]*L[2]};int pos=tt+x1*st[1]+y*st[o];Q q={1,0,0,0};for(int k=0;k<M;k++){q=mul(q,U[pos][w]);pos=up[pos][w];}
     int yy=(y-1+M)%M;double ph=tw?M_PI*yy/M:0;re[p][tt]+=q.a*cos(ph);im[p][tt]+=q.a*sin(ph);}}
  cnt++;int bb=(cnt-1)/bl;if(bb<50){for(int p=0;p<2;p++)for(int d=0;d<=T/2;d++){double a=0;for(int tt=0;tt<T;tt++){int e=(tt+d)%T;a+=re[p][tt]*re[p][e]+im[p][tt]*im[p][e];}C[bb][d]+=a;}}
 }
 int T=L[0];double tot[128]={0};for(int b=0;b<50;b++)for(int d=0;d<=T/2;d++)tot[d]+=C[b][d];
 printf("%d %d %d %s %d ",L[0],L[1],L[2],v[4],tw);
 for(int d=0;d<T/2&&d<8;d++){double est[51];for(int b=0;b<=50;b++){double c0=tot[d]-(b<50?C[b][d]:0),c1=tot[d+1]-(b<50?C[b][d+1]:0);double r=c1/c0,lo=0,hi=20;
    for(int it=0;it<60;it++){double m=.5*(lo+hi);double f=cosh(m*(T/2.-d-1))/cosh(m*(T/2.-d));if(f>r)lo=m;else hi=m;}est[b]=.5*(lo+hi);}
   double e=0;for(int b=0;b<50;b++)e+=(est[b]-est[50])*(est[b]-est[50]);printf(" %.4f(%.4f)",est[50],sqrt(e*49/50));}
 printf("\n");}

