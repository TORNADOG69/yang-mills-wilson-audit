// Lane F F9: heat-bath MC of 4D Z2 gauge theory on L^4, measures <sigma_p>, q(u) = P(p in random even set). CHECKED label only.
#include <bits/stdc++.h>
using namespace std; int L;int main(int c,char**v){L=atoi(v[1]);double u=atof(v[2]);int n=atoi(v[3]);double b=atanh(u);int V=L*L*L*L;vector<signed char>s(V*4,1);
 mt19937_64 R(12345+(int)(u*1e6));auto rnd=[&]{return (R()>>11)*0x1p-53;};vector<int>nn(V*8);int P[5]={1,L,L*L,L*L*L,V};
 for(int x=0;x<V;x++)for(int d=0;d<4;d++){int k=(x/P[d])%L;nn[x*8+d]=x+((k+1)%L-k)*P[d];nn[x*8+4+d]=x+((k+L-1)%L-k)*P[d];}
 for(auto&t:s)if(rnd()<.5)t=-1;double pr[7];for(int k=0;k<7;k++){int h=2*k-6;pr[k]=1/(1+exp(-2*b*h));}
 vector<double>bl;double acc=0;int nb=n/40;for(int it=-n/10;it<n;it++){for(int d=0;d<4;d++)for(int x=0;x<V;x++){int h=0;int y=nn[x*8+d];for(int e=0;e<4;e++)if(e!=d){h+=s[x*4+e]*s[nn[x*8+e]*4+d]*s[y*4+e];int z=nn[x*8+4+e];h+=s[z*4+e]*s[z*4+d]*s[nn[z*8+d]*4+e];}s[x*4+d]=rnd()<pr[(h+6)/2]?1:-1;}
  if(it>=0){long E=0;for(int x=0;x<V;x++)for(int d=0;d<4;d++)for(int e=d+1;e<4;e++)E+=s[x*4+d]*s[nn[x*8+d]*4+e]*s[nn[x*8+e]*4+d]*s[x*4+e];acc+=(double)E/(6*V);if((it+1)%nb==0){bl.push_back(acc/nb);acc=0;}}}
 double m=0,w=0;for(double t:bl)m+=t/bl.size();for(double t:bl)w+=(t-m)*(t-m);w=sqrt(w/bl.size()/(bl.size()-1));double q=(u*m-u*u)/(1-u*u),dq=u*w/(1-u*u);
 printf("L %d u %.3f <s_p> %.6f(%.6f) q %.6f(%.6f) u(1-3q)^2 %.5f\n",L,u,m,w,q,dq,u*(1-3*q)*(1-3*q));}
