// F19: lowest transverse eigenvalue of the Wilson second variation on flowed configurations.
// usage: mode D L beta group(2|1) start(0 cold,1 hot,2 const field m=1) ntherm nconf nskip seed t1 t2 ...
// held-out test: env HELD=1: direction on slice t0 from the 3D-flowed slice t0 itself (sel) or from slice t0-1 carried by the time links (held)
// group 1 = compact U(1) embedded in colour 3 (neutral tangent directions only)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef double R;
struct Q{R a,x,y,z;}; struct V{R x,y,z;}; struct M{R m[9];};
static inline Q mul(const Q&p,const Q&q){return{p.a*q.a-p.x*q.x-p.y*q.y-p.z*q.z,p.a*q.x+p.x*q.a+p.y*q.z-p.z*q.y,p.a*q.y+p.y*q.a+p.z*q.x-p.x*q.z,p.a*q.z+p.z*q.a+p.x*q.y-p.y*q.x};}
static inline Q cj(const Q&p){return{p.a,-p.x,-p.y,-p.z};}
static inline V cr(const V&a,const V&b){return{a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x};}
static inline V ad(const V&a,const V&b){return{a.x+b.x,a.y+b.y,a.z+b.z};}
static inline V sb(const V&a,const V&b){return{a.x-b.x,a.y-b.y,a.z-b.z};}
static inline V sc(R s,const V&a){return{s*a.x,s*a.y,s*a.z};}
static M Ad(const Q&q){M r;R a=q.a,x=q.x,y=q.y,z=q.z;R t[9]={a*a+x*x-y*y-z*z,2*(x*y-a*z),2*(x*z+a*y),2*(x*y+a*z),a*a-x*x+y*y-z*z,2*(y*z-a*x),2*(x*z-a*y),2*(y*z+a*x),a*a-x*x-y*y+z*z};for(int i=0;i<9;i++)r.m[i]=t[i];return r;}
static inline V ap(const M&A,const V&v){return{A.m[0]*v.x+A.m[1]*v.y+A.m[2]*v.z,A.m[3]*v.x+A.m[4]*v.y+A.m[5]*v.z,A.m[6]*v.x+A.m[7]*v.y+A.m[8]*v.z};}
static inline V at(const M&A,const V&v){return{A.m[0]*v.x+A.m[3]*v.y+A.m[6]*v.z,A.m[1]*v.x+A.m[4]*v.y+A.m[7]*v.z,A.m[2]*v.x+A.m[5]*v.y+A.m[8]*v.z};}
static Q ex(const V&v){R n=sqrt(v.x*v.x+v.y*v.y+v.z*v.z);if(n<1e-14)return{1,v.x,v.y,v.z};R s=sin(n)/n;return{cos(n),s*v.x,s*v.y,s*v.z};}
mt19937_64 rg; uniform_real_distribution<R> un(0,1); normal_distribution<R> gs;
struct Lat{int D,L,N;vector<int>up,dn;vector<Q>U;
 void init(int d,int l){D=d;L=l;N=1;for(int i=0;i<D;i++)N*=L;up.resize(N*D);dn.resize(N*D);U.assign(N*D,Q{1,0,0,0});int s=1;for(int m=0;m<D;m++){for(int x=0;x<N;x++){int c=(x/s)%L;up[x*D+m]=x+((c+1)%L-c)*s;dn[x*D+m]=x+((c+L-1)%L-c)*s;}s*=L;}}
 Q staple(int x,int m){Q s{0,0,0,0};int xm=up[x*D+m];for(int n=0;n<D;n++)if(n!=m){Q a=mul(mul(U[xm*D+n],cj(U[up[x*D+n]*D+m])),cj(U[x*D+n]));int y=dn[x*D+n];Q b=mul(mul(cj(U[up[y*D+m]*D+n]),cj(U[y*D+m])),U[y*D+n]);s.a+=a.a+b.a;s.x+=a.x+b.x;s.y+=a.y+b.y;s.z+=a.z+b.z;}return s;}
 R plaq(){R s=0;int c=0;for(int x=0;x<N;x++)for(int m=0;m<D;m++)for(int n=m+1;n<D;n++){Q p=mul(mul(U[x*D+m],U[up[x*D+m]*D+n]),cj(mul(U[x*D+n],U[up[x*D+n]*D+m])));s+=p.a;c++;}return s/c;}
 void sweep(R beta,int grp){for(int m=0;m<D;m++)for(int x=0;x<N;x++){Q A=staple(x,m);R k=sqrt(A.a*A.a+A.x*A.x+A.y*A.y+A.z*A.z);Q&u=U[x*D+m];if(k<1e-12)continue;
   if(grp==1){R ph=-atan2(A.z,A.a),b=beta*k,th;R tau=1+sqrt(1+4*b*b),rho=(tau-sqrt(2*tau))/(2*b),r=(1+rho*rho)/(2*rho);while(1){R z=cos(M_PI*un(rg)),f=(1+r*z)/(r+z),c=b*(r-f),u2=un(rg);if(c*(2-c)-u2>0||log(c/u2)+1-c>=0){th=(un(rg)<.5?-1:1)*acos(max(-1.,min(1.,f)));break;}}
     u={cos(th+ph),0,0,sin(th+ph)};for(int o=0;o<2;o++){} continue;}
   R b=beta*k,a0;while(1){R r1=1-un(rg),r2=un(rg),r3=1-un(rg);R c=cos(2*M_PI*r2);R l=-(log(r1)+c*c*log(r3))/(b);R r=un(rg);if(r*r<=1-l/2){a0=1-l;if(a0>=-1)break;}}
   R s=sqrt(max(0.,1-a0*a0)),ct=2*un(rg)-1,st=sqrt(1-ct*ct),f=2*M_PI*un(rg);Q g{a0,s*st*cos(f),s*st*sin(f),s*ct};Q w{A.a/k,A.x/k,A.y/k,A.z/k};u=mul(g,cj(w));}
  for(int o=0;o<3;o++)for(int m=0;m<D;m++)for(int x=0;x<N;x++){Q A=staple(x,m);R k2=A.a*A.a+A.x*A.x+A.y*A.y+A.z*A.z;if(k2<1e-20)continue;Q c=cj(A);Q&u=U[x*D+m];Q t=mul(mul(c,cj(u)),c);u={t.a/k2,t.x/k2,t.y/k2,t.z/k2};R n=sqrt(u.a*u.a+u.x*u.x+u.y*u.y+u.z*u.z);u={u.a/n,u.x/n,u.y/n,u.z/n};}}
 void force(vector<V>&g){g.resize(N*D);for(int x=0;x<N;x++)for(int m=0;m<D;m++){Q p=mul(U[x*D+m],staple(x,m));g[x*D+m]={p.x,p.y,p.z};}}
 void flow(R t){int n=max(1,(int)ceil(t/0.04));if(t<=0)return;R e=t/n;vector<V>g,h;for(int i=0;i<n;i++){vector<Q>U0=U;force(g);for(int l=0;l<N*D;l++)U[l]=mul(ex(sc(-e/2,g[l])),U0[l]);force(h);for(int l=0;l<N*D;l++)U[l]=mul(ex(sc(-e,h[l])),U0[l]);}}
};
static vector<char> SM,LM;static void mk(vector<V>&u){if(LM.size()==u.size())for(size_t i=0;i<u.size();i++)if(!LM[i])u[i]=V{0,0,0};}
struct Op{Lat*G;struct P{int l[4];M r2,r3,r4;R c;V b;};vector<P>ps;vector<M>A;
 void build(Lat&g){G=&g;int D=g.D;ps.clear();A.resize(g.N*D);for(int l=0;l<g.N*D;l++)A[l]=Ad(g.U[l]);for(int x=0;x<g.N;x++)for(int m=0;m<D;m++)for(int n=m+1;n<D;n++){P p;p.l[0]=x*D+m;p.l[1]=g.up[x*D+m]*D+n;p.l[2]=g.up[x*D+n]*D+m;p.l[3]=x*D+n;Q q=g.U[p.l[0]];p.r2=Ad(q);q=mul(mul(q,g.U[p.l[1]]),cj(g.U[p.l[2]]));p.r3=Ad(q);q=mul(q,cj(g.U[p.l[3]]));p.r4=Ad(q);p.c=q.a;p.b={q.x,q.y,q.z};ps.push_back(p);}}
 void H(const vector<V>&u,vector<V>&w,R*curl=0){w.assign(u.size(),V{0,0,0});R cu=0;for(auto&p:ps){V x[4]={u[p.l[0]],ap(p.r2,u[p.l[1]]),sc(-1,ap(p.r3,u[p.l[2]])),sc(-1,ap(p.r4,u[p.l[3]]))};V X=ad(ad(x[0],x[1]),ad(x[2],x[3]));cu+=p.c*(X.x*X.x+X.y*X.y+X.z*X.z);V lo{0,0,0},z[4];for(int k=0;k<4;k++){V hi=sb(sb(X,lo),x[k]);z[k]=ad(sc(p.c,X),cr(p.b,sb(lo,hi)));lo=ad(lo,x[k]);}
   w[p.l[0]]=ad(w[p.l[0]],z[0]);w[p.l[1]]=ad(w[p.l[1]],at(p.r2,z[1]));w[p.l[2]]=sb(w[p.l[2]],at(p.r3,z[2]));w[p.l[3]]=sb(w[p.l[3]],at(p.r4,z[3]));}if(curl)*curl=cu;mk(w);}
 void Dt(const vector<V>&u,vector<V>&s){int D=G->D;s.assign(G->N,V{0,0,0});for(int x=0;x<G->N;x++)for(int m=0;m<D;m++){s[x]=ad(s[x],u[x*D+m]);int y=G->up[x*D+m];s[y]=sb(s[y],at(A[x*D+m],u[x*D+m]));}if((int)SM.size()==G->N)for(int x=0;x<G->N;x++)if(!SM[x])s[x]=V{0,0,0};}
 void Dg(const vector<V>&s,vector<V>&u){int D=G->D;u.resize(G->N*D);for(int x=0;x<G->N;x++)for(int m=0;m<D;m++)u[x*D+m]=sb(s[x],ap(A[x*D+m],s[G->up[x*D+m]]));}
 static R dot(const vector<V>&a,const vector<V>&b){R s=0;for(size_t i=0;i<a.size();i++)s+=a[i].x*b[i].x+a[i].y*b[i].y+a[i].z*b[i].z;return s;}
 void proj(vector<V>&u){vector<V>r,x(G->N,V{0,0,0}),p,q,t;Dt(u,r);p=r;R rr=dot(r,r),r0=rr;R un2=dot(u,u);for(int it=0;it<2000&&rr>1e-20*max(un2,1e-300)&&rr>0;it++){Dg(p,t);Dt(t,q);R pq=dot(p,q);if(pq<=0)break;R a=rr/pq;for(size_t i=0;i<x.size();i++){x[i]=ad(x[i],sc(a,p[i]));r[i]=sb(r[i],sc(a,q[i]));}R rn=dot(r,r);for(size_t i=0;i<x.size();i++)p[i]=ad(r[i],sc(rn/rr,p[i]));rr=rn;}Dg(x,t);for(size_t i=0;i<u.size();i++)u[i]=sb(u[i],t[i]);}
 // Lanczos lowest eigenpair on ker D^T
 R low(int grp,int mmax,vector<V>&best,R&res){size_t n=G->U.size();vector<V>v(n);for(auto&a:v)a={grp==1?0:gs(rg),grp==1?0:gs(rg),gs(rg)};mk(v);proj(v);R e=0;
  for(int rs=0;rs<3;rs++){R s=1/sqrt(dot(v,v));for(auto&a:v)a=sc(s,a);vector<V>v0=v,vp(n,V{0,0,0}),w;vector<R>al,be;R b=0;
   for(int pass=0;pass<2;pass++){static vector<R>y;if(pass==1){int m=al.size();// lowest ritz by bisection + inverse iteration
      R lo=1e9,hi=-1e9;for(int i=0;i<m;i++){R r=(i?fabs(be[i-1]):0)+(i<m-1?fabs(be[i]):0);lo=min(lo,al[i]-r);hi=max(hi,al[i]+r);}
      for(int k=0;k<100;k++){R md=(lo+hi)/2,d=1;int c=0;for(int i=0;i<m;i++){d=al[i]-md-(i?be[i-1]*be[i-1]/d:0);if(d==0)d=1e-300;if(d<0)c++;}if(c>=1)hi=md;else lo=md;}e=hi;
      y.assign(m,1);for(int k=0;k<4;k++){vector<R>c(m),d(m);R sh=e-1e-9;c[0]=(m>1?be[0]:0)/(al[0]-sh);d[0]=y[0]/(al[0]-sh);for(int i=1;i<m;i++){R q=al[i]-sh-be[i-1]*c[i-1];if(i<m-1)c[i]=be[i]/q;d[i]=(y[i]-be[i-1]*d[i-1])/q;}y[m-1]=d[m-1];for(int i=m-2;i>=0;i--)y[i]=d[i]-c[i]*y[i+1];R s=0;for(R q:y)s+=q*q;s=1/sqrt(s);for(R&q:y)q*=s;}
      best.assign(n,V{0,0,0});}
    v=v0;fill(vp.begin(),vp.end(),V{0,0,0});b=0;int M=pass?al.size():mmax;
    for(int j=0;j<M;j++){if(pass)for(size_t i=0;i<n;i++)best[i]=ad(best[i],sc(y[j],v[i]));H(v,w);for(size_t i=0;i<n;i++)w[i]=sb(w[i],sc(12,v[i]));proj(w);R a=dot(v,w);for(size_t i=0;i<n;i++)w[i]=sb(sb(w[i],sc(a,v[i])),sc(b,vp[i]));R bn=sqrt(dot(w,w));if(!pass){al.push_back(a);if(bn<1e-9)break;if(j<M-1)be.push_back(bn);}vp=v;b=bn;if(bn<1e-12)break;for(size_t i=0;i<n;i++)v[i]=sc(1/bn,w[i]);}}
   R s2=1/sqrt(dot(best,best));for(auto&a:best)a=sc(s2,a);proj(best);H(best,w);proj(w);e=dot(best,w)/dot(best,best);res=0;for(size_t i=0;i<n;i++){V d=sb(w[i],sc(e,best[i]));res+=d.x*d.x+d.y*d.y+d.z*d.z;}res=sqrt(res);if(res<1e-2*fabs(e)||res<1e-6)break;v=best;}
  return e;}
};
int orig_main(int c,char**v){int D=atoi(v[1]),L=atoi(v[2]);R beta=atof(v[3]);int grp=atoi(v[4]),st=atoi(v[5]),nt=atoi(v[6]),nc=atoi(v[7]),ns=atoi(v[8]);rg.seed(atoi(v[9])+1000003*L+7919*(int)(beta*1000)+D);
 Lat G;G.init(D,L);if(st==1)for(auto&u:G.U){if(grp==1){R t=2*M_PI*un(rg);u={cos(t),0,0,sin(t)};}else{V a{gs(rg),gs(rg),gs(rg)};R z=gs(rg),n=sqrt(z*z+a.x*a.x+a.y*a.y+a.z*a.z);u={z/n,a.x/n,a.y/n,a.z/n};}}
 if(st==2){R b=2*M_PI/(L*L);for(int x=0;x<G.N;x++){int x1=x%L,x2=(x/L)%L;R t2=b*x1;G.U[x*D+1]={cos(t2),0,0,sin(t2)};if(x1==L-1){R t1=-b*L*x2;G.U[x*D+0]={cos(t1),0,0,sin(t1)};}}}
 for(int i=0;i<nt;i++)G.sweep(beta,grp);
 if(getenv("HELD")){int D3=D-1;for(int a=10;a<c;a++){} for(int k=0;k<nc;k++){for(int i=0;i<ns;i++)G.sweep(beta,grp);Op R0;R0.build(G);vector<V>g;G.force(g);int N3=G.N/L;
  for(int a=10;a<c;a++){R tt=atof(v[a]);vector<vector<V>>B(L);R l1=0;Lat T;T.init(D3,L);R Sm[2]={0,0},Sf[2]={0,0},F2[2]={0,0};int nneg=0;
   for(int t=0;t<L;t++){for(int x=0;x<N3;x++)for(int m=0;m<D3;m++)T.U[x*D3+m]=G.U[(x+t*N3)*D+m];T.flow(tt);Op O;O.build(T);R rs;R e=O.low(grp,120,B[t],rs);l1+=e/L;nneg+=e<-1e-4;}
   for(int t=0;t<L;t++){for(int x=0;x<N3;x++)for(int m=0;m<D3;m++)T.U[x*D3+m]=G.U[(x+t*N3)*D+m];Op O;O.build(T);for(int h=0;h<2;h++){vector<V>b=B[t];if(h){int p=(t+L-1)%L;for(int x=0;x<N3;x++){M A=Ad(G.U[(x+p*N3)*D+D3]);for(int m=0;m<D3;m++)b[x*D3+m]=at(A,B[p][x*D3+m]);}}
     vector<V>w,W(G.N*D,V{0,0,0}),w4;O.H(b,w);R mg=Op::dot(b,w);for(int x=0;x<N3;x++)for(int m=0;m<D3;m++)W[(x+t*N3)*D+m]=b[x*D3+m];R0.H(W,w4);R fu=Op::dot(W,w4),f=Op::dot(W,g);Sm[h]+=mg/L;Sf[h]+=fu/L;F2[h]+=beta*f*f/L;}}
   printf("HELD D%d L%d b%.2f g%d conf%d t%.2f lam1 %.5f neg %.3f | sel mag %.4f full %.4f bf2 %.4f | held mag %.4f full %.4f bf2 %.4f\n",D,L,beta,grp,k,tt,l1,nneg/(R)L,Sm[0],Sf[0],F2[0],Sm[1],Sf[1],F2[1]);fflush(stdout);}}return 0;}
 for(int k=0;k<nc;k++){if(k||nt)for(int i=0;i<ns;i++)G.sweep(beta,grp);Lat F=G;Op R0;R0.build(G);R t=0;for(int a=10;a<c;a++){R t2=atof(v[a]);F.flow(t2-t);t=t2;Op O;O.build(F);vector<V>b;R rs;R e=O.low(grp,L>=12?90:120,b,rs);R cu;vector<V>w;O.H(b,w,&cu);
   // same direction on the unsmoothed configuration
   vector<V>w0;R0.H(b,w0);R raw=Op::dot(b,w0);vector<V>g;G.force(g);R f=Op::dot(g,b);
   R ip=0;for(int x=0;x<G.N;x++){R s=0;for(int m=0;m<D;m++){V q=b[x*D+m];s+=q.x*q.x+q.y*q.y+q.z*q.z;}ip+=s*s;}
   printf("D%d L%d b%.2f g%d st%d conf%d t%.3f r%.2f 1-P %.5f lam1 %.5f res %.1e lam1r2 %.4f curl %.4f | raw %.4f force2beta %.4f | ipr*N %.1f",D,L,beta,grp,st,k,t2,sqrt(8*t2),1-F.plaq(),e,rs,e*8*t2,cu,raw,beta*f*f,ip*G.N);
   if(D==4){Lat T;T.init(3,L);for(int x=0;x<T.N;x++)for(int m=0;m<3;m++)T.U[x*3+m]=F.U[x*4+m];Op O3;O3.build(T);vector<V>b3;R r3;R e3=O3.low(grp,120,b3,r3);printf(" | slice lam1 %.5f lam1r2 %.4f res %.1e",e3,e3*8*t2,r3);}
   printf("\n");fflush(stdout);}}
}

