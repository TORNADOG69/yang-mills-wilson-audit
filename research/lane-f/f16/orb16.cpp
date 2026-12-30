// Lane F F15: gauge-orbit Dobrushin-Shlosman block test, 4D SU(2), weight exp(beta * 1/2 tr U_p).
// Block V = all links with >= 1 end in {1..L}^4. Boundary links b = links with both ends outside sharing a plaquette with V.
// For a unit rotation of b the response density is delta_a = -beta * (plaquette holonomy component a). D_b = transport cost (sum over links of |v_l|),
// v = grad phi, phi from a Galerkin solve of -div(mu grad phi) = mu delta in the span of nearby plaquette components (cost = estimate of an UPPER bound, up to
// the Galerkin residual) and lower bound D >= Cov(phi,delta)/max_l,conf |grad_l phi|. Criterion: Gamma = sum_b D_b / |V| < 1.
// usage: orb L beta bdry nsamp nb seed [file]   bdry: cold haar pi rand vort file
#include <bits/stdc++.h>
using namespace std;struct Q{double a,b,c,d;};static inline Q mul(const Q&x,const Q&y){return{x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(const Q&x){return{x.a,-x.b,-x.c,-x.d};}
mt19937_64 R;static inline double rn(){return((R()>>11)+.5)*0x1p-53;}normal_distribution<double>G;Q rq(){Q q{G(R),G(R),G(R),G(R)};double n=sqrt(q.a*q.a+q.b*q.b+q.c*q.c+q.d*q.d);return{q.a/n,q.b/n,q.c/n,q.d/n};}
int L,S;double be;int vid(const int*x){return((x[0]*S+x[1])*S+x[2])*S+x[3];}
struct P{int l[4];int v0;};// holonomy U0 U1 U2^-1 U3^-1 starting at v0
vector<Q>U;vector<P>pl;vector<vector<int>>st;vector<char>inV;vector<int>Vl;vector<int>ext;
Q heat(const Q&A){double k=sqrt(A.a*A.a+A.b*A.b+A.c*A.c+A.d*A.d);double z=be*k;if(z<1e-9)return rq();double x,e=exp(-2*z);while(1){x=1+log(e+rn()*(1-e))/z;double t=rn();if(t*t<=1-x*x)break;}
 double s=sqrt(max(0.,1-x*x)),c=2*rn()-1,f=2*M_PI*rn(),q=sqrt(1-c*c);Q h{x,s*c,s*q*cos(f),s*q*sin(f)};Q Ai{A.a/k,-A.b/k,-A.c/k,-A.d/k};return mul(h,Ai);}
// staple: tr(U * W) with W product of others so that plaquette trace = Re(U W)
Q rest(const P&p,int l){// Re(P)=Re(U_l^{+-1} W); return W' with Re(U_l W')
 Q a=U[p.l[0]],b=U[p.l[1]],c=U[p.l[2]],d=U[p.l[3]];if(p.l[0]==l)return mul(b,mul(cj(c),cj(d)));if(p.l[1]==l)return mul(cj(c),mul(cj(d),a));if(p.l[2]==l)return cj(mul(cj(d),mul(a,b)));return cj(mul(mul(a,b),cj(c)));}
void sweep(){for(int l:Vl){Q A{0,0,0,0};for(int i:st[l]){Q w=rest(pl[i],l);A.a+=w.a;A.b+=w.b;A.c+=w.c;A.d+=w.d;}U[l]=heat(A);}}
int main(int c,char**v){L=atoi(v[1]);be=atof(v[2]);string bd=v[3];long ns=atol(v[4]);int nb=atoi(v[5]);R.seed(atoi(v[6]));S=L+2;int nv=S*S*S*S;U.assign(nv*4,Q{1,0,0,0});st.resize(nv*4);inV.assign(nv*4,0);vector<char>in(nv),ok(nv*4,0);int x[4];
 for(int i=0;i<nv;i++){int t=i;bool z=true;for(int k=3;k>=0;k--){x[k]=t%S;t/=S;if(x[k]<1||x[k]>L)z=false;}in[i]=z;}
 int str[4]={S*S*S,S*S,S,1};auto co=[&](int i,int k){return i/str[k]%S;};
 for(int i=0;i<nv;i++)for(int d=0;d<4;d++)if(co(i,d)<S-1){ok[i*4+d]=1;if(in[i]||in[i+str[d]]){inV[i*4+d]=1;Vl.push_back(i*4+d);}}
 set<int>B;for(int i=0;i<nv;i++)for(int d=0;d<4;d++)for(int e=d+1;e<4;e++)if(co(i,d)<S-1&&co(i,e)<S-1){int j=i+str[d]+str[e];if(!(in[i]||in[i+str[d]]||in[i+str[e]]||in[j]))continue;
   // start at an outer vertex if possible
   P best{{i*4+d,(i+str[d])*4+e,(i+str[e])*4+d,i*4+e},i};pl.push_back(best);ext.push_back(!(in[i]&&in[i+str[d]]&&in[i+str[e]]&&in[j]));int id=pl.size()-1;for(int l:best.l)st[l].push_back(id);for(int l:best.l)if(!inV[l])B.insert(l);}
 // boundary
 auto coord=[&](int l,int k){return co(l/4,k);};for(int l=0;l<nv*4;l++)if(ok[l]){if(inV[l]){U[l]=rq();continue;}int d=l%4;if(bd=="haar")U[l]=rq();else if(bd=="rand")U[l]=Q{rn()<.5?1.:-1.,0,0,0};
   else if(bd=="pi"){int s=0;for(int k=0;k<d;k++)s+=coord(l,k);U[l]=Q{s&1?-1.:1.,0,0,0};}else if(bd=="vort"){if(d==1&&coord(l,0)>=S/2&&coord(l,1)==0)U[l]=Q{-1,0,0,0};}}
 if(bd=="file"){ifstream f(v[7]);int l;Q q;while(f>>l>>q.a>>q.b>>q.c>>q.d)U[l]=q;}
 vector<int>bl(B.begin(),B.end());printf("L %d beta %.2f %s |V| %zu nb %zu plaq %zu",L,be,bd.c_str(),Vl.size(),bl.size(),pl.size());
 for(int t=0;t<300;t++)sweep();double gam=0,glo=0;double mxD=0;int cnt=0;shuffle(bl.begin(),bl.end(),R);if(nb>(int)bl.size())nb=bl.size();
 auto evalD=[&](int b,long ns,double&lo){// plaquettes through b, then neighbours of their V links
  set<int>ps(st[b].begin(),st[b].end());vector<int>p0(st[b].begin(),st[b].end());for(int i:p0)for(int l:pl[i].l)if(inV[l])for(int j:st[l])ps.insert(j);if(getenv("RING2")){set<int>q=ps;for(int i:q)for(int l:pl[i].l)if(inV[l])for(int j:st[l])ps.insert(j);}
  vector<pair<int,int>>f;// (plaq, comp) comp 0 = trace; 1..3 comps when some vertex is outside
  auto based=[&](int i,int&sh){const P&p=pl[i];int vs[4]={p.v0,p.v0+0,0,0};int d=p.l[0]%4,e=p.l[3]%4;vs[1]=p.v0+str[d];vs[2]=vs[1]+str[e];vs[3]=p.v0+str[e];for(sh=0;sh<4;sh++)if(!in[vs[sh]])return true;sh=0;return false;};
  for(int i:ps){int sh;bool o=based(i,sh);f.push_back({i,0});if(o)for(int k=1;k<4;k++)f.push_back({i,k});}int nf=f.size();
  map<int,int>lk;for(int i:ps)for(int l:pl[i].l)if(inV[l])lk.insert({l,0});int nl=0;for(auto&z:lk)z.second=nl++;
  vector<double>A(nf*nf,0),C(nf*3,0),m(nf,0);double dm[3]={0,0,0};vector<double>fv(nf),g((size_t)nf*nl*3);double dl[3];
  auto evalu=[&](){fill(g.begin(),g.end(),0.);for(int q=0;q<nf;){int i=f[q].first;int sh;bool o=based(i,sh);const P&p=pl[i];Q s[4]={U[p.l[0]],U[p.l[1]],cj(U[p.l[2]]),cj(U[p.l[3]])};int nc=o?4:1;Q pre{1,0,0,0};Q suf[5];suf[4]=Q{1,0,0,0};for(int k=3;k>=0;k--)suf[k]=mul(s[(sh+k)%4],suf[k+1]);Q H=suf[0];double*hh=&H.a;for(int k=0;k<nc;k++)fv[q+k]=hh[k];
     for(int k=0;k<4;k++){int w=(sh+k)%4,l=p.l[w];if(inV[l]){int li=lk[l];bool inv=w>=2;for(int a=0;a<3;a++){Q t{0,a==0?1.:0.,a==1?1.:0.,a==2?1.:0.};/* U->e^{t}U ; U^-1 -> U^-1 e^{-t} */Q D=inv?mul(pre,mul(s[w],mul(Q{0,-t.b,-t.c,-t.d},suf[k+1]))):mul(pre,mul(t,suf[k]));double*dd=&D.a;for(int z=0;z<nc;z++)g[((size_t)(q+z)*nl+li)*3+a]=dd[z];}}pre=mul(pre,s[w]);}q+=nc;}
     for(int a=0;a<3;a++)dl[a]=0;for(int i:p0){Q W=mul(U[b],rest(pl[i],b));dl[0]-=be*W.b;dl[1]-=be*W.c;dl[2]-=be*W.d;}};
  long n1=ns/2;for(long t=0;t<n1;t++){sweep();evalu();for(int i=0;i<nf;i++){m[i]+=fv[i];for(int a=0;a<3;a++)C[i*3+a]+=fv[i]*dl[a];double*gi=&g[(size_t)i*nl*3];for(int j=0;j<=i;j++){double*gj=&g[(size_t)j*nl*3];double s=0;for(int k=0;k<nl*3;k++)s+=gi[k]*gj[k];A[i*nf+j]+=s;}}for(int a=0;a<3;a++)dm[a]+=dl[a];}
  for(int i=0;i<nf;i++){for(int a=0;a<3;a++)C[i*3+a]=C[i*3+a]/n1-m[i]/n1*dm[a]/n1;for(int j=0;j<=i;j++)A[i*nf+j]/=n1;A[i*nf+i]*=1.0005;A[i*nf+i]+=1e-6;}
  // Cholesky
  for(int i=0;i<nf;i++)for(int j=0;j<=i;j++){double s=A[i*nf+j];for(int k=0;k<j;k++)s-=A[i*nf+k]*A[j*nf+k];A[i*nf+j]=i==j?sqrt(max(s,1e-12)):s/A[j*nf+j];}
  for(int a=0;a<3;a++){for(int i=0;i<nf;i++){double s=C[i*3+a];for(int k=0;k<i;k++)s-=A[i*nf+k]*C[k*3+a];C[i*3+a]=s/A[i*nf+i];}for(int i=nf-1;i>=0;i--){double s=C[i*3+a];for(int k=i+1;k<nf;k++)s-=A[k*nf+i]*C[k*3+a];C[i*3+a]=s/A[i*nf+i];}}
  double cost[3]={0,0,0},cv[3]={0,0,0},mp[3]={0,0,0},md[3]={0,0,0},mg[3]={0,0,0},nd=0;for(long t=0;t<n1;t++){sweep();evalu();for(int a=0;a<3;a++){double ph=0;for(int i=0;i<nf;i++)ph+=C[i*3+a]*fv[i];cv[a]+=ph*dl[a];mp[a]+=ph;md[a]+=dl[a];for(int l=0;l<nl;l++){double w[3]={0,0,0};for(int i=0;i<nf;i++){double ca=C[i*3+a];double*gi=&g[((size_t)i*nl+l)*3];w[0]+=ca*gi[0];w[1]+=ca*gi[1];w[2]+=ca*gi[2];}double n=sqrt(w[0]*w[0]+w[1]*w[1]+w[2]*w[2]);cost[a]+=n;mg[a]=max(mg[a],n);}}}
  double D=0;lo=0;for(int a=0;a<3;a++){D=max(D,cost[a]/n1);lo=max(lo,(cv[a]/n1-mp[a]/n1*md[a]/n1)/mg[a]);}return D;};
 // F16: environment CLS = face | edge | corner selects b by the number of its transverse coordinates on the rim; adversary confirms every gain with fresh samples.
 if(getenv("CLS")){string cl=getenv("CLS");vector<int>w;for(int b:bl){int vx=b/4,d=b%4,out=0,rim=0;for(int k=0;k<4;k++){int q=co(vx,k);if(q==0||q==S-1){if(k!=d)out++;}else if(k!=d&&(q==1||q==L))rim++;}int q=co(vx,d);bool end=(q==0||q+1==S-1);if(out>1)end=true;
    if(cl=="face"?(!end&&(L<3||rim==0)):cl=="edge"?(!end&&rim==1):(end&&rim==2-(out>1)))w.push_back(b);}bl=w;if(nb>(int)bl.size())nb=bl.size();printf(" cls %s %zu",cl.c_str(),bl.size());if(bl.empty()){puts(" none");return 0;}}
 if(getenv("TAIL")){// response of every plaquette trace in the block to a unit rotation of b, two independent halves, binned by distance
   for(int ib=0;ib<nb;ib++){int b=bl[ib];int np=pl.size();vector<double>m(np*2,0),C(np*6,0);double dm[2][3]={};long n=ns/2;auto mid=[&](int v,int d,int e,double*z){for(int k=0;k<4;k++)z[k]=co(v,k)+((k==d||k==e)?.5:0);};double zb[4];mid(b/4,b%4,-1,zb);vector<double>tr(np);
     for(int h=0;h<2;h++){for(int z=0;z<100;z++)sweep();for(long t=0;t<n;t++){sweep();double dl[3]={0,0,0};for(int i:st[b]){Q W=mul(U[b],rest(pl[i],b));dl[0]-=be*W.b;dl[1]-=be*W.c;dl[2]-=be*W.d;}for(int a=0;a<3;a++)dm[h][a]+=dl[a];
       for(int i=0;i<np;i++){const P&p=pl[i];Q x=mul(U[p.l[0]],U[p.l[1]]),y=mul(U[p.l[3]],U[p.l[2]]);double r=x.a*y.a+x.b*y.b+x.c*y.c+x.d*y.d;m[i*2+h]+=r;for(int a=0;a<3;a++)C[i*6+h*3+a]+=r*dl[a];}}}
     map<int,array<double,3>>H;for(int i=0;i<np;i++){double z[4];int d=pl[i].l[0]%4,e=pl[i].l[3]%4;mid(pl[i].v0,d,e,z);double r=0;for(int k=0;k<4;k++)r+=(z[k]-zb[k])*(z[k]-zb[k]);r=sqrt(r);double c[2][3];for(int h=0;h<2;h++)for(int a=0;a<3;a++)c[h][a]=C[i*6+h*3+a]/n-m[i*2+h]/n*dm[h][a]/n;double n2=0,dot=0;for(int a=0;a<3;a++){n2+=c[1][a]*c[1][a];dot+=c[0][a]*c[1][a];}auto&q=H[(int)floor(r*2+.01)];q[0]+=dot/sqrt(n2+1e-300);q[1]+=1;q[2]+=dot;}
     printf("\n b %d:",b);for(auto&z:H)printf(" d%.1f n%.0f S%.4f rms%.5f;",z.first/2.,z.second[1],z.second[0],sqrt(fabs(z.second[2])/z.second[1])*(z.second[2]<0?-1:1));fflush(stdout);}puts("");return 0;}
 if(getenv("GAUGE")){// control: random gauge transformation at the outer vertices must not change D
   for(int i=0;i<nv;i++)if(!in[i]){Q g=rq();for(int d=0;d<4;d++){if(ok[i*4+d])U[i*4+d]=mul(g,U[i*4+d]);if(co(i,d)>0&&ok[(i-str[d])*4+d])U[(i-str[d])*4+d]=mul(U[(i-str[d])*4+d],cj(g));}}printf(" gauged");}
 if(c>8&&string(v[7])=="adv"){double tmax=atof(v[8]);auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};int b=bl[0];if(getenv("BB"))b=atoi(getenv("BB"));
   set<int>n1s,n2;for(int i:st[b])for(int l:pl[i].l)for(int j:st[l])for(int m:pl[j].l)if(!inV[m]&&m!=b)n1s.insert(m);n2=n1s;for(int i:st[b])for(int l:pl[i].l)for(int j:st[l])for(int m:pl[j].l)if(inV[m])for(int k:st[m])for(int h:pl[k].l)if(!inV[h]&&h!=b)n2.insert(h);
   vector<int>a1(n1s.begin(),n1s.end()),a2(n2.begin(),n2.end());bool sg=getenv("SIGNS");if(sg){for(int l:a2)U[l]=Q{rn()<.5?1.:-1.,0,0,0};U[b]=Q{1,0,0,0};}
   for(int z=0;z<200;z++)sweep();double lo;double cur=evalD(b,2*ns,lo),first=cur;int t=0,acc=0;while(el()<tmax){t++;auto sv=U;int k=1+(rn()<.35)*(1+(int)(3*rn()));for(int z=0;z<k;z++){auto&A=rn()<.75?a1:a2;int l=A[(int)(rn()*A.size())];if(sg&&rn()<.85)U[l]=Q{-U[l].a,-U[l].b,-U[l].c,-U[l].d};else{Q r=rq();double e=rn()<.4?10:.6;Q h{1,e*r.b,e*r.c,e*r.d};double n=sqrt(h.a*h.a+h.b*h.b+h.c*h.c+h.d*h.d);U[l]=mul(Q{h.a/n,h.b/n,h.c/n,h.d/n},U[l]);}}
     for(int z=0;z<30;z++)sweep();double d=evalD(b,ns,lo);bool good=false;if(d>cur){double e=evalD(b,2*ns,lo);double m=(d+2*e)/3;if(e>cur&&m>cur){cur=e;good=true;acc++;}}if(!good){for(size_t l=0;l<U.size();l++)if(!inV[l])U[l]=sv[l];}}
   for(int z=0;z<200;z++)sweep();double f=evalD(b,ns*(L>2?6:15),lo);printf(" b %d | ADV start %.3f steps %d acc %d final D %.4f lower %.4f\n",b,first,t,acc,f,lo);if(c>9){ofstream o(v[9]);o.precision(17);for(size_t l=0;l<U.size();l++)if(ok[l]&&!inV[l])o<<l<<' '<<U[l].a<<' '<<U[l].b<<' '<<U[l].c<<' '<<U[l].d<<"\n";}return 0;}
 if(getenv("BB")){bl[0]=atoi(getenv("BB"));nb=1;}
 for(int ib=0;ib<nb;ib++){int b=bl[ib];double lo;double D=evalD(b,ns,lo);gam+=D;glo+=lo;mxD=max(mxD,D);cnt++;}
 printf(" | D mean %.4f max %.4f lower %.4f (first order .283b = %.3f) => Gamma %.3f (lower %.3f)\n",gam/cnt,mxD,glo/cnt,.283*be,gam/cnt*bl.size()/Vl.size(),glo/cnt*bl.size()/Vl.size());}
