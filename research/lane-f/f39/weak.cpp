// Box V of side L (interior vertices), frozen shell of constant abelian flux theta per 01-plaquette (U_1(x)=exp(i s3 theta x0/2)).
// Swapping planes 01 <-> 23 gives a second good exterior not gauge equivalent to the first (theta -> -theta IS gauge equivalent in SU(2)).
// D(z) = <P23 - P01>/(1-cos(theta/2)) for free plaquettes at depth z. Classical (free field, no renormalization) value 1 at every depth.
// weak-field version: observable measured on a COPY smoothed by nf Euler flow steps of 1/16 inside V (shell frozen); one measurement every ev sweeps.
// args: L beta theta sweeps seed group(2=SU2,1=U1) start(0 random,1 background) nf ev
#include <bits/stdc++.h>
using namespace std;struct Q{double a,b,c,d;};
static inline Q mul(Q x,Q y){return{x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(Q x){return{x.a,-x.b,-x.c,-x.d};}
mt19937_64 R;double rn(){return (R()>>11)*(1./9007199254740992.)+1e-17;}
int main(int c,char**v){int L=atoi(v[1]);double be=atof(v[2]),th=atof(v[3]);long ns=atol(v[4]);R.seed(atoi(v[5]));int g=atoi(v[6]),st=atoi(v[7]),nf=atoi(v[8]),ev=atoi(v[9]);
 int S=L+2,nv=S*S*S*S,str[4]={S*S*S,S*S,S,1};auto co=[&](int i,int k){return i/str[k]%S;};vector<char>in(nv);
 for(int i=0;i<nv;i++){in[i]=1;for(int k=0;k<4;k++)if(co(i,k)==0||co(i,k)==S-1)in[i]=0;}
 vector<Q>U(nv*4,Q{1,0,0,0});vector<int>V;normal_distribution<double>G;double x0=(S-1)/2.;
 // P = U0(x)U1(x+0)U0(x+1)^-1 U1(x)^-1 ; angle theta/2 in U1
 for(int i=0;i<nv;i++)for(int d=0;d<4;d++)if(co(i,d)<S-1){Q b{1,0,0,0};if(d==1){double a=th/2*(co(i,0)-x0);b=Q{cos(a),0,0,sin(a)};}U[i*4+d]=b;
  if(in[i]||in[i+str[d]]){V.push_back(i*4+d);if(!st){if(g==2){double x[4]={G(R),G(R),G(R),G(R)},n=sqrt(x[0]*x[0]+x[1]*x[1]+x[2]*x[2]+x[3]*x[3]);U[i*4+d]=Q{x[0]/n,x[1]/n,x[2]/n,x[3]/n};}else{double a=2*M_PI*rn();U[i*4+d]=Q{cos(a),0,0,sin(a)};}}}}
 auto sweep=[&]{for(int l:V){int i=l/4,d=l%4,j=i+str[d];double A[4]={0,0,0,0};for(int e=0;e<4;e++)if(e!=d){int q=co(i,e);
   if(q<S-1){Q w=mul(U[j*4+e],mul(cj(U[(i+str[e])*4+d]),cj(U[i*4+e])));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}
   if(q>0){int m=i-str[e];Q w=mul(cj(U[(m+str[d])*4+e]),mul(cj(U[m*4+d]),U[m*4+e]));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}}
   double k=sqrt(A[0]*A[0]+A[1]*A[1]+A[2]*A[2]+A[3]*A[3])+1e-300,z=be*k;
   if(g==2){double x,e=exp(-2*z);while(1){x=1+log(e+rn()*(1-e))/z;double t=rn();if(t*t<=1-x*x)break;}double s=sqrt(max(0.,1-x*x)),ct=2*rn()-1,f=2*M_PI*rn(),q=sqrt(1-ct*ct);U[l]=mul(Q{x,s*ct,s*q*cos(f),s*q*sin(f)},Q{A[0]/k,-A[1]/k,-A[2]/k,-A[3]/k});}
   else{ // von Mises (Best-Fisher)
    double t=1+sqrt(1+4*z*z),r=(t-sqrt(2*t))/(2*z),s=(1+r*r)/(2*r),f;while(1){double u=cos(M_PI*rn());f=(1+s*u)/(s+u);double cc=z*(s-f),w=rn();if(cc*(2-cc)-w>0||log(cc/w)+1-cc>=0)break;}double a=acos(max(-1.,min(1.,f)));if(rn()<.5)a=-a;U[l]=mul(Q{cos(a),0,0,sin(a)},Q{A[0]/k,0,0,-A[3]/k});}}};
 auto flow=[&]{vector<Q>N(V.size());for(int s=0;s<nf;s++){for(size_t t=0;t<V.size();t++){int l=V[t],i=l/4,d=l%4,j=i+str[d];double A[4]={0,0,0,0};for(int e=0;e<4;e++)if(e!=d){int q=co(i,e);
   if(q<S-1){Q w=mul(U[j*4+e],mul(cj(U[(i+str[e])*4+d]),cj(U[i*4+e])));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}
   if(q>0){int m=i-str[e];Q w=mul(cj(U[(m+str[d])*4+e]),mul(cj(U[m*4+d]),U[m*4+e]));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}}
   Q w=mul(U[l],Q{A[0],A[1],A[2],A[3]});double e=1./16,n=sqrt(w.b*w.b+w.c*w.c+w.d*w.d)+1e-300,sn=-sin(e*n)/n;N[t]=mul(Q{cos(e*n),sn*w.b,sn*w.c,sn*w.d},U[l]);}
   for(size_t t=0;t<V.size();t++)U[V[t]]=N[t];}};
 auto P=[&](int i,int d,int e){return mul(mul(U[i*4+d],U[(i+str[d])*4+e]),mul(cj(U[(i+str[e])*4+d]),cj(U[i*4+e]))).a;};
 // depth of a plaquette = min over its 4 corners and 4 coordinates of distance to the shell; >=1 means all corners interior
 int nz=S/2;vector<array<int,2>>pl[8];vector<vector<array<int,3>>>Z(nz);for(int i=0;i<nv;i++)for(auto de:{array<int,2>{0,1},array<int,2>{2,3}}){int d=de[0],e=de[1];if(co(i,d)>=S-1||co(i,e)>=S-1)continue;int z=1e9;for(int k=0;k<4;k++){int q=co(i,k);z=min(z,q);z=min(z,S-1-q-((k==d||k==e)?1:0));}if(z>=0)Z[z].push_back({i,d,e});}
 int h=max(1,(int)lround(L/3.)),lo=(S-1-h)/2;vector<array<int,3>>cb;for(auto&zz:Z)for(auto&p:zz){bool ok=1;for(int k=0;k<4;k++){int q=co(p[0],k),e=(k==p[1]||k==p[2]);if(q<lo||q+e>lo+h)ok=0;}if(ok)cb.push_back(p);}double c1=0,c2=0;
 const int nb=20;vector<vector<double>>bl;vector<double>a(nz,0.);for(long t=0;t<ns/5;t++)sweep();
 ns/=ev;for(long t=0;t<ns;t++){for(int k=0;k<ev;k++)sweep();vector<Q>keep=U;flow();for(int z=1;z<nz;z++){double s[2]={0,0};int n[2]={0,0};for(auto&p:Z[z]){int w=p[1]==0;s[w]+=P(p[0],p[1],p[2]);n[w]++;}if(n[0]&&n[1])a[z]+=s[0]/n[0]-s[1]/n[1];}{double q=0;for(auto&p:cb)q+=P(p[0],p[1],p[2])*(p[1]==0?-1:1);q/=cb.size()/2.;c1+=q/ns;c2+=q*q/ns;}U=keep;if((t+1)%(ns/nb)==0){for(auto&x:a)x/=ns/nb;bl.push_back(a);fill(a.begin(),a.end(),0.);}}
 printf("nf %d ",nf);printf("g %d L %d beta %.2f theta %.4f st %d seed %s D(z):",g,L,be,th,st,v[5]);double cl=1-cos(th/2);for(int z=1;z<nz;z++){double m=0,e=0;for(auto&b:bl)m+=b[z]/nb;for(auto&b:bl)e+=pow(b[z]-m,2);printf(" %d:%.4f(%.4f)",z,m/cl,sqrt(e/nb/(nb-1))/cl);}{double va=c2-c1*c1;printf(" | central block side %d: mean/cl %.4f sd/cl %.3f TV>= %.5f",h,c1/cl,sqrt(va)/cl,c1*c1/(c1*c1+va));}puts("");}
