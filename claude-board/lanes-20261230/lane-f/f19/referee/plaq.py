import re,sys
s=open(sys.argv[1]).read()
i=s.index("int main(")
s=s[:i]+r'''
int main(int c,char**v){int D=atoi(v[1]),L=atoi(v[2]);R beta=atof(v[3]);int grp=atoi(v[4]),nt=atoi(v[5]),nm=atoi(v[6]);rg.seed(77);Lat G;G.init(D,L);for(int i=0;i<nt;i++)G.sweep(beta,grp);R a=0,b=0;for(int i=0;i<nm;i++){G.sweep(beta,grp);R p=G.plaq();a+=p;b+=p*p;}a/=nm;b/=nm;printf("D%d L%d b%.3f g%d plaq %.5f +- %.5f(naive)\n",D,L,beta,grp,a,sqrt((b-a*a)/nm));}
'''
open("plaq.cpp","w").write(s)
s=open(sys.argv[1]).read()
# dump config, slices, modes in HELD mode
s=s.replace("l1+=e/L;","l1+=e/L;if(k==0){FILE*fp=fopen(\"dump.bin\",t?\"ab\":\"wb\");if(!t)fwrite(G.U.data(),sizeof(Q),G.U.size(),fp);fwrite(T.U.data(),sizeof(Q),T.U.size(),fp);fwrite(B[t].data(),sizeof(V),B[t].size(),fp);fwrite(&e,8,1,fp);fclose(fp);}")
open("dump.cpp","w").write(s)
