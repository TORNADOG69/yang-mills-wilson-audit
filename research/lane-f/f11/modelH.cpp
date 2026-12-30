// F11: MC of the majorant gas itself: closed plaquette sets S (boundaries of cube sets) on L^4 with weight c^{|S|} prod_v phi_v(S) e^{a L(S)}, c=u.
// phi_v = 2^{k/4} E_v^{1/2}. Reports density q_H, component areas, and the share of components with a crowded vertex (k>=7).
#include <bits/stdc++.h>
using namespace std;int L,V;int P[5];int idx[4][4];int main(int c,char**v){L=atoi(v[1]);double u=atof(v[2]),a=atof(v[3]);int n=atoi(v[4]);bool haar=atoi(v[5]);V=L*L*L*L;for(int i=0,p=1;i<5;i++,p*=L)P[i]=p;
 ifstream f("/tmp/f11/tab.bin",ios::binary);int N;f.read((char*)&N,4);vector<int>cy(N);vector<double>E(N);f.read((char*)cy.data(),4*N);f.read((char*)E.data(),8*N);
 int dirs[24][2];int q=0;for(int x=0;x<8;x++)for(int y=x+1;y<8;y++)if(x/2!=y/2){dirs[q][0]=x;dirs[q][1]=y;q++;}
 vector<float>w(1<<24,-1e9f);for(int i=0;i<N;i++){int m=cy[i],k=__builtin_popcount(m),lk=0;for(int j=0;j<24;j++)if(m>>j&1)lk|=1<<dirs[j][0]|1<<dirs[j][1];w[m]=(float)((k/4.)*log(u)+(haar?k/4.*log(2.)+.5*log(E[i]):0)+a*.5*__builtin_popcount(lk));}
 auto mv=[&](int x,int e,int s){int k=x/P[e]%L;return x+((k+s+L)%L-k)*P[e];};int pc=0;for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)idx[i][j]=idx[j][i]=pc++;
 int cid[8][8];for(int j=0;j<24;j++)cid[dirs[j][0]][dirs[j][1]]=cid[dirs[j][1]][dirs[j][0]]=j; // direction 2e = +e, 2e+1 = -e
 vector<int>st(V,0);vector<char>s(V*6,0);
 struct C{int vx[8];int m[8];int p[6];};vector<C>cu;for(int x=0;x<V;x++)for(int o=0;o<4;o++){int d[3],k=0;for(int e=0;e<4;e++)if(e!=o)d[k++]=e;C t;for(int b=0;b<8;b++){int y=x;int dd[3];for(int j=0;j<3;j++){if(b>>j&1)y=mv(y,d[j],1);dd[j]=2*d[j]+((b>>j)&1);}t.vx[b]=y;t.m[b]=1<<cid[dd[0]][dd[1]]|1<<cid[dd[0]][dd[2]]|1<<cid[dd[1]][dd[2]];}k=0;for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){int r=3-i-j;t.p[k++]=x*6+idx[d[i]][d[j]];t.p[k++]=mv(x,d[r],1)*6+idx[d[i]][d[j]];}cu.push_back(t);}
 mt19937_64 R(7);auto rn=[&]{return(R()>>11)*0x1p-53;};double den=0;map<int,pair<double,double>>H;long meas=0;double cr=0;
 for(int it=-n/5;it<n;it++){for(auto&t:cu){double d=0;for(int b=0;b<8;b++)d+=w[st[t.vx[b]]^t.m[b]]-w[st[t.vx[b]]];if(d>=0||rn()<exp(d)){for(int b=0;b<8;b++)st[t.vx[b]]^=t.m[b];for(int p:t.p)s[p]^=1;}}
  if(it>=0){long k=0;for(char z:s)k+=z;den+=(double)k/(6*V);for(int x=0;x<V;x++)if(__builtin_popcount(st[x])>=7)cr+=1./V;
   if(it%20==0){meas++;vector<int>par(V*4);iota(par.begin(),par.end(),0);function<int(int)>F=[&](int x){return par[x]==x?x:par[x]=F(par[x]);};int k2;for(int x=0;x<V;x++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(s[x*6+idx[i][j]]){int r=F(x*4+i);for(int y:{mv(x,i,1)*4+j,mv(x,j,1)*4+i,x*4+j})par[F(y)]=r;r=F(r);}
     map<int,int>ar;map<int,bool>cw;for(int x=0;x<V;x++)for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)if(s[x*6+idx[i][j]]){int r=F(x*4+i);ar[r]++;}
     for(int x=0;x<V;x++)if(__builtin_popcount(st[x])>=7)for(int j=0;j<24;j++)if(st[x]>>j&1){for(int dd:{dirs[j][0],dirs[j][1]}){int e=dd/2;int y=dd&1?mv(x,e,-1):x;cw[F(y*4+e)]=true;}}
     for(auto&z:ar){H[z.second].first+=z.second;if(cw.count(z.first))H[z.second].second+=z.second;}}}}
 printf("L%d u %.4f a %.3f haar %d: density q_H %.6f, vertices k>=7 %.2e\n",L,u,a,haar,den/n,cr/n);double T=6.*V*meas;for(auto&h:H)if(h.first<=30||h.first%10==0)printf("  area %d: P(p in comp) %.3e crowded %.3e\n",h.first,h.second.first/T,h.second.second/T);}
