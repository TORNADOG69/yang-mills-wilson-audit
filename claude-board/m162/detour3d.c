/* M162 sanity (N): 3D periodic SU(2) Wilson measure at beta (the spatial measure mu of Dot's transfer, S = beta sum_p (1 - tr U_p / 2)).
   Measures E_mu[chi_{1/2}(W)^2] - 1 = E_mu[chi_1(W)] (adjoint character) for
   (a) straight winding lines of length L along axis 0, and (b) "detoured" winding paths: run on line (y,z) and, for a segment of k links
   (k = 1..L-1) starting at x0, on the adjacent line (y+1,z), with two transverse rungs (length L+2). Averaged over all positions/starts.
   Usage: detour3d L0 L1 L2 beta therm sweeps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef struct { double a[4]; } Q;
static Q qm(Q x,Q y){Q r;r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0];return r;}
static Q qc(Q x){Q r={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}};return r;}
static unsigned long long s[4];static unsigned long long rotl(unsigned long long x,int k){return (x<<k)|(x>>(64-k));}
static unsigned long long nxt(void){unsigned long long r=rotl(s[1]*5,7)*9,t=s[1]<<17;s[2]^=s[0];s[3]^=s[1];s[1]^=s[2];s[0]^=s[3];s[2]^=t;s[3]=rotl(s[3],45);return r;}
static double uni(void){return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0);}
static double gauss(void){double u=uni(),v=uni();return sqrt(-2*log(u))*cos(2*M_PI*v);}
static Q haar(void){Q r;double n=0;for(int i=0;i<4;i++){r.a[i]=gauss();n+=r.a[i]*r.a[i];}n=sqrt(n);for(int i=0;i<4;i++)r.a[i]/=n;return r;}
static Q sampleX(double al){ /* density ~ exp(al x0) on S^3 (Haar) */
 for(;;){ double x0; if(al<1.0){ Q h=haar(); if(uni()<exp(al*(h.a[0]-1))) return h; else continue; }
  double r1=uni(),r2=uni(),r3=uni(),c=cos(2*M_PI*r2); double l2=-(log(r1)+c*c*log(r3))/(2*al); double r4=uni(); if(r4*r4>1-l2) continue; x0=1-2*l2;
  double n[3],nn=0;for(int i=0;i<3;i++){n[i]=gauss();nn+=n[i]*n[i];}nn=sqrt(nn);double sn=sqrt(fmax(0,1-x0*x0));Q r={{x0,sn*n[0]/nn,sn*n[1]/nn,sn*n[2]/nn}};return r;}}
static int Ls[3]; static Q *U; static double beta;
static int site(int x,int y,int z){x=(x%Ls[0]+Ls[0])%Ls[0];y=(y%Ls[1]+Ls[1])%Ls[1];z=(z%Ls[2]+Ls[2])%Ls[2];return (x*Ls[1]+y)*Ls[2]+z;}
static int crd[3];
static Q *L(int x,int y,int z,int mu){return &U[site(x,y,z)*3+mu];}
static Q link(int *p,int mu,int d){ /* link from p in direction mu (d=+1) or from p-mu reversed (d=-1); moves p */
 if(d>0){Q u=*L(p[0],p[1],p[2],mu); p[mu]++; return u;} p[mu]--; return qc(*L(p[0],p[1],p[2],mu)); }
static void update(int x,int y,int z,int mu){ Q W={{0,0,0,0}};
 for(int nu=0;nu<3;nu++){ if(nu==mu) continue; int p[3];
  /* forward staple: U_nu(x+mu) U_mu(x+nu)^+ U_nu(x)^+ */
  p[0]=x;p[1]=y;p[2]=z;p[mu]++; Q a=link(p,nu,1); Q b=link(p,mu,-1); Q c=link(p,nu,-1); Q t=qm(qm(a,b),c); for(int i=0;i<4;i++)W.a[i]+=t.a[i];
  p[0]=x;p[1]=y;p[2]=z;p[mu]++; a=link(p,nu,-1); b=link(p,mu,-1); c=link(p,nu,1); t=qm(qm(a,b),c); for(int i=0;i<4;i++)W.a[i]+=t.a[i]; }
 double k=sqrt(W.a[0]*W.a[0]+W.a[1]*W.a[1]+W.a[2]*W.a[2]+W.a[3]*W.a[3]); Q Wh; for(int i=0;i<4;i++)Wh.a[i]=W.a[i]/k;
 /* weight exp(beta/2 tr(U W)) = exp(beta k (U Wh)_0); set U Wh = X */
 Q X=sampleX(beta*k); *L(x,y,z,mu)=qm(X,qc(Wh)); }
int main(int argc,char**argv){ Ls[0]=atoi(argv[1]);Ls[1]=atoi(argv[2]);Ls[2]=atoi(argv[3]);beta=atof(argv[4]);int th=atoi(argv[5]),sw=atoi(argv[6]);
 s[0]=atoll(argv[7])+1;s[1]=0x9e3779b97f4a7c15ULL;s[2]=12345;s[3]=678910;for(int i=0;i<20;i++)nxt();
 int V=Ls[0]*Ls[1]*Ls[2]; U=malloc(sizeof(Q)*V*3); for(int i=0;i<V*3;i++)U[i]=haar();
 int Lw=Ls[0]; double ss=0,sd=0,ss2=0,sd2=0; long ns=0;
 for(int it=0;it<th+sw;it++){ for(int x=0;x<Ls[0];x++)for(int y=0;y<Ls[1];y++)for(int z=0;z<Ls[2];z++)for(int mu=0;mu<3;mu++)update(x,y,z,mu);
  if(it<th) continue; double as=0,ad=0; int cs=0,cd=0;
  for(int y=0;y<Ls[1];y++)for(int z=0;z<Ls[2];z++){
   int p[3]={0,y,z}; Q W={{1,0,0,0}}; for(int i=0;i<Lw;i++) W=qm(W,link(p,0,1)); double tr=2*W.a[0]; as+=tr*tr-1; cs++;
   for(int x0=0;x0<Lw;x0++)for(int k=1;k<Lw;k++)for(int dir=-1;dir<=1;dir+=2){ /* detour into y+dir */
    int q[3]={x0,y,z}; Q P={{1,0,0,0}}; P=qm(P,link(q,1,dir)); for(int i=0;i<k;i++) P=qm(P,link(q,0,1)); P=qm(P,link(q,1,-dir));
    for(int i=0;i<Lw-k;i++) P=qm(P,link(q,0,1)); double t2=2*P.a[0]; ad+=t2*t2-1; cd++; } }
  as/=cs; ad/=cd; ss+=as; ss2+=as*as; sd+=ad; sd2+=ad*ad; ns++; }
 double ms=ss/ns, md=sd/ns, es=sqrt((ss2/ns-ms*ms)/ns), ed=sqrt((sd2/ns-md*md)/ns);
 printf("L=(%d,%d,%d) beta=%g sweeps=%d  E chi_adj straight = %.5f +- %.5f   detoured(len L+2) = %.5f +- %.5f   bound -.342^L = %.5f\n",Ls[0],Ls[1],Ls[2],beta,sw,ms,es,md,ed,-pow(.342,Lw));
 return 0; }
