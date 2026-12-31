// F44: response of the field beyond depth k to a change of ONE wall block.
// chi2_k = Var( E[W | field at block distance >= k] ) / E[W]^2, W = exp(-(S_a - S_a')), law with wall a'.
// Two replicas share the far field; chi2 = Cov(w1,w2)/mean^2. Replica 1 starts hot, replica 2 cold (settling check).
// usage: oneblock group(2=SU2,1=U1) beta N l wall(flat|therm) eps kmax nout nsep nburn nmeas seed [test]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <random>
using namespace std;
typedef mt19937_64 RNG; RNG rng; 
static inline double un(){return ((rng()>>11)+0.5)*(1.0/9007199254740992.0);}
struct Q{double a,b,c,d;};
static inline Q mul(const Q&x,const Q&y){return {x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d, x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c, x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b, x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q dag(const Q&x){return {x.a,-x.b,-x.c,-x.d};}
int G,N,M; double bet; vector<Q> U; int st[4]; 
static inline int id(int s,int m){return 4*s+m;}
Q rnd(double eps){ // eps<0: Haar
  if(G==1){double t=eps<0?2*M_PI*un():eps*(2*un()-1);return {cos(t),sin(t),0,0};}
  double v[4],n=0; normal_distribution<double> g; for(double&x:v){x=g(rng);}
  if(eps<0){for(double x:v)n+=x*x;n=sqrt(n);return {v[0]/n,v[1]/n,v[2]/n,v[3]/n};}
  for(int i=1;i<4;i++)n+=v[i]*v[i];n=sqrt(n);double s=sin(eps)/n;return {cos(eps),v[1]*s,v[2]*s,v[3]*s};}
void co(int s,int*x){for(int i=0;i<4;i++){x[i]=s%M;s/=M;}}
Q staple(int s,int mu,const int*x){Q A={0,0,0,0};
  for(int nu=0;nu<4;nu++)if(nu!=mu){
    if(x[nu]<N){Q t=mul(mul(U[id(s+st[mu],nu)],dag(U[id(s+st[nu],mu)])),dag(U[id(s,nu)]));A.a+=t.a;A.b+=t.b;A.c+=t.c;A.d+=t.d;}
    if(x[nu]>0){int r=s-st[nu];Q t=mul(mul(dag(U[id(r+st[mu],nu)]),dag(U[id(r,mu)])),U[id(r,nu)]);A.a+=t.a;A.b+=t.b;A.c+=t.c;A.d+=t.d;}}
  return A;} // sum Re tr(U A)/dim = component a of U*A
Q hb(const Q&A){double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);if(k<1e-12)return rnd(-1);Q V={A.a/k,A.b/k,A.c/k,A.d/k};double al=bet*k;
  if(G==1){double tau=1+sqrt(1+4*al*al),rho=(tau-sqrt(2*tau))/(2*al),r=(1+rho*rho)/(2*rho),f;
    for(;;){double z=cos(M_PI*un());f=(1+r*z)/(r+z);double c=al*(r-f),u=un();if(c*(2-c)>u||log(c/u)+1>=c)break;}
    double t=(un()<.5?-1:1)*acos(max(-1.,min(1.,f)));return mul(Q{cos(t),sin(t),0,0},dag(V));}
  double x0;if(al>1.5){for(;;){double r1=-log(un())/al,r2=-log(un())/al,c=cos(2*M_PI*un());double d=r1*c*c+r2;double r3=un();if(r3*r3<=1-d/2){x0=1-d;break;}}}
  else{for(;;){double e=exp(-2*al);x0=1+log(e+(1-e)*un())/al;if(un()*un()<=1-x0*x0)break;}}
  double s=sqrt(max(0.,1-x0*x0)),c=2*un()-1,p=2*M_PI*un(),q=sqrt(1-c*c);return mul(Q{x0,s*q*cos(p),s*q*sin(p),s*c},dag(V));}
struct L{int s,m;int x[4];};
void sweep(const vector<L>&v){for(auto&l:v)U[id(l.s,l.m)]=hb(staple(l.s,l.m,l.x));}
int main(int c,char**v){
  if(c<13)return 1;G=atoi(v[1]);bet=atof(v[2]);N=atoi(v[3]);int l=atoi(v[4]);string wall=v[5];double eps=atof(v[6]);int kmax=atoi(v[7]);
  long nout=atol(v[8]);int nsep=atoi(v[9]),nb=atoi(v[10]),nm=atoi(v[11]);rng.seed(atol(v[12]));bool test=c>13;
  M=N+1;st[0]=1;st[1]=M;st[2]=M*M;st[3]=M*M*M;int V=M*M*M*M;U.assign(4*V,{1,0,0,0});
  vector<L> in,all;vector<int> dist(V);int o=(N-l)/2;
  for(int s=0;s<V;s++){int x[4];co(s,x);int d=x[0]/l;for(int i=1;i<4;i++){int j=(int)floor((x[i]-o)/(double)l);d=max(d,abs(j));}dist[s]=d;
    for(int m=0;m<4;m++)if(x[m]<N){L q{s,m,{x[0],x[1],x[2],x[3]}};all.push_back(q);bool f=false;for(int n=0;n<4;n++)if(n!=m&&(x[n]==0||x[n]==N))f=true;if(!f)in.push_back(q);}}
  if(wall=="therm")for(int i=0;i<200;i++)sweep(all);
  // changed links: tangential links of the wall block (base site x0=0, dist 0), all of them, or the middle one if eps<0
  vector<pair<L,Q>> ch;for(auto&q:all)if(q.x[0]==0&&q.m!=0&&dist[q.s]==0)ch.push_back({q,{0,0,0,0}});
  if(eps<0||test){auto k=ch[ch.size()/2];ch.assign(1,k);}
  for(auto&p:ch)p.second=mul(rnd(fabs(eps)),U[id(p.first.s,p.first.m)]);
  auto act=[&](){ // -(S) on plaquettes in planes (m,0) touching the changed links; wall plaquettes cancel
    double t=0;for(auto&p:ch){int s=p.first.s,m=p.first.m;Q A=mul(mul(U[id(s+st[m],0)],dag(U[id(s+st[0],m)])),dag(U[id(s,0)]));t+=mul(U[id(s,m)],A).a;}return bet*t;};
  auto W=[&](){double a0=act();for(auto&p:ch)swap(U[id(p.first.s,p.first.m)],p.second);double a1=act();for(auto&p:ch)swap(U[id(p.first.s,p.first.m)],p.second);return exp(a1-a0);};
  for(int i=0;i<200;i++)sweep(in);
  vector<vector<L>> near;
  if(test){near.push_back({});int s=ch[0].first.s+st[0],m=ch[0].first.m;for(auto&q:in)if(q.s==s&&q.m==m)near[0].push_back(q);}
  else for(int k=1;k<=kmax;k++){near.push_back({});for(auto&q:in)if(dist[q.s]<k)near.back().push_back(q);}
  int K=near.size();vector<vector<double>> w1(K),w2(K);vector<double> ex;
  vector<Q> save;
  for(long i=0;i<nout;i++){for(int j=0;j<nsep;j++)sweep(in);
    for(int k=0;k<K;k++){save.clear();for(auto&q:near[k])save.push_back(U[id(q.s,q.m)]);
      for(int r=0;r<2;r++){for(auto&q:near[k])U[id(q.s,q.m)]=r?Q{1,0,0,0}:rnd(-1);
        for(int j=0;j<nb;j++)sweep(near[k]);double t=0;for(int j=0;j<nm;j++){sweep(near[k]);t+=W();}(r?w2:w1)[k].push_back(t/nm);}
      if(test){auto&q=near[0][0];auto z=[&](){Q A=staple(q.s,q.m,q.x);double n=bet*sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);return G==2?cyl_bessel_i(1,n)/n:cyl_bessel_i(0,n);};
        // remaining dependence: the changed plaquette contains the free link, so it is inside the staple
        double z0=z();for(auto&p:ch)swap(U[id(p.first.s,p.first.m)],p.second);double z1=z();for(auto&p:ch)swap(U[id(p.first.s,p.first.m)],p.second);ex.push_back(z1/z0);}
      for(size_t j=0;j<near[k].size();j++)U[id(near[k][j].s,near[k][j].m)]=save[j];}}
  auto jk=[&](const vector<double>&a,const vector<double>&b,double&e){int B=min<long>(20,nout);double full=0,s1=0,s2=0;auto est=[&](int sk){double A=0,Bb=0,C=0;long n=0;for(long i=0;i<nout;i++)if((int)(i*B/nout)!=sk){A+=a[i];Bb+=b[i];C+=a[i]*b[i];n++;}A/=n;Bb/=n;C/=n;return (C-A*Bb)/(A*Bb);};
    full=est(-1);for(int q=0;q<B;q++){double y=est(q);s1+=y;s2+=y*y;}s1/=B;s2/=B;e=sqrt(max(0.,(s2-s1*s1)*(B-1)));return full;};
  printf("# group %d beta %g N %d l %d wall %s eps %g changed %zu nout %ld nsep %d nburn %d nmeas %d seed %s\n",G,bet,N,l,wall.c_str(),eps,ch.size(),nout,nsep,nb,nm,v[12]);
  for(int k=0;k<K;k++){double e,x=jk(w1[k],w2[k],e);double d=0,d2=0;for(long i=0;i<nout;i++){double t=w1[k][i]-w2[k][i];d+=t;d2+=t*t;}d/=nout;d2=sqrt(max(0.,d2/nout-d*d)/nout);
    printf("k %d near %zu chi2 %.3e err %.1e  bound P_k<=%.4f  hot-cold %.2e err %.1e\n",k+1,near[k].size(),x,e,.5*sqrt(max(0.,x)),d,d2);
    if(test){double ee,y=jk(ex,ex,ee);printf("EXACT chi2 %.3e  (difference from replica estimate in errors: %.2f)\n",y,(x-y)/e);}}
}
