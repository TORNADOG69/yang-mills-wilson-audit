// Box V of side L (interior vertices), frozen shell of constant abelian flux theta per 01-plaquette (U_1(x)=exp(i s3 theta x0/2)).
// Swapping planes 01 <-> 23 gives a second good exterior not gauge equivalent to the first (theta -> -theta IS gauge equivalent in SU(2)).
// D(z) = <P23 - P01>/(1-cos(theta/2)) for free plaquettes at depth z. Classical (free field, no renormalization) value 1 at every depth.
// weak-field version, LOCAL observable: the links of a central cube of side h are copied, smoothed by nf Euler flow steps of 1/16 using ONLY plaquettes inside the cube
// (so the observable is a function of the cube's own field), then f = mean(P23) - mean(P01) over the cube. R = <f>/f(classical flux field, same smoothing).
// args: L beta theta sweeps seed group(2=SU2,1=U1) start(0 random,1 background) nf ev h ; L-h must be odd
#include <bits/stdc++.h>
using namespace std;struct Q{double a,b,c,d;};
static inline Q mul(Q x,Q y){return{x.a*y.a-x.b*y.b-x.c*y.c-x.d*y.d,x.a*y.b+x.b*y.a+x.c*y.d-x.d*y.c,x.a*y.c-x.b*y.d+x.c*y.a+x.d*y.b,x.a*y.d+x.b*y.c-x.c*y.b+x.d*y.a};}
static inline Q cj(Q x){return{x.a,-x.b,-x.c,-x.d};}
mt19937_64 R;double rn(){return (R()>>11)*(1./9007199254740992.)+1e-17;}
int main(int c,char**v){int L=atoi(v[1]);double be=atof(v[2]),th=atof(v[3]);long ns=atol(v[4]);R.seed(atoi(v[5]));int g=atoi(v[6]),st=atoi(v[7]),nf=atoi(v[8]),ev=atoi(v[9]),h=atoi(v[10]);if((L-h)%2==0)return 1;
 int S=L+2,nv=S*S*S*S,str[4]={S*S*S,S*S,S,1};auto co=[&](int i,int k){return i/str[k]%S;};vector<char>in(nv);
 for(int i=0;i<nv;i++){in[i]=1;for(int k=0;k<4;k++)if(co(i,k)==0||co(i,k)==S-1)in[i]=0;}
 vector<Q>U(nv*4,Q{1,0,0,0});vector<int>V;normal_distribution<double>G;double x0=(S-1)/2.;int sd=getenv("SD")?atoi(getenv("SD")):0;
 // P = U0(x)U1(x+0)U0(x+1)^-1 U1(x)^-1 ; angle theta/2 in U1
 for(int i=0;i<nv;i++)for(int d=0;d<4;d++)if(co(i,d)<S-1){Q b{1,0,0,0};if(d==1){double a=th/2*(co(i,0)-x0);b=Q{cos(a),0,0,sin(a)};}if(sd&&d==3){double a=sd*th/2*(co(i,2)-x0);b=Q{cos(a),0,0,sin(a)};}U[i*4+d]=b;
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
 int lo=(S-1-h)/2,hi=lo+h;vector<char>cu(nv);for(int i=0;i<nv;i++){cu[i]=1;for(int k=0;k<4;k++)if(co(i,k)<lo||co(i,k)>hi)cu[i]=0;}
 vector<int>C;for(int i=0;i<nv;i++)if(cu[i])for(int d=0;d<4;d++)if(co(i,d)<hi)C.push_back(i*4+d);
 auto meas=[&]{vector<Q>keep(C.size()),N(C.size());for(size_t t=0;t<C.size();t++)keep[t]=U[C[t]];
  for(int s=0;s<nf;s++){for(size_t t=0;t<C.size();t++){int l=C[t],i=l/4,d=l%4,j=i+str[d];double A[4]={0,0,0,0};for(int e=0;e<4;e++)if(e!=d){int q=co(i,e);
   if(q<hi){Q w=mul(U[j*4+e],mul(cj(U[(i+str[e])*4+d]),cj(U[i*4+e])));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}
   if(q>lo){int m=i-str[e];Q w=mul(cj(U[(m+str[d])*4+e]),mul(cj(U[m*4+d]),U[m*4+e]));A[0]+=w.a;A[1]+=w.b;A[2]+=w.c;A[3]+=w.d;}}
   Q w=mul(U[l],Q{A[0],A[1],A[2],A[3]});double e=1./16,n=sqrt(w.b*w.b+w.c*w.c+w.d*w.d)+1e-300,sn=-sin(e*n)/n;N[t]=mul(Q{cos(e*n),sn*w.b,sn*w.c,sn*w.d},U[l]);}
   for(size_t t=0;t<C.size();t++)U[C[t]]=N[t];}
  double f=0;int n=0;
 if(sd){auto F=[&](int i,int d,int e,double*o){o[0]=o[1]=o[2]=0;auto add=[&](Q w){o[0]+=w.b/4;o[1]+=w.c/4;o[2]+=w.d/4;};
   int m=i-str[d],p=i-str[e],r=m-str[e];
   Q a=mul(mul(U[i*4+d],U[(i+str[d])*4+e]),mul(cj(U[(i+str[e])*4+d]),cj(U[i*4+e])));add(a);
   a=mul(mul(U[i*4+e],cj(U[(m+str[e])*4+d])),mul(cj(U[m*4+e]),U[m*4+d]));add(a);
   a=mul(mul(cj(U[m*4+d]),cj(U[r*4+e])),mul(U[r*4+d],U[p*4+e]));add(a);
   a=mul(mul(cj(U[p*4+e]),U[p*4+d]),mul(U[(p+str[d])*4+e],cj(U[i*4+d])));add(a);};
  for(int i=0;i<nv;i++){bool ok=1;for(int k=0;k<4;k++)if(co(i,k)<=lo||co(i,k)>=hi)ok=0;if(!ok)continue;double a[3],b[3];auto dt=[&]{return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];};
   F(i,0,1,a);F(i,2,3,b);f+=dt();F(i,0,2,a);F(i,1,3,b);f-=dt();F(i,0,3,a);F(i,1,2,b);f+=dt();n++;}}
 else for(int i=0;i<nv;i++)if(cu[i]){if(co(i,0)<hi&&co(i,1)<hi){f-=P(i,0,1);n++;}if(co(i,2)<hi&&co(i,3)<hi)f+=P(i,2,3);}
  for(size_t t=0;t<C.size();t++)U[C[t]]=keep[t];return f/n;};
 vector<Q>sv=U;for(int i=0;i<nv;i++)for(int d=0;d<4;d++)if(co(i,d)<S-1){Q b{1,0,0,0};if(d==1){double a=th/2*(co(i,0)-x0);b=Q{cos(a),0,0,sin(a)};}if(sd&&d==3){double a=sd*th/2*(co(i,2)-x0);b=Q{cos(a),0,0,sin(a)};}U[i*4+d]=b;}double cl=meas();U=sv;
 const char*sf=getenv("SER");FILE*fo=sf?fopen(sf,"w"):0;const int nb=20;ns/=ev;double M=0,V2=0;vector<double>bm(nb);for(long t=0;t<ns*ev/5;t++)sweep();for(long t=0;t<ns;t++){for(int k=0;k<ev;k++)sweep();double f=meas();if(fo)fprintf(fo,"%.8g\n",f);M+=f/ns;V2+=f*f/ns;bm[min<long>(nb-1,t*nb/ns)]+=f*nb/ns;}
 double va=V2-M*M,e=0;for(double b:bm)e+=pow(b-M,2);e=sqrt(e/nb/(nb-1));
 // error of the TV bound T=M^2/(M^2+va) from the error of M
 double T=M*M/(M*M+va),dT=2*fabs(M)*va/pow(M*M+va,2)*e;
 printf("g %d L %d beta %.2f theta %.4f h %d nf %d st %d seed %s cl/unsm %.3f R %.4f(%.4f) TV>= %.4f(%.4f)\n",g,L,be,th,h,nf,st,v[5],cl/(1-cos(th/2)),M/cl,e/cl,T,dT);}
