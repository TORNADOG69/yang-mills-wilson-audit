/* M153: 4D SU(2) Wilson action S = beta sum_p (1 - 1/2 tr U_p) in the box B = {0..L}^4.
   Free links: links with at least one endpoint in the interior {1..L-1}^4. Fixed links: all others (the shell).
   Boundary families: cold, ff (Z2 pi-flux, every shell plaquette = -1), twist (Z2 Dirac sheet -> one centre vortex
   sheet forced through the box), haar, z2rand, abel F (U(1) field F in (1,2) planes), thermal (cut from periodic 2L^4).
   Heat bath (Kennedy-Pendleton / Haar-rejection for small alpha). Measures:
    - plaquette profile by depth d = min over the 4 sites of min_i min(x_i, L-x_i)  (only plaquettes with >= 1 free link)
    - linear response at the face-centre shell link y: D_a = d/deps beta sum_{p ni y} 1/2 tr U_p under b_y -> exp(eps tau_a) b_y
      and covariances with: the 3-link arc T closing y's inward plaquette (G_int-invariant, 1-Lipschitz in the sum metric),
      and the depth-d plaquette sums restricted to plaquettes within distance 2 (sup norm) of y.
   Output: per-bin means (nbin bins) of everything needed; python does covariances and errors. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
typedef struct { double a[4]; } Q;
static inline Q qm(Q x, Q y){ Q r;
 r.a[0]=x.a[0]*y.a[0]-x.a[1]*y.a[1]-x.a[2]*y.a[2]-x.a[3]*y.a[3];
 r.a[1]=x.a[0]*y.a[1]+x.a[1]*y.a[0]+x.a[2]*y.a[3]-x.a[3]*y.a[2];
 r.a[2]=x.a[0]*y.a[2]-x.a[1]*y.a[3]+x.a[2]*y.a[0]+x.a[3]*y.a[1];
 r.a[3]=x.a[0]*y.a[3]+x.a[1]*y.a[2]-x.a[2]*y.a[1]+x.a[3]*y.a[0]; return r; }
static inline Q qc(Q x){ Q r={{x.a[0],-x.a[1],-x.a[2],-x.a[3]}}; return r; }
static inline Q qadd(Q x,Q y){ Q r; for(int i=0;i<4;i++) r.a[i]=x.a[i]+y.a[i]; return r; }
static const Q ONE={{1,0,0,0}}, ZERO={{0,0,0,0}};
/* rng xoshiro256** */
static unsigned long long s[4];
static inline unsigned long long rotl(unsigned long long x,int k){return (x<<k)|(x>>(64-k));}
static unsigned long long nxt(void){ unsigned long long r=rotl(s[1]*5,7)*9, t=s[1]<<17; s[2]^=s[0]; s[3]^=s[1]; s[1]^=s[2]; s[0]^=s[3]; s[2]^=t; s[3]=rotl(s[3],45); return r;}
static double uni(void){ return ((nxt()>>11)+0.5)*(1.0/9007199254740992.0); }
static double gauss(void){ double u=uni(),v=uni(); return sqrt(-2*log(u))*cos(2*M_PI*v); }
static Q haar(void){ Q r; double n=0; for(int i=0;i<4;i++){r.a[i]=gauss(); n+=r.a[i]*r.a[i];} n=sqrt(n); for(int i=0;i<4;i++) r.a[i]/=n; return r; }
/* sample X with density ~ exp(alpha X0) dHaar */
static Q sampleX(double alpha){ double x0;
 if(alpha<2.0){ for(;;){ Q h=haar(); if(uni()<exp(alpha*(h.a[0]-1))) return h; } }
 for(;;){ double r1=uni(),r2=uni(),r3=uni(),c=cos(2*M_PI*r2);
   double l2=-(log(r1)+c*c*log(r3))/(2*alpha); double r4=uni(); if(r4*r4<=1-l2){ x0=1-2*l2; break; } }
 double n[3],nn=0; for(int i=0;i<3;i++){n[i]=gauss(); nn+=n[i]*n[i];} nn=sqrt(nn); double sn=sqrt(fmax(0,1-x0*x0));
 Q r={{x0,sn*n[0]/nn,sn*n[1]/nn,sn*n[2]/nn}}; return r; }
