s=open("/mnt/project-files/yang-mills/lanes-20261221/lane-f/f19/mode.cpp").read()
i=s.index("int main("); s=s[:i]
s=s.replace("struct Op{Lat*G;","vector<char> MK;\nstruct Op{Lat*G;")
s=s.replace("if(curl)*curl=cu;}","if(MK.size())for(size_t i=0;i<w.size();i++)if(!MK[i])w[i]=V{0,0,0};if(curl)*curl=cu;}")
s=s.replace("u[x*D+m]=sb(s[x],ap(A[x*D+m],s[G->up[x*D+m]]));}","u[x*D+m]=(MK.size()&&!MK[x*D+m])?V{0,0,0}:sb(s[x],ap(A[x*D+m],s[G->up[x*D+m]]));}")
s=s.replace("gs(rg)};proj(v);","gs(rg)};if(MK.size())for(size_t i=0;i<n;i++)if(!MK[i])v[i]=V{0,0,0};proj(v);")
s+=r'''
void win(int D,int L,int w){MK.clear();if(w>=L)return;int N=1;for(int i=0;i<D;i++)N*=L;MK.assign(N*D,0);for(int x=0;x<N;x++){int y=x,c[5];bool in=true;for(int i=0;i<D;i++){c[i]=y%L;y/=L;if(c[i]>=w)in=false;}if(in)for(int m=0;m<D;m++)if(c[m]<w-1)MK[x*D+m]=1;}}
int main(int c,char**v){int D=atoi(v[1]),L=atoi(v[2]);R beta=atof(v[3]);int nt=atoi(v[4]),nc=atoi(v[5]),step=atoi(v[6]);R t=atof(v[7]);rg.seed(atoi(v[8]));Lat G;G.init(D,L);int d3=D-1,N3=G.N/L;
 for(int k=0;k<nc;k++){for(int i=0;i<(k?10:nt);i++)G.sweep(beta,2);for(int s=0;s<L;s+=step){Lat T;T.init(d3,L);for(int x=0;x<N3;x++)for(int m=0;m<d3;m++)T.U[x*d3+m]=G.U[(x+s*N3)*D+m];T.flow(t);printf("D%d L%d b%.2f t%.2f conf%d sl%d:",D,L,beta,t,k,s);for(int a=9;a<c;a++){int w=atoi(v[a]);win(d3,L,w);Op O;O.build(T);vector<V>b;R rs;R e=O.low(2,150,b,rs);printf(" w%d %.4f(%.0e)",w,e,rs);}printf("\n");fflush(stdout);}}}
'''
open("win.cpp","w").write(s)
