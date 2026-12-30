#define main orig_main
#include "mode.cpp"
#undef main
// reads D L then links (x index: dir0 fastest, D*x+m), prints H dense
int main(int c,char**v){int D,L;scanf("%d %d",&D,&L);Lat G;G.init(D,L);for(auto&u:G.U)scanf("%lf %lf %lf %lf",&u.a,&u.x,&u.y,&u.z);R t=atof(v[1]);if(t>0)G.flow(t);
 Op O;O.build(G);vector<V>b;R rs;R e=O.low(2,120,b,rs);printf("%.10f %.2e\n",e,rs);for(auto&u:G.U)printf("%.15g %.15g %.15g %.15g\n",u.a,u.x,u.y,u.z);}
