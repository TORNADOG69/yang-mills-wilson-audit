// Lane F F9 (iii'): exact <sigma_p> in 4D Z2 gauge theory in the box [-1,2]^3 x [-T,T] with ALL boundary links = +1 (wired).
// Griffiths: this is an upper bound for <sigma_p> in every finite domain and in infinite volume. p = face x3=0 of the inner cube, slice x4 = 0.
// 8 interior vertices per slice, 36 interior spatial links, 8 fixed by gauge -> 2^28 states. usage: wired T u
#include <bits/stdc++.h>
#include <thread>
using namespace std; typedef unsigned U;
int id[4][4][4][3]; int main(int ac,char**av){int T=atoi(av[1]);double u=atof(av[2]);memset(id,-1,sizeof id);
 auto in=[](int x){return x==1||x==2;}; // coordinates 0..3, interior 1,2
 int nb=0;vector<array<int,4>>lk;vector<U>mask;map<array<int,4>,int>tree; // tree link of vertex v: dir 2 towards the wall
 for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int z=0;z<4;z++)for(int d=0;d<3;d++){int e[3]={x,y,z};if(e[d]==3)continue;bool ok=true;for(int k=0;k<3;k++)if(k!=d&&!in(e[k]))ok=false;if(!ok)continue;
  bool tr=(d==2&&(z==0||z==2));if(!tr){id[x][y][z][d]=nb++;}else id[x][y][z][d]=-2;lk.push_back({x,y,z,d});}
 assert(nb==28&&lk.size()==36);
 auto vmask=[&](int x,int y,int z){U m=0;int e[3]={x,y,z};for(int d=0;d<3;d++){int i=id[x][y][z][d];if(i>=0)m^=1u<<i;e[d]--;i=id[e[0]][e[1]][e[2]][d];if(i>=0)m^=1u<<i;e[d]++;}return m;};
 for(auto&l:lk){int i=id[l[0]][l[1]][l[2]][l[3]];if(i>=0)mask.push_back(1u<<i);else mask.push_back(vmask(l[0],l[1],l[2]==0?1:2));}
 vector<U>pm;U pp=0;for(int x=0;x<4;x++)for(int y=0;y<4;y++)for(int z=0;z<4;z++)for(int a=0;a<3;a++)for(int b=a+1;b<3;b++){int e[3]={x,y,z};if(e[a]==3||e[b]==3)continue;U m=0;auto g=[&](int d){int i=id[e[0]][e[1]][e[2]][d];if(i>=0)m^=1u<<i;};
   int c=3-a-b;if(!in(e[c]))continue; g(a);g(b);e[a]++;g(b);e[a]--;e[b]++;g(a);e[b]--; pm.push_back(m); if(a==0&&b==1&&x==1&&y==1&&z==1)pp=m;}
 // note: plaquettes with all links on the wall are excluded (c coordinate on the wall)
 size_t N=1ull<<28;vector<float>w(N);int NT=thread::hardware_concurrency();auto par=[&](auto f){vector<thread>t;for(int k=0;k<NT;k++)t.emplace_back([&,k]{f(N/NT*k,k==NT-1?N:N/NT*(k+1),k);});for(auto&x:t)x.join();};
 int np=pm.size();vector<double>pwv(np+1);for(int k=0;k<=np;k++)pwv[k]=pow((1-u)/(1+u),k); // D normalised by (1+u)^np
 vector<float>D(N);par([&](size_t a,size_t b,int){for(size_t s=a;s<b;s++){int k=0;for(U m:pm)k+=__builtin_parity((U)s&m);D[s]=pwv[k];}});
 vector<float>&P=w;P[0]=1;
 const float R=(float)((1-u)/(1+u)); // sigma-basis weight of a flipped time plaquette (first version wrongly had u; found by the referee)
 auto K=[&]{for(U m:mask){int h=31-__builtin_clz(m);size_t H=1ull<<h;par([&](size_t a,size_t b,int){/* pairs s (bit h =0) with s^m */ size_t lo=a>>1,hi=b>>1;for(size_t q=lo;q<hi;q++){size_t s=((q>>h)<<(h+1))|(q&(H-1));size_t t=s^m;float x=P[s],y=P[t];P[s]=x+R*y;P[t]=y+R*x;}});}};
 for(int t=1;t<=T;t++){K();vector<double>mx(NT);par([&](size_t a,size_t b,int k){double m=0;for(size_t s=a;s<b;s++)m=max(m,(double)P[s]);mx[k]=m;});double m=*max_element(mx.begin(),mx.end());
  vector<double>A(NT),B(NT);par([&](size_t a,size_t b,int k){double p=0,q=0;for(size_t s=a;s<b;s++){double z=(double)P[s]/m;z=z*z*D[s];p+=z;q+=__builtin_parity((U)s&pp)?-z:z;P[s]=P[s]/m*(t<T?D[s]:1);}A[k]=p;B[k]=q;});
  double Z=0,E=0;for(int k=0;k<NT;k++){Z+=A[k];E+=B[k];}double sp=E/Z,Q=(u*sp-u*u)/(1-u*u);printf("T %d u %.3f <s_p> = %.8f q = %.7f u(1-3q)^2 = %.6f np %d\n",t,u,sp,Q,u*(1-3*Q)*(1-3*Q),np);fflush(stdout);}}