/* lattice: generic N^4 with optional periodicity; box mode uses N=L+1, nonperiodic */
static int N, PER; static Q *U; static unsigned char *FREE; static double beta;
static inline int idx(int *x){ return ((x[0]*N+x[1])*N+x[2])*N+x[3]; }
static inline int lid(int *x,int mu){ return idx(x)*4+mu; }
static inline int ok(int *x){ if(PER) return 1; for(int i=0;i<4;i++) if(x[i]<0||x[i]>=N) return 0; return 1; }
static inline void sh(int *x,int mu,int d){ x[mu]+=d; if(PER){ x[mu]=(x[mu]+N)%N; } }
static inline int linkok(int *x,int mu){ if(!ok(x)) return 0; int y[4]; memcpy(y,x,sizeof y); sh(y,mu,1); return ok(y); }
/* staple sum W s.t. sum_{p ni (x,mu)} 1/2 tr U_p = 1/2 tr (U_{x,mu} W) */
static Q staple(int *x,int mu){ Q W=ZERO; int y[4],z[4],w[4];
 for(int nu=0;nu<4;nu++){ if(nu==mu) continue;
  /* forward */
  memcpy(y,x,sizeof y); sh(y,mu,1); memcpy(z,x,sizeof z); sh(z,nu,1);
  if(linkok(y,nu)&&linkok(z,mu)&&linkok(x,nu)){ Q t=qm(qm(U[lid(y,nu)],qc(U[lid(z,mu)])),qc(U[lid(x,nu)])); W=qadd(W,t);} 
  /* backward */
  memcpy(w,x,sizeof w); sh(w,nu,-1); memcpy(y,w,sizeof y); sh(y,mu,1);
  if(ok(w)&&linkok(w,nu)&&linkok(w,mu)&&linkok(y,nu)){ Q t=qm(qm(qc(U[lid(y,nu)]),qc(U[lid(w,mu)])),U[lid(w,nu)]); W=qadd(W,t);} }
 return W; }
static void update(int *x,int mu){ Q W=staple(x,mu); double k=sqrt(W.a[0]*W.a[0]+W.a[1]*W.a[1]+W.a[2]*W.a[2]+W.a[3]*W.a[3]);
 if(k<1e-12){ U[lid(x,mu)]=haar(); return; } Q Wh; for(int i=0;i<4;i++) Wh.a[i]=W.a[i]/k; Q X=sampleX(beta*k);
 U[lid(x,mu)]=qm(X,qc(Wh)); /* U Wh = X */ }
static int nlinks_free; static int *flist; 
static void sweep(void){ for(int i=0;i<nlinks_free;i++){ int l=flist[i]; int mu=l%4, s0=l/4; int x[4]; x[3]=s0%N; s0/=N; x[2]=s0%N; s0/=N; x[1]=s0%N; x[0]=s0/N; update(x,mu);} }
static Q plaq(int *x,int mu,int nu){ int y[4],z[4]; memcpy(y,x,sizeof y); sh(y,mu,1); memcpy(z,x,sizeof z); sh(z,nu,1);
 return qm(qm(qm(U[lid(x,mu)],U[lid(y,nu)]),qc(U[lid(z,mu)])),qc(U[lid(x,nu)])); }
