// F11: |int prod_p tr U_p| for X = ALL plaquettes of the L^d torus (the most crowded closed set). Thermodynamic integration in s of prod|tr|^s, then <sign> at s=1.
#include <bits/stdc++.h>
using namespace std;typedef array<double,4>Q;mt19937_64 R;double rn(){return(R()>>11)*0x1p-53;}normal_distribution<double>G;
Q mul(const Q&a,const Q&b){return{a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3],a[0]*b[1]+a[1]*b[0]+a[2]*b[3]-a[3]*b[2],a[0]*b[2]-a[1]*b[3]+a[2]*b[0]+a[3]*b[1],a[0]*b[3]+a[1]*b[2]-a[2]*b[1]+a[3]*b[0]};}
Q cj(const Q&a){return{a[0],-a[1],-a[2],-a[3]};}Q rq(){Q q;double n=0;for(auto&x:q){x=G(R);n+=x*x;}n=sqrt(n);for(auto&x:q)x/=n;return q;}
int main(int c,char**v){int L=atoi(v[1]),d=atoi(v[2]);long n=atol(v[3]);R.seed(atoi(v[4]));int V=1;vector<int>P;for(int i=0;i<d;i++){P.push_back(V);V*=L;}auto up=[&](int x,int e){int k=x/P[e]%L;return x+((k+1)%L-k)*P[e];};
 vector<Q>U(V*d);for(auto&q:U)q=rq();struct Pl{int l[4];};vector<Pl>pl;vector<vector<int>>st(V*d);for(int x=0;x<V;x++)for(int a=0;a<d;a++)for(int b=a+1;b<d;b++){Pl p{{x*d+a,up(x,a)*d+b,up(x,b)*d+a,x*d+b}};for(int l:p.l)st[l].push_back(pl.size());pl.push_back(p);}
 auto tr=[&](int i){auto&p=pl[i];return 2*mul(mul(U[p.l[0]],U[p.l[1]]),mul(cj(U[p.l[2]]),cj(U[p.l[3]])))[0];};int np=pl.size();vector<double>t(np);for(int i=0;i<np;i++)t[i]=tr(i);
 const int K=10;static const double gx[10]={.0130467357,.0674683167,.1602952159,.2833023029,.4255628305,.5744371695,.7166976971,.8397047841,.9325316833,.9869532643},gw[10]={.0333356722,.0747256746,.1095431813,.1346333597,.1477621124,.1477621124,.1346333597,.1095431813,.0747256746,.0333356722};
 double I=0;double sg=0,sg2=0;for(int k=0;k<=K;k++){double s=k<K?gx[k]:1;long m=k<K?n:8*n;double A=0,S=0;vector<double>bl;double acc=0;for(long it=-m/5;it<m;it++){for(int l=0;l<V*d;l++){Q o=U[l];if(rn()<.5)U[l]=rq();else{Q e=rq();for(int j=0;j<4;j++)e[j]*=.6;e[0]+=1;double z=0;for(double x:e)z+=x*x;z=sqrt(z);for(auto&x:e)x/=z;U[l]=mul(e,o);}
    double r=0;double nt[8];int j=0;for(int i:st[l]){nt[j]=tr(i);r+=s*(log(fabs(nt[j])+1e-300)-log(fabs(t[i])+1e-300));j++;}if(log(rn()+1e-300)<r){j=0;for(int i:st[l])t[i]=nt[j++];}else U[l]=o;}
   if(it>=0){double a=0;int neg=0;for(double x:t){a+=log(fabs(x)+1e-300);neg^=x<0;}A+=a;acc+=neg?-1:1;if((it+1)%(m/20)==0){bl.push_back(acc/(m/20));acc=0;}}}
  if(k<K)I+=gw[k]*A/m;else{for(double b:bl)sg+=b/bl.size();for(double b:bl)sg2+=(b-sg)*(b-sg);sg2=sqrt(sg2/bl.size()/(bl.size()-1));}}
 double lz=I+log(fabs(sg));printf("L%d d%d np %d logZ_abs %.3f sign %.5f(%.5f) => g = |w/(2u)^n|^(1/n)/... per plaquette (int prod tr)^(1/n) = %.4f abs-version %.4f\n",L,d,np,I,sg,sg2,exp(lz/np),exp(I/np));}
