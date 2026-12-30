// S3 (faithful 2d rep), d=2, L=3, 2x2 cells, fixed-order paths, uniform tag: MC of Phi(V)/Phi(1)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define N 6
int P[6][3]={{0,1,2},{0,2,1},{1,0,2},{1,2,0},{2,0,1},{2,1,0}},M[6][6],In[6];double Sc[6];int u[N][N][2];double b,kb;
int w(int a){return((a%N)+N)%N;}
int step(int g,int*x,int*y,int m,int s){if(s>0){g=M[g][u[*x][*y][m]];if(m)*y=w(*y+1);else*x=w(*x+1);}else{if(m)*y=w(*y-1);else*x=w(*x-1);g=M[g][In[u[*x][*y][m]]];}return g;}
int half(int X,int Y,int dx,int dy){int g=0,x=X,y=Y;while(dx){g=step(g,&x,&y,0,dx);dx-=dx>0?1:-1;}while(dy){g=step(g,&x,&y,1,dy);dy-=dy>0?1:-1;}return g;}
int path(int X,int Y,int m,int t){int cx=3*X+1,cy=3*Y+1;int g,h,l;if(m==0){g=half(cx,cy,1,t);l=u[w(cx+1)][w(cy+t)][0];h=half(w(cx+3),cy,-1,t);}else{g=half(cx,cy,t,1);l=u[w(cx+t)][w(cy+1)][1];h=half(cx,w(cy+3),t,-1);}return M[M[g][l]][In[h]];}
double pq(int x,int y){return Sc[M[M[u[x][y][0]][u[w(x+1)][y][1]]][In[M[u[x][y][1]][u[x][w(y+1)][0]]]]];}
double ker(int v,int X,int Y,int m){double s=0;for(int t=-1;t<2;t++)s+=exp(kb*Sc[M[In[v]][path(X,Y,m,t)]]);return s;}
double lw(){double s=0;for(int x=0;x<N;x++)for(int y=0;y<N;y++)s+=b*pq(x,y);double p=1;for(int e=0;e<8;e++)p*=ker(0,e>>2,(e>>1)&1,e&1);return s+log(p);}
int main(int c,char**a){b=atof(a[1]);kb=atof(a[2]);int S=atoi(a[3]);srand48(5);
for(int i=0;i<6;i++){int f=0;for(int k=0;k<3;k++)f+=P[i][k]==k;Sc[i]=(f-1)/2.;for(int j=0;j<6;j++)for(int k=0;k<6;k++){int q=1;for(int r=0;r<3;r++)q&=P[k][r]==P[i][P[j][r]];if(q)M[i][j]=k;}}
for(int i=0;i<6;i++)for(int j=0;j<6;j++)if(M[i][j]==0)In[i]=j;
enum{NV=40};int V[NV][8];memset(V,0,sizeof V);for(int i=0;i<8;i++)V[i][i]=1+i%5;V[8][0]=V[8][4]=3;V[9][0]=3;V[9][4]=4;V[10][0]=V[10][2]=1;V[11][0]=1;V[11][3]=3;V[12][0]=V[12][2]=V[12][4]=V[12][6]=3;
{int g[4]={1,3,2,5};for(int e=0;e<8;e++){int X=e>>2,Y=(e>>1)&1,m=e&1;int o=m?2*X+(1-Y):2*(1-X)+Y;V[13][e]=M[g[2*X+Y]][In[g[o]]];}}
for(int i=14;i<NV;i++)for(int e=0;e<8;e++)V[i][e]=drand48()*6;
double s1[NV]={0},s2[NV]={0};int B=50;double bl[NV]={0};
// marks: one plaq types inner(0,0),face(2,0),corner(2,2); mirrored sets
double mk[3]={0},mp[3]={0};long n=0;
for(int s=-S/20;s<S;s++){for(int r=0;r<72;r++){int*q=&u[0][0][0]+r;double p[6],m=-1e9,t=0;for(int g=0;g<6;g++){*q=g;p[g]=lw();if(p[g]>m)m=p[g];}for(int g=0;g<6;g++)t+=p[g]=exp(p[g]-m);double z=drand48()*t;int g=0;while(g<5&&(z-=p[g])>0)g++;*q=g;}
if(s<0)continue;n++;double K[8][6];for(int e=0;e<8;e++)for(int v=0;v<6;v++)K[e][v]=ker(v,e>>2,(e>>1)&1,e&1);
for(int i=0;i<NV;i++){double p=1;for(int e=0;e<8;e++)p*=K[e][V[i][e]]/K[e][0];bl[i]+=p;}
if((s+1)%(S/B)==0)for(int i=0;i<NV;i++){double q=bl[i]/(S/B);s1[i]+=q;s2[i]+=q*q;bl[i]=0;}
#define D(x,y) (1-pq(x,y))
mk[0]+=exp(b/2*D(0,0));mp[0]+=exp(b/2*(D(0,0)+D(4,0)+D(0,4)+D(4,4)));
mk[1]+=exp(b/2*D(2,0));mp[1]+=exp(b/2*(D(2,0)+D(5,0)+D(2,4)+D(5,4)));
mk[2]+=exp(b/2*D(2,2));mp[2]+=exp(b/2*(D(2,2)+D(5,2)+D(2,5)+D(5,5)));}
printf("b %g kb %g\n",b,kb);for(int i=0;i<NV;i++){double q=s1[i]/B;printf("%d:%.4f(%.4f) ",i,q,sqrt(fmax(0,s2[i]/B-q*q)/B));}
printf("\ninner %.4f<=%.4f face %.4f<=%.4f corner %.4f<=%.4f\n",mk[0]/n,pow(mp[0]/n,.25),mk[1]/n,pow(mp[1]/n,.5),mk[2]/n,mp[2]/n);}