int main2(int c,char**v){int L=atoi(v[1]);R b=atof(v[2]),t=atof(v[3]);int nt=atoi(v[4]),nc=atoi(v[5]);rg.seed(atoi(v[6]));Lat G;G.init(4,L);
 vector<int>ws;for(int i=7;i<c;i++)ws.push_back(atoi(v[i]));vector<vector<R>>o(ws.size());vector<R>fr;
 for(int k=-1;k<nc;k++){for(int i=0;i<(k<0?nt:k?6:0);i++)G.sweep(b,2);
  for(int s=0;s<(k<0?1:L);s+=(L>=12?6:4)){Lat T;T.init(3,L);if(k>=0){for(int x=0;x<T.N;x++)for(int m=0;m<3;m++)T.U[x*3+m]=G.U[(x+s*T.N)*4+m];T.flow(t);}
   Op O;O.build(T);for(size_t q=0;q<ws.size();q++){int w=ws[q];SM.assign(T.N,1);LM.assign(T.N*3,1);if(w>0)for(int x=0;x<T.N;x++){int y[3]={x%L,(x/L)%L,x/L/L};bool in=1;for(int m=0;m<3;m++)in&=y[m]>0&&y[m]<w;SM[x]=in;for(int m=0;m<3;m++){bool a=y[m]<w;for(int n=0;n<3;n++)if(n!=m)a&=y[n]>0&&y[n]<w;LM[x*3+m]=a;}}
     vector<V>B;R rs;R e=O.low(2,100,B,rs);if(k<0)fr.push_back(e);else o[q].push_back(e);}}}
 for(size_t q=0;q<ws.size();q++){R m=0,mn=1e9,mx=-1e9;int ng=0;for(R e:o[q]){m+=e/o[q].size();ng+=e<-1e-4;mn=min(mn,e);mx=max(mx,e);}printf("L%d b%.2f r%.2f window %d: free %.4f mean %.4f min %.4f max %.4f neg %d/%zu\n",L,b,sqrt(8*t),ws[q],fr[q],m,mn,mx,ng,o[q].size());}}
int main(int c,char**v){int D,L;scanf("%d %d",&D,&L);Lat T;T.init(3,L);for(auto&u:T.U)scanf("%lf %lf %lf %lf",&u.a,&u.x,&u.y,&u.z);T.flow(atof(v[1]));for(auto&u:T.U)printf("%.15g %.15g %.15g %.15g\n",u.a,u.x,u.y,u.z);
 Op O;O.build(T);for(int q=2;q<c;q++){int w=atoi(v[q]);SM.assign(T.N,1);LM.assign(T.N*3,1);if(w>0)for(int x=0;x<T.N;x++){int y[3]={x%L,(x/L)%L,x/L/L};bool in=1;for(int m=0;m<3;m++)in&=y[m]>0&&y[m]<w;SM[x]=in;for(int m=0;m<3;m++){bool a=y[m]<w;for(int n=0;n<3;n++)if(n!=m)a&=y[n]>0&&y[n]<w;LM[x*3+m]=a;}}
 vector<V>B;R rs;R e=O.low(2,100,B,rs);printf("LAN w%d %.8f res %.1e\n",w,e,rs);}}
