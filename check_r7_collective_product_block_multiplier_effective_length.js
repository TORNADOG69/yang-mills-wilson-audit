
const xyz=v=>[v%4,(v>>2)%4,v>>4],id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),key=(a,b)=>Math.min(a,b)*64+Math.max(a,b),E=[],adj=Array.from({length:64},()=>[]),Eid=new Map;
for(let v=0;v<64;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);Eid.set(key(v,w),i);adj[v].push([w,i]);adj[w].push([v,i])}
const bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),pop=x=>{let n=0;while(x){x&=x-1;n++}return n},assert=(x,m)=>{if(!x)throw Error(m)},Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(24,"0"))},cm=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let z=Q;while(n--)z=cm(z,a);return z},min=(a,b)=>a<b?a:b;
const Cf=E.map((x,i)=>bm(i));for(let x=0;x<64;x++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let z=xyz(x),a=z.slice(),b=z.slice(),c=z.slice();a[i]++;b[j]++;c[i]++;c[j]++;let ed=[[x,id(...a)],[id(...a),id(...c)],[id(...c),id(...b)],[id(...b),x]].map(([u,v])=>Eid.get(key(u,v))),m=mask(ed);for(let e of ed)Cf[e]|=m}
const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],rot=[],shift=[];for(let p of perms)for(let b=0;b<8;b++){let V=Array.from({length:64},(_,v)=>id(...p.map((i,j)=>((b>>j)&1?-1:1)*xyz(v)[i])));rot.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
for(let t=0;t<64;t++){let x=xyz(t),V=Array.from({length:64},(_,v)=>id(...xyz(v).map((z,i)=>z+x[i])));shift.push(E.map(([u,v])=>Eid.get(key(V[u],V[v]))))}
const charge=es=>es.reduce((q,e)=>{let[u,v,a]=E[e];return q^(xyz(u)[a]===3&&xyz(v)[a]===0?1<<a:0)},0);
let D1=cp(".576"),D2=cp(".499"),R2=cp(".275"),r1=cp(".2402"),r2sup=cp(".341953");
const F=[0,539,539,545,550,555,560,564,567,571,574,576].map(x=>BigInt(x)*Q/1000n),A2=[0,216,228,239,246,252,257,262,266,269,272,275].map(x=>BigInt(x)*Q/1000n),P2=[0,482,483,484,485,486,487,488,488,489,490,490].map(x=>BigInt(x)*Q/1000n);
function sqt(x){if(x===0n)return 0n;let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m;}assert(h*h>=x*Q&&(h===0n||(h-1n)*(h-1n)<x*Q),"outward sqrt");return h}
function atten(s,p){if(!s&&!p)return Q;let best=Q;if(!p)return pow(F[s],s);if(!s)return pow(P2[p],p);for(let i=s;i<=11;i++)for(let j=p;j<=11;j++)if(s*j+p*i<=i*j)best=min(best,cm(pow(F[i],s),pow(P2[j],p)));return best;}

function maskData(es){let n=es.length,local=es.map(e=>es.reduce((s,f,j)=>s+((Cf[e]&bm(f))?1<<j:0),0)),N=1<<n,valid=[],raw=0,at=Array(N).fill(null),best=Array(N).fill(Q);at[0]=Q;
for(let m=0;m<N;m++){let singles=0,pairs=0,ok=true;for(let i=0;i<n;i++)if(m>>i&1){let d=pop(local[i]&m)-1;if(d>1){ok=false;break}if(d===1)pairs++;else singles++;}if(!ok)continue;assert(pairs%2===0,"pair blocks");if(pairs===0)raw=Math.max(raw,singles);let a=atten(singles,pairs/2);at[m]=a;best[m]=a;valid.push({m,a});}
for(let i=0;i<n;i++)for(let m=0;m<N;m++)if(m>>i&1)best[m]=min(best[m],best[m^(1<<i)]);
return {valid,best,V:Q+3n*pow(A2[raw],raw),raw};
}
function compute(L){let root=new Map,Ds=Array.from({length:64},(_,v)=>xyz(v).reduce((s,x)=>s+Math.min(x,4-x),0)),f=id(1,0,0),i=Eid.get(key(0,f));for(let ff of[id(2,0,0),id(1,1,0)]){let ii=Eid.get(key(f,ff));function rec(v,prev,path,es,vs){if(Ds[v]>L-es.length)return;if(es.length===L-1){let e=Eid.get(key(v,0));if(e!==undefined&&prev!==0){let a=es.concat(e);root.set(mask(a).toString(),a)}return}for(let[w,e]of adj[v])if(!(vs&(1n<<BigInt(w))))rec(w,v,path,es.concat(e),vs|1n<<BigInt(w))}
rec(ff,f,[],[i,ii],1n|(1n<<BigInt(f))|(1n<<BigInt(ff)));}
let seen=new Set,rows=[];for(let[k,A]of root){if(seen.has(k))continue;let all=new Set;for(let r of rot){let a=A.map(e=>r[e]);for(let t of shift){let b=a.map(e=>t[e]);all.add(mask(b).toString());}}for(let k of all)if(root.has(k))seen.add(k);
rows.push({A,s:pop(charge(A)),q:charge(A),n:all.size});
}
assert(seen.size===root.size,"complete rooted cover");return rows;}