static int plaqok(int *x,int mu,int nu){ int y[4],z[4]; memcpy(y,x,sizeof y); sh(y,mu,1); memcpy(z,x,sizeof z); sh(z,nu,1); return linkok(x,mu)&&linkok(x,nu)&&linkok(y,nu)&&linkok(z,mu); }
static Q expq(double t,int a){ Q r=ZERO; r.a[0]=cos(t); r.a[a]=sin(t); return r; }
int main(int argc,char**argv){
 if(argc<8){ fprintf(stderr,"usage: L beta ntherm nmeas nbin seed bc [F]\n"); return 1; }
 int L=atoi(argv[1]); beta=atof(argv[2]); int ntherm=atoi(argv[3]), nmeas=atoi(argv[4]), nbin=atoi(argv[5]); unsigned long long seed=atoll(argv[6]);
 const char*bc=argv[7]; double F= argc>8? atof(argv[8]) : M_PI;
 s[0]=seed*0x9E3779B97F4A7C15ULL+1; s[1]=seed^0xD1B54A32D192ED03ULL; s[2]=seed*7+3; s[3]=0x8CB92BA72F3D8DD7ULL^seed; for(int i=0;i<20;i++) nxt();
 int x[4];
 /* thermal boundary: run periodic 2L lattice first */
 Q *Uth=NULL; 
 if(!strcmp(bc,"thermal")){ N=2*L; PER=1; int V=N*N*N*N; U=malloc(sizeof(Q)*V*4); FREE=malloc(V*4);
   nlinks_free=V*4; flist=malloc(sizeof(int)*V*4); for(int i=0;i<V*4;i++){ U[i]=haar(); flist[i]=i; }
   for(int t=0;t<300;t++) sweep(); Uth=U; free(flist); free(FREE); }
 N=L+1; PER=0; int V=N*N*N*N; U=malloc(sizeof(Q)*V*4); FREE=calloc(V*4,1); flist=malloc(sizeof(int)*V*4); nlinks_free=0;
 int a=(L+1)/2, c=a-1;
 for(x[0]=0;x[0]<N;x[0]++)for(x[1]=0;x[1]<N;x[1]++)for(x[2]=0;x[2]<N;x[2]++)for(x[3]=0;x[3]<N;x[3]++) for(int mu=0;mu<4;mu++){
   int l=lid(x,mu); if(!linkok(x,mu)){ U[l]=ONE; continue; }
   int y[4]; memcpy(y,x,sizeof y); y[mu]++;
   int inx=1,iny=1; for(int i=0;i<4;i++){ if(x[i]<1||x[i]>L-1) inx=0; if(y[i]<1||y[i]>L-1) iny=0; }
   Q b=ONE;
   if(!strcmp(bc,"cold")) b=ONE;
   else if(!strcmp(bc,"ff")){ int sgn=0; for(int i=0;i<mu;i++) sgn+=x[i]; if(sgn&1) b.a[0]=-1; }
   else if(!strcmp(bc,"twist")){ if(mu==1 && x[0]>=a && x[1]==c) b.a[0]=-1; }
   else if(!strcmp(bc,"haar")) b=haar();
   else if(!strcmp(bc,"z2rand")){ if(uni()<0.5) b.a[0]=-1; }
   else if(!strcmp(bc,"abel")){ if(mu==1) b=expq(F*x[0],3); }
   else if(!strcmp(bc,"abel2")){ if(mu==1) b=expq(F*x[0],3); if(mu==3) b=expq(F*x[2],1); }
   else if(!strcmp(bc,"haarnear")||!strcmp(bc,"z2near")){ int near=1; int yy[4]={0,c,c,c}; for(int i=0;i<4;i++) if(abs(x[i]-yy[i])>2) near=0;
       if(near){ if(bc[0]=='h') b=haar(); else if(uni()<0.5) b.a[0]=-1; } }
   else if(!strcmp(bc,"thermal")){ int M=2*L; int xp[4]; memcpy(xp,x,sizeof xp); b=Uth[(((xp[0]%M)*M+(xp[1]%M))*M+(xp[2]%M))*M*4+(xp[3]%M)*4+mu]; }
   else { fprintf(stderr,"bad bc\n"); return 1; }
   if(inx||iny){ FREE[l]=1; flist[nlinks_free++]=l; U[l]=ONE; } else U[l]=b; }
 /* face-centre shell link y: x=(0,a-? ) choose y = ((0,c,c,c),mu=1) with interior inward plaquette (mu=1,nu=0) */
 int yx[4]={0,c,c,c}; int ymu=1; int yl=lid(yx,ymu);
 /* arc T: path x+mu -> x+mu+e0 -> x+e0 -> x : T = U_{x+mu,0} U_{x+e0,mu}^dag U_{x,0}^dag ; U_p(x;mu,0)= b_y T */
 int x1[4]={0,c+1,c,c}, x2[4]={1,c,c,c};
 /* plaquette lists by depth, and near-y lists */
 int maxd=L/2; int np=0; int (*pl)[6]=malloc(sizeof(int[6])*V*6);
 for(x[0]=0;x[0]<N;x[0]++)for(x[1]=0;x[1]<N;x[1]++)for(x[2]=0;x[2]<N;x[2]++)for(x[3]=0;x[3]<N;x[3]++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){
   if(!plaqok(x,mu,nu)) continue; int y[4],z[4],w[4]; memcpy(y,x,sizeof y); y[mu]++; memcpy(z,x,sizeof z); z[nu]++; memcpy(w,y,sizeof w); w[nu]++;
   int nf=FREE[lid(x,mu)]+FREE[lid(x,nu)]+FREE[lid(y,nu)]+FREE[lid(z,mu)]; if(!nf) continue;
   int d=99; int *pts[4]={x,y,z,w}; for(int k=0;k<4;k++) for(int i=0;i<4;i++){ int dd=pts[k][i]<L-pts[k][i]?pts[k][i]:L-pts[k][i]; if(dd<d) d=dd; }
   int near=1; for(int k=0;k<4;k++) for(int i=0;i<4;i++){ if(abs(pts[k][i]-yx[i])>2 && !(i==1 && abs(pts[k][i]-yx[i]-1)<=2)) near=0; }
   pl[np][0]=idx(x); pl[np][1]=mu; pl[np][2]=nu; pl[np][3]=d; pl[np][4]=near; np++; }
 int cnt[16]={0}, cntn[16]={0}; for(int i=0;i<np;i++){ cnt[pl[i][3]]++; if(pl[i][4]) cntn[pl[i][3]]++; }
 fprintf(stderr,"L=%d bc=%s free links=%d plaqs=%d maxd=%d",L,bc,nlinks_free,np,maxd); for(int d=0;d<=maxd;d++) fprintf(stderr," n[%d]=%d(near %d)",d,cnt[d],cntn[d]); fprintf(stderr,"\n");
 /* count shell links coupled to free links */
 int ncoup=0; for(int l=0;l<V*4;l++){ if(FREE[l]) continue; int mu=l%4,s0=l/4; int xx[4]; xx[3]=s0%N; s0/=N; xx[2]=s0%N; s0/=N; xx[1]=s0%N; xx[0]=s0/N; if(!linkok(xx,mu)) continue;
   int cpl=0; for(int i=0;i<np;i++){ int pp[4]; int q=pl[i][0]; pp[3]=q%N;q/=N;pp[2]=q%N;q/=N;pp[1]=q%N;pp[0]=q/N; int m=pl[i][1],n=pl[i][2]; int yy[4],zz[4]; memcpy(yy,pp,sizeof yy); yy[m]++; memcpy(zz,pp,sizeof zz); zz[n]++;
     if(lid(pp,m)==l||lid(pp,n)==l||lid(yy,n)==l||lid(zz,m)==l){cpl=1;break;} } ncoup+=cpl; }
 fprintf(stderr,"coupled shell links=%d\n",ncoup);
 for(int t=0;t<ntherm;t++) sweep();
 int per=nmeas/nbin; int K=0;
 /* record layout per bin: prof[0..maxd], profnear[0..maxd], T[4], D[3], TD[12], fnD[(maxd+1)*3], Tp0 (=1/2 tr b_y T) */
 int R=2*(maxd+1)+4+3+12+3*(maxd+1)+1; double *acc=calloc(R,sizeof(double));
 printf("# L %d beta %g bc %s F %g free %d coupled %d np",L,beta,bc,F,nlinks_free,ncoup); for(int d=0;d<=maxd;d++) printf(" %d/%d",cnt[d],cntn[d]); printf("\n");
 for(int b=0;b<nbin;b++){ memset(acc,0,R*sizeof(double));
  for(int m=0;m<per;m++){ sweep(); double prof[16]={0},pn[16]={0};
   for(int i=0;i<np;i++){ int pp[4]; int q=pl[i][0]; pp[3]=q%N;q/=N;pp[2]=q%N;q/=N;pp[1]=q%N;pp[0]=q/N; double v=plaq(pp,pl[i][1],pl[i][2]).a[0]; prof[pl[i][3]]+=v; if(pl[i][4]) pn[pl[i][3]]+=v; }
   Q T=qm(qm(U[lid(x1,0)],qc(U[lid(x2,ymu)])),qc(U[lid(yx,0)]));
   Q Wy=staple(yx,ymu); double D[3]; for(int aa=1;aa<4;aa++){ Q tau=ZERO; tau.a[aa]=1; D[aa-1]=beta*qm(qm(tau,U[yl]),Wy).a[0]; }
   int k=0; for(int d=0;d<=maxd;d++) acc[k++]+=cnt[d]?prof[d]/cnt[d]:0; for(int d=0;d<=maxd;d++) acc[k++]+=pn[d];
   for(int i=0;i<4;i++) acc[k++]+=T.a[i]; for(int i=0;i<3;i++) acc[k++]+=D[i];
   for(int i=0;i<4;i++) for(int j=0;j<3;j++) acc[k++]+=T.a[i]*D[j];
   for(int d=0;d<=maxd;d++) for(int j=0;j<3;j++) acc[k++]+=pn[d]*D[j];
   acc[k++]+=qm(U[yl],T).a[0]; }
  for(int k=0;k<R;k++) printf("%.10g ",acc[k]/per); printf("\n"); fflush(stdout); }
 return 0; }
