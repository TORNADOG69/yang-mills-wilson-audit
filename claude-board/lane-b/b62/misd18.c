// B62b: independent exact histogram of max independent (no plaquette meets two selected edges) edge-subset size k
// over simple closed cycles of length 18 on the 4^3 torus, by winding class popcount. Rooted DFS from 0 with
// symmetry: first step +x, first non-x step +y (weight 24 = 6 first directions x 4 transverse choices).
// Usage: misd18 L part nparts   (splits on the 5-step prefix index)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64; typedef unsigned __int128 u128;
static int nb[64][6], Lw, part, nparts; static unsigned char conf[192][192];
static int path_e[32]; static int disp[3]; static u64 seen; static long pre=0;
static u64 hist[4][32]; // [winding popcount][k]
static int vx(int v,int i){return i==0?(v&3):i==1?((v>>2)&3):(v>>4);}
static int mk(int x,int y,int z){return (x&3)+4*(y&3)+16*(z&3);}
static int adj[32];
static int mis(u64 m){ if(!m) return 0; int v=__builtin_ctzll(m); u64 nv=adj[v]&m; if(!nv) return 1+mis(m&~(1ULL<<v));
  int a=mis(m&~(1ULL<<v)); int b=1+mis(m&~(1ULL<<v)&~nv); return a>b?a:b; }
static int tdist(int v){int s=0; for(int i=0;i<3;i++){int c=vx(v,i); s+= c<=2?c:4-c;} return s;}
static void dfs(int v,int len,int nonx){
  if(len==5){ pre++; if((pre%nparts)!=part) return; }
  if(len==Lw){ if(v!=0) return; int cls=0; for(int i=0;i<3;i++){int r=((disp[i])%8+8)%8; if(r==4) cls++; else if(r){fprintf(stderr,"bad\n");exit(1);}}
     for(int i=0;i<Lw;i++){adj[i]=0; for(int j=0;j<Lw;j++) if(j!=i && conf[path_e[i]][path_e[j]]) adj[i]|=1<<j;}
     int k=mis((1ULL<<Lw)-1); hist[cls][k]++; return; }
  if(tdist(v) > Lw-len) return;
  for(int d=0;d<6;d++){
    if(len==0 && d!=0) continue;
    if(!nonx && d>=2 && d!=2) continue; // first non-x step must be +y
    int w=nb[v][d];
    if(w==0){ if(len+1!=Lw) continue; } else if(seen>>w&1) continue;
    int ax=d/2; int lower = (d%2)? w : v; path_e[len]=lower*3+ax;
    disp[ax]+=(d%2)?-1:1; if(w) seen|=1ULL<<w;
    dfs(w,len+1,nonx||d>=2);
    disp[ax]-=(d%2)?-1:1; if(w) seen&=~(1ULL<<w);
  }
}
int main(int argc,char**argv){ Lw=atoi(argv[1]); part=atoi(argv[2]); nparts=atoi(argv[3]);
 for(int v=0;v<64;v++){int c[3]={vx(v,0),vx(v,1),vx(v,2)};for(int d=0;d<6;d++){int e[3]={c[0],c[1],c[2]};e[d/2]=(e[d/2]+(d%2?3:1))&3;nb[v][d]=mk(e[0],e[1],e[2]);}}
 // plaquettes: base p, plane (a<b): edges (p,a),(p+a,b),(p+b,a),(p,b)
 for(int p=0;p<64;p++) for(int a=0;a<3;a++) for(int b=a+1;b<3;b++){ int pa=nb[p][2*a], pb=nb[p][2*b];
   int E[4]={p*3+a, pa*3+b, pb*3+a, p*3+b}; for(int i=0;i<4;i++)for(int j=0;j<4;j++) if(i!=j) conf[E[i]][E[j]]=1; }
 seen=1ULL; dfs(0,0,0);
 for(int c=0;c<4;c++) for(int k=0;k<32;k++) if(hist[c][k]) printf("cls %d k %d rooted_sym %llu\n",c,k,(unsigned long long)hist[c][k]);
}
