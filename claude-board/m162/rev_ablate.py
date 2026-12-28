# Referee ablation (N): patch a copy of Dot's frontier.js. Usage: python3 -I rev_ablate.py /path/frontier.js /tmp/out_dir ; then
#   node out/fS.js with env DS=1 (sectorR1 straight floors r^l -> r^l(1-.342^l)), D5=1 (type-5 straight floors), D1=1 (type-1 base floors)
#   AD=<milli> node out/fA.js  (detour damping constant .342 -> AD/1000)
import sys,os
src,out=sys.argv[1],sys.argv[2]; os.makedirs(out,exist_ok=True); s0=open(src).read()
s=s0
for a,b in [('wn=pow(r,ell*n,false);','wn=process.env.DS?pow(ml(pow(r,ell,false),Q-pow(342n*Q/1000n,ell)),n,false):pow(r,ell*n,false);'),
 ('let groups=trans.map(ell=>[V(trans)/BigInt(ell),pow(r,ell*p.a,false)*Q/bx]);','let groups=trans.map(ell=>[V(trans)/BigInt(ell),(process.env.D5?pow(ml(pow(r,ell,false),Q-pow(342n*Q/1000n,ell)),p.a,false):pow(r,ell*p.a,false))*Q/bx]);'),
 ('function cr(x){','if(process.env.D1){const f2=(1000n**2n-342n**2n)**3n,f3=(1000n**3n-342n**3n)**3n;alo=alo*f2/(1000n**6n);ahi=ce(ahi*f2,1000n**6n);blo=blo*f3/(1000n**9n);bhi=ce(bhi*f3,1000n**9n);}function cr(x){')]:
    assert s.count(a)==1; s=s.replace(a,b)
open(out+'/fS.js','w').write(s)
a='let damp=Q-pow(342n*Q/1000n,ell)'; assert s0.count(a)==1
open(out+'/fA.js','w').write(s0.replace(a,'let damp=Q-pow(BigInt(process.env.AD||342)*Q/1000n,ell)'))