const delta=cp(".341953"),eps=cp(".052"),r1w=cp(".2402");
let fac=[1n];for(let i=1;i<=40;i++)fac[i]=fac[i-1]*BigInt(i);
function I(n,up){let z=0n;for(let m=0;m<=20;m++){let num=2n**BigInt(2*m+n)*Q,de=fac[m]*fac[m+n];z+=up?ce(num,de):num/de;}if(up)z+=2n*ce(2n**BigInt(42+n)*Q,fac[21]*fac[21+n]);return z;}
assert(ce(I(3,true)*Q,I(1,false))<delta&&ce(I(5,true)*Q,I(1,false))<eps,"Bessel r2,r4 field4 bounds");
function ratio(k,Lmax){let p=ce(BigInt(k*Lmax)*Q,192n);if(p>=Q/2n)return 4n*Q;let c=Q+3n*pow(delta,k),b2=Q+min(cp(".25"),3n*pow(delta,k))+5n*pow(eps,k);let d=cm(c,Q-p)+4n*p+2n*sqt(cm(b2,cm(p,Q-p)));return min(4n*Q,d);}

const EF=[["K",8,".010478"],["highspin",64,".000003"],["S10",10,".001864347883"],["N10",10,".000234933"],["B4",18,".000107946635"],["L12",12,".000071261410"],["L14",14,".000033970303"],["L16",16,".000022651270"],["T12",12,".000023466952"],["F48",12,".000155316536"],["F66",12,".000226872797"],["L18",18,".000016532904"],["48S",12,".000108649369"],["48I",12,".000009848693"]];
const G=[["D14triple",14,".000152080308"],["theta-extra",12,".000001293617"],["NP12",12,".0000267"],["triplecactus",12,".000011537781"],["simple18double",18,"0"],["D12mixed",12,".000000184638"],["D14det",14,".000000406890"],["D14imag",14,".000015418748"],["F410",14,".000082429354"],["F68",14,".000213470885"],["row10base",12,".000008866495"],["row10missing",12,".000009214333"]];
function effLen(e,groups){let s=0n;for(let t=1;t<=64;t++){let h=groups.filter(g=>g[1]>=t).reduce((a,g)=>a+sqt(cp(g[2])),0n);s+=min(e,cm(h,h));}return ce(s*Q,e);}
function ratioEff(k,L){let p=ce(BigInt(k)*L,192n);if(p>=Q/2n)return 4n*Q;let c=Q+3n*pow(delta,k),b2=Q+min(cp(".25"),3n*pow(delta,k))+5n*pow(eps,k);return min(4n*Q,cm(c,Q-p)+4n*p+2n*sqt(cm(b2,cm(p,Q-p))));}
let H={};for(let L of[4,6,8,10]){let rows=compute(L),hist={};for(let r of rows){let k=maskData(r.A).raw,s=r.s,key=s+":"+k;hist[key]=(hist[key]||0)+r.n;}H[L]=hist;}
function W(L,len){let out=Array(4).fill(0n);for(let [key,n]of Object.entries(H[L])){let[s,k]=key.split(":").map(Number);out[s]+=BigInt(n)*cm(pow(r1w,L),ratioEff(k,len));}for(let s of[1,2])out[s]=ce(out[s],3n);return out;}
let op={4:[cm(pow(r1w,4),cp("1.517")),cm(pow(r1w,4),cp("4.43")),0n,0n],6:[cm(pow(r1w,6),cp("71.12")),cm(pow(r1w,6),cp("7.136")),0n,0n],8:[".011271084",".005058924",".000686950","0"].map(cp),10:[".003634700",".002551226",".001258233","0"].map(cp)};
let mean={4:cm(192n*pow(r1w,4),pow(cp(".485208"),2)),6:cm(pow(r1w,6),cp("42.61")),8:cm(pow(r1w,8),cp("140.685")),10:cm(pow(r1w,10),cp("4918.172494"))};
function pp(A,B,wa,wb,s){let t1=sqt(cm(op[A][s],wb[s])),t2=s===0?sqt(cm(mean[A],op[B][s])):0n,z=cm(t1+t2,t1+t2);let q1=sqt(cm(op[B][s],wa[s])),q2=s===0?sqt(cm(mean[B],op[A][s])):0n,y=cm(q1+q2,q1+q2);return min(z,y);}
for(let [name,ee,gg]of[["K+S10",".021270348",EF.slice(0,3)],["core13",".054785142",EF],["preF410",".068166177",EF.concat(G.slice(0,8))],["preF68",".072989448",EF.concat(G.slice(0,9))]]){let e=cp(ee),len=effLen(e,gg),ww={};for(let L of[4,6,8,10])ww[L]=W(L,len);let out={};for(let [a,b]of[[4,10],[6,8]]){let p0=pp(a,b,ww[a],ww[b],0),p1=pp(a,b,ww[a],ww[b],1),p=cm(e,p0+3n*p1);out[a+"+"+b]={p:String(p),inflated:String(ce(4n*p,3n)),p0:String(cm(e,p0)),p1:String(cm(e,p1))};}console.log(JSON.stringify({name,e:String(e),len:String(len),W:Object.fromEntries(Object.entries(ww).map(([k,v])=>[k,v.map(String)])),out}));}
