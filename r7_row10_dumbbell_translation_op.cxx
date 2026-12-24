#include <bits/stdc++.h>
using namespace std; using U=uint64_t;using W=__int128_t;using B=__uint128_t;
struct Hash128{size_t operator()(B x)const{return (U)x^((U)(x>>64)*0x9e3779b97f4a7c15ULL);}};
struct Edge{int u,v,j;};Edge edges[192];int eid[64][3],conf[192][192],qmask[192],wind[192],dist0[64],occ[192],stackE[12];
vector<pair<int,int>> out[64];unordered_set<B,Hash128> keys;
int nnext(int u,int j){int sh=2*j;return (u&~(3<<sh))|((((u>>sh)&3)+1)%4<<sh);}
int pc(U m){return __builtin_popcountll(m);} 
void dfs(int u,int d,int first,int last,int reps){if(dist0[u]>12-d)return;if(d==12){if(u||first==last||reps!=1)return;int adj=-1;vector<int> f;for(int i=0;i<12;i++){int e=stackE[i];if(occ[e]==2)adj=e;else f.push_back(e);}if(adj<0||f.size()!=10)abort();sort(f.begin(),f.end());B key=adj;for(int e:f)key=(key<<8)|e;keys.insert(key);return;}for(auto [v,e]:out[u])if(e!=last&&occ[e]<2&&!(reps&&occ[e])){int old=occ[e]++;stackE[d]=e;dfs(v,d+1,d?first:e,e,reps+(old>0));occ[e]--;}}
struct Rate{int a[132];vector<int>w;};map<pair<int,int>,Rate> rates;int Btab[2][2][11][11];struct Shape{int ty,B;array<int,1024> w;array<int,2048> score;array<int,1024> iv;};vector<Shape> shapes;unordered_map<string,int> cache;
struct Lab{U V;B key;int chi,sh;array<int,10> vs;array<int,11> ar;};
vector<Lab> labels;
void app(string&s,int x){s.push_back(x&255);s.push_back((x>>8)&255);}
int other(int e,int u){return edges[e].u^edges[e].v^u;}
void makelab(B key){B orig=key;vector<int> f(10);for(int i=9;i>=0;i--){f[i]=key&255;key>>=8;}int a=key;U V=0;int chi=0;vector<int> adj[64];for(int e:f){auto [u,v,j]=edges[e];V|=(1ULL<<u)|(1ULL<<v);adj[u].push_back(e);adj[v].push_back(e);chi^=wind[e];}auto [u,v,j]=edges[a];V|=(1ULL<<u)|(1ULL<<v);if(pc(V)!=10)return;for(int t=0;t<64;t++)if(V>>t&1)if(adj[t].size()!=2)abort();
 vector<int> p0,p1;int at=u,e=adj[u][0];do{p0.push_back(e);at=other(e,at);if(at==v||at==u)break;e=adj[at][0]^adj[at][1]^e;}while(p0.size()<11);int ty=(at==v);if(ty)return;if(!ty&&at!=u)abort();
 at=ty?u:v;e=ty?adj[u][0]^adj[u][1]^p0[0]:adj[v][0];int target=v;do{p1.push_back(e);at=other(e,at);if(at==target)break;e=adj[at][0]^adj[at][1]^e;}while(p1.size()<11);if(at!=target||p0.size()+p1.size()!=10)abort();
 if(ty&&(p0.size()>p1.size()||(p0.size()==p1.size()&&p0>p1)))swap(p0,p1);if(!ty&&(p0.size()>p1.size()||(p0.size()==p1.size()&&p0>p1))){swap(p0,p1);swap(u,v);}
 vector<int> es{a};es.insert(es.end(),p0.begin(),p0.end());es.insert(es.end(),p1.begin(),p1.end());
 Lab l;for(int j=0;j<11;j++)l.ar[j]=es[j];l.key=orig;l.V=V;l.chi=chi;l.vs[0]=u;l.vs[1]=v;int nv=2,vi[64];fill(vi,vi+64,-1);vi[u]=0;vi[v]=1;
 for(int start=0;start<2;start++){at=start?(ty?u:v):u;for(int e:(start?p1:p0)){at=other(e,at);if(vi[at]<0){vi[at]=nv;l.vs[nv++]=at;}}}if(nv!=10)abort();
 int inc[11],masks[11]={},qs[4]={};string ss;ss.push_back(ty);ss.push_back(p0.size());
 for(int i=0;i<11;i++){auto [x,y,j]=edges[es[i]];inc[i]=(1<<vi[x])|(1<<vi[y]);for(int z=0;z<11;z++)if(conf[es[i]][es[z]])masks[i]|=1<<z;for(int q=0;q<4;q++)if(qmask[es[i]]>>q&1)qs[q]|=1<<i;app(ss,inc[i]);app(ss,masks[i]);}
 sort(qs,qs+4);for(int q:qs)app(ss,q);auto it=cache.find(ss);if(it!=cache.end())l.sh=it->second;else{
  Shape s;s.ty=ty;s.B=ty?3187:1658;for(int z=0;z<2048;z++){int m=z>>1;bool valid=true;for(int r=z;r;r&=r-1){int i=__builtin_ctz(r);if(masks[i]&z){valid=false;break;}}if(!valid)continue;int a=pc(m&((1<<p0.size())-1)),b=pc(m)-a;s.B=min(s.B,Btab[ty][z&1][a][b]);}auto& rt=rates.at({ty,s.B});int best[2048]={};for(int m=1;m<2048;m++){int a=m&1,valid=!(a&&(masks[0]&m)),pa=0,np=pc(m)-a;if(valid){for(int i=1;i<11;i++)if(m>>i&1){int d=pc(masks[i]&m);if(d>1){valid=false;break;}pa+=d;}}
   int br=valid?rt.a[(a*11+np-pa)*6+pa/2]:0;for(int z=m;z;z&=z-1)br=max(br,best[m^(z&-z)]);best[m]=br;}
  int iv[1024]={},is[1024]={};for(int S=0;S<1024;S++)for(int i=0;i<11;i++){if(S&inc[i])iv[S]|=1<<i;if((S&inc[i])==inc[i])is[S]|=1<<i;}
  for(int S=0;S<1024;S++){int sum=0;for(int q:qs)for(int T=S;;T=(T-1)&S){sum+=best[q&~(is[S]|iv[T])];if(!T)break;}s.w[S]=rt.w[sum/(4*(1<<pc(S)))];s.iv[S]=iv[S];}
  for(int m=0;m<2048;m++)s.score[m]=rt.w[best[m]];l.sh=shapes.size();shapes.push_back(s);cache.emplace(ss,l.sh);
 }labels.push_back(l);
}
string ws(W n){if(!n)return"0";bool neg=n<0;if(neg)n=-n;string s;while(n){s.push_back('0'+n%10);n/=10;}if(neg)s.push_back('-');reverse(s.begin(),s.end());return s;}
struct Entry{U S,V;int chi,w;};bool cmp(const Entry&a,const Entry&b){return tie(a.S,a.chi,a.V)<tie(b.S,b.chi,b.V);}
W groupSum(vector<Entry>&v){sort(v.begin(),v.end(),cmp);W sum=0;size_t n=v.size();for(size_t i=0;i<n;){size_t j=i;U S=v[i].S;int chi=v[i].chi;vector<pair<U,U>> g;while(j<n&&v[j].S==S&&v[j].chi==chi){U V=v[j].V,t=0;do{t+=v[j++].w;}while(j<n&&v[j].S==S&&v[j].chi==chi&&v[j].V==V);g.emplace_back(V&~S,t);}int k=pc(S);if(g.size()<=(1u<<(10-k))){for(size_t p=0;p<g.size();p++)for(size_t q=0;q<=p;q++)if(!(g[p].first&g[q].first))sum+=(W)g[p].second*g[q].second*(p==q?1:2);}else{unordered_map<U,U> h;for(auto [r,w]:g)for(U z=r;;z=(z-1)&r){h[z]+=w;if(!z)break;}for(auto [r,w]:h)sum+=(pc(r)&1?-1:1)*(W)w*w;}i=j;}return sum;}
int main(int argc,char**argv){ifstream bt("/tmp/r7_row10_connector_variance_B.txt");for(auto& a:Btab)for(auto&b:a)for(auto&c:b)for(int&d:c)bt>>d;ifstream in("/tmp/r7_row10_connector_variance_rates.txt");int n;in>>n;while(n--){int ty,B,mx;in>>ty>>B>>mx;Rate r;for(int&x:r.a)in>>x;r.w.resize(mx+1);for(int&x:r.w)in>>x;rates[{ty,B}]=r;}
 for(int u=0;u<64;u++){for(int j=0;j<3;j++){int z=(u>>(2*j))&3;dist0[u]+=min(z,4-z);int v=nnext(u,j),e=3*u+j;edges[e]={u,v,j};eid[u][j]=e;out[u].emplace_back(v,e);out[v].emplace_back(u,e);wind[e]=(z==3?1<<j:0);int p=0;for(int k=0;k<3;k++)if(k!=j)p^=((u>>(2*k))&1);int qn=0;for(int q:{1,2,4,7}){if(((q>>j)&1)==p)qmask[e]|=1<<qn;qn++;}}}
 for(int u=0;u<64;u++)for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){int p[]={eid[u][i],eid[u][j],eid[nnext(u,i)][j],eid[nnext(u,j)][i]};for(int a:p)for(int b:p)if(a!=b)conf[a][b]=1;}
 dfs(0,0,-1,-1,0);cerr<<"raw "<<keys.size()<<endl;for(B x:keys)makelab(x);keys.clear();int nt=0;for(auto&l:labels)nt+=shapes[l.sh].ty;cerr<<"labels "<<labels.size()<<" theta "<<nt<<" shapes "<<shapes.size()<<endl;
 if(labels.size()!=81000||nt!=0)abort();map<pair<int,int>,int> hist;for(auto&l:labels)hist[{shapes[l.sh].ty,shapes[l.sh].B}]++;
 unordered_map<B,int,Hash128> lm;for(int i=0;i<(int)labels.size();i++)lm[labels[i].key]=i;vector<int> seen(labels.size());int em[64][64];memset(em,-1,sizeof(em));for(int e=0;e<192;e++)em[edges[e].u][edges[e].v]=em[edges[e].v][edges[e].u]=e;
 array<W,4> sum={};cout<<"[";bool first=true;int cnt=0,global=0;for(int i=0;i<(int)labels.size();i++)if(!seen[i]){auto&l=labels[i];int es[11];B v=l.key;for(int j=10;j>=0;j--){es[j]=v&255;v>>=8;}array<int,3> p{0,1,2};set<int> orbit;do{for(int sign=0;sign<8;sign++)for(int u:l.vs){int mapped[64];for(int w=0;w<64;w++){int z=0;for(int j=0;j<3;j++){int d=((w>>(2*p[j]))&3)-((u>>(2*p[j]))&3);if(sign>>j&1)d=-d;z|=((d+4)%4)<<(2*j);}mapped[w]=z;}int a[11];for(int j=0;j<11;j++)a[j]=em[mapped[edges[es[j]].u]][mapped[edges[es[j]].v]];sort(a+1,a+11);B k=a[0];for(int j=1;j<11;j++)k=(k<<8)|a[j];int z=lm.at(k);if(shapes[labels[z].sh].B!=shapes[l.sh].B||shapes[labels[z].sh].ty!=shapes[l.sh].ty)abort();orbit.insert(z);}}while(next_permutation(p.begin(),p.end()));
 for(int j:orbit){if(seen[j])abort();seen[j]=1;}if(orbit.size()*64%10)abort();int n=orbit.size()*64/10;global+=n;cnt++;
 unordered_set<B,Hash128> trans;U rowsum=0;for(int t=0;t<64;t++){int mapped[64];for(int w=0;w<64;w++){int z=0;for(int j=0;j<3;j++)z|=((((w>>(2*j))&3)+((t>>(2*j))&3))%4)<<(2*j);mapped[w]=z;}int a[11];for(int j=0;j<11;j++)a[j]=em[mapped[edges[es[j]].u]][mapped[edges[es[j]].v]];sort(a+1,a+11);B k=a[0];for(int j=1;j<11;j++)k=(k<<8)|a[j];if(!trans.insert(k).second)continue;
 U Vt=0;for(int v:l.vs)Vt|=1ULL<<mapped[v];U S=l.V&Vt;int Sm=0,Tm=0;for(int j=0;j<10;j++){if(S>>l.vs[j]&1)Sm|=1<<j;if(S>>mapped[l.vs[j]]&1)Tm|=1<<j;}U w=(U)shapes[l.sh].w[Sm]*shapes[l.sh].w[Tm];auto&sh=shapes[l.sh];
 int qm[4]={},qn[4]={},R0=0,R1=0,to[10],trE[11];
 for(int j=0;j<11;j++){int e=l.ar[j];trE[j]=em[mapped[edges[e].u]][mapped[edges[e].v]];for(int q=0;q<4;q++){if(qmask[e]>>q&1)qm[q]|=1<<j;if(qmask[trE[j]]>>q&1)qn[q]|=1<<j;}}
 for(int j=0;j<11;j++)for(int k=0;k<11;k++)if(l.ar[j]==trE[k]){R0|=1<<j;R1|=1<<k;}
 for(int j=0;j<10;j++){to[j]=-1;for(int k=0;k<10;k++)if(l.vs[j]==mapped[l.vs[k]])to[j]=k;if((Sm>>j&1)&&to[j]<0)abort();}
 int cross[11]={};for(int i=0;i<11;i++)for(int j=0;j<11;j++)if(conf[l.ar[i]][trE[j]])cross[i]|=1<<j;
 int forbid[2048]={};int privA=2047&~R0,privB=2047&~R1;
 for(int m=0;m<2048;m++){if(m){int t=m&-m,i=__builtin_ctz(t);forbid[m]=forbid[m^t]|cross[i];}if(m&~privA)continue;int b=privB&~forbid[m];w=min(w,(U)sh.score[m]*sh.score[b]);}
 U r=sqrtl((long double)w);while((r+1)*(r+1)<=w)r++;while(r*r>w)r--;if(r*r<w)r++;rowsum+=r;
 }
 if(n%trans.size())abort();W z=(W)(n/trans.size())*rowsum;sum[pc(l.chi)]+=z;
 if(!first)cout<<",";first=false;cout<<"{\"n\":"<<n<<",\"orbit\":"<<trans.size()<<",\"rowsum\":"<<rowsum<<",\"q\":"<<pc(l.chi)<<"}";
 }cout<<"]"<<endl;cerr<<"orbits "<<cnt<<" global "<<global<<endl;if(global!=518400)abort();cerr<<"operator W";for(W x:sum)cerr<<" "<<ws(x);cerr<<endl;return 0;

 int k0=argc>1?atoi(argv[1]):1,k1=argc>2?atoi(argv[2]):10;for(int k=k0;k<=k1;k++){W sum=0;int batches=k==1?1:63;size_t count=0;for(int b=1;b<=batches;b++){vector<Entry> es;for(auto&l:labels){int root=-1,ix=-1,rem=0;for(int i=0;i<10;i++){int v=l.vs[i];if(!v)root=i;else if(v==b)ix=i;else if(v>b)rem|=1<<i;}if(root<0)abort();if(k==1){int S=1<<root;es.push_back({1,l.V,l.chi,shapes[l.sh].w[S]});continue;}if(ix<0||pc(rem)<k-2)continue;for(int T=rem;;T=(T-1)&rem){if(pc(T)==k-2){U S=1|(1ULL<<b);for(int z=T;z;z&=z-1)S|=1ULL<<l.vs[__builtin_ctz(z)];int Sm=(1<<root)|(1<<ix)|T;es.push_back({S,l.V,l.chi,shapes[l.sh].w[Sm]});}if(!T)break;}}
 count+=es.size();sum+=groupSum(es);if(b%10==0)cerr<<"k "<<k<<" batch "<<b<<" count "<<count<<endl;}
 if((sum*64)%k)abort();cout<<"k "<<k<<" count "<<count<<" W "<<ws(sum*64/k)<<endl;
 }
}
