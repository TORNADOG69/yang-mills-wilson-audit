// 4D Z2 lattice gauge theory heat bath, hot/cold starts: locate the transition (HT variable t = tanh beta).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static int L,V; static signed char *U; static uint64_t rs=88172645463325252ULL;
static double rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return (rs>>11)*(1.0/9007199254740992.0); }
static int nb(int s,int mu,int d){ int x[4],t=s; for(int k=3;k>=0;k--){x[k]=t%L;t/=L;} x[mu]=(x[mu]+d+L)%L; return ((x[0]*L+x[1])*L+x[2])*L+x[3]; }
int main(int argc,char**argv){ L=atoi(argv[1]); double beta=atof(argv[2]); int cold=atoi(argv[3]), nsw=atoi(argv[4]);
  V=L*L*L*L; U=malloc(4*V); for(int i=0;i<4*V;i++) U[i]=cold?1:(rnd()<0.5?1:-1);
  double acc=0; int nacc=0;
  for(int sw=0;sw<nsw;sw++){
    for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++){ int S=0;
      for(int nu=0;nu<4;nu++){ if(nu==mu) continue; int sp=nb(s,mu,1), sn=nb(s,nu,1), sd=nb(s,nu,-1), spd=nb(sp,nu,-1);
        S+=U[sp*4+nu]*U[sn*4+mu]*U[s*4+nu]; S+=U[spd*4+nu]*U[sd*4+mu]*U[sd*4+nu]; }
      double p=1.0/(1.0+exp(-2*beta*S)); U[s*4+mu]=(rnd()<p)?1:-1; }
    if(sw>=nsw/2){ double pl=0; for(int s=0;s<V;s++) for(int mu=0;mu<4;mu++) for(int nu=mu+1;nu<4;nu++){
        pl+=U[s*4+mu]*U[nb(s,mu,1)*4+nu]*U[nb(s,nu,1)*4+mu]*U[s*4+nu]; } acc+=pl/(6.0*V); nacc++; } }
  printf("L=%d beta=%.4f t=tanh=%.4f start=%s <plaq>=%.4f\n",L,beta,tanh(beta),cold?"cold":"hot",acc/nacc); return 0; }
