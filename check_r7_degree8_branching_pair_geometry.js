// Standalone exact Node.js checker. BigInt masks/counts and rational weighted sums.
console.log(JSON.stringify((function(){
const assert=(a,m)=>{if(!a)throw Error(m)};
const V=64,id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),xyz=v=>[v%4,Math.floor(v/4)%4,Math.floor(v/16)],adj=Array.from({length:V},(_,v)=>{const a=xyz(v),out=[];for(let d=0;d<3;d++)for(let s of [-1,1]){let b=a.slice();b[d]+=s;out.push(id(...b))}return out}),edge=(a,b)=>a<b?String(a)+","+String(b):String(b)+","+String(a);
let edi={},e=0;for(let v=0;v<V;v++)for(let w of adj[v])if(v<w)edi[edge(v,w)]=e++;
assert(e===192,"edges");let cycles={};for(let v=0;v<V;v++)for(let a of adj[v])for(let b of adj[a])if(b!==v)for(let c of adj[b])if(c!==a&&c!==v&&adj[c].includes(v)){let es=[edge(v,a),edge(a,b),edge(b,c),edge(c,v)].sort();let vs=[v,a,b,c].sort((a,b)=>a-b);cycles[es.join(";")]={es,vs,mask:es.reduce((m,k)=>m|1n<<BigInt(edi[k]),0n)}}
let cs=Object.values(cycles);assert(cs.length===240,"cycles");function winding(c){let dirs=new Set(c.es.map(k=>{let [a,b]=k.split(",").map(Number),x=xyz(a),y=xyz(b);return x.findIndex((z,d)=>z!==y[d])}));return dirs.size===1?1<<[...dirs][0]:0}
cs.forEach(c=>{c.w=winding(c)});let ps=cs.filter(c=>!c.w),cfmemo=new Map;assert(ps.length===192,"plaquettes");function cf(mask){if(cfmemo.has(mask))return cfmemo.get(mask);let conf=ps.filter(p=>p.mask&mask).reduce((m,p)=>m|p.mask,mask);cfmemo.set(mask,conf);return conf}
let fs=[],ts=[],ds=[],chord=new Map;
const vCap=(k,typ)=>(k==="F"?[2170,2090,2140]:[2540,2240,0])[typ];
const mCap=(k,own,oth)=>k==="F"?(own?(oth?290:283):(oth?103:101)):(own?650:(oth?425:416));
for(let i=0;i<cs.length;i++)for(let j=i+1;j<cs.length;j++){let a=cs[i],b=cs[j],sh=a.mask&b.mask,vc=a.vs.filter(v=>b.vs.includes(v)).length,typ=Number(!!a.w)+Number(!!b.w),sector=a.w^b.w;
 let k=sh?"T":vc===1?"F":"D";
 if(k==="T"){assert((sh&(sh-1n))===0n&&vc===2,"theta shape");let ch=(a.mask^b.mask).toString();assert(!chord.has(ch),"duplicate theta chord");chord.set(ch,1)}
 if(k==="D"){assert(vc===0,"unexpected overlap");ds.push([typ,sector]);continue}
 let ap=a.mask^sh,bp=b.mask^sh;
 let q={kind:k,typ,sector,mask:a.mask|b.mask,V:vCap(k,typ),p:[{mask:ap,conf:cf(ap),M:mCap(k,!!a.w,!!b.w)},{mask:bp,conf:cf(bp),M:mCap(k,!!b.w,!!a.w)}],
 f1V:typ===0?1170:1050,f1p:[{mask:ap,conf:cf(ap),M:a.w?143:typ===0?56:57},{mask:bp,conf:cf(bp),M:b.w?143:typ===0?56:57}]}
 if(k==="F")fs.push(q);else ts.push(q)
}
assert(fs.length===2880&&ts.length===1920&&ds.length===23880,"support counts");
function pair(a,b,f1=false){let av=f1?a.f1V:a.V,bv=f1?b.f1V:b.V,ap=(f1?a.f1p:a.p).filter(i=>!(i.mask&b.mask)),bp=(f1?b.f1p:b.p).filter(i=>!(i.mask&a.mask));let cap=av*bv,klass=0;for(let i of ap)if(i.M*bv<cap){cap=i.M*bv;klass=1}for(let j of bp)if(j.M*av<cap){cap=j.M*av;klass=1}for(let i of ap)for(let j of bp)if(!(i.conf&j.mask)&&i.M*j.M<cap){cap=i.M*j.M;klass=2}return [cap,klass]}
function block(A,B,f1=false){let sum=0n,cnt=[0,0,0],n=0;for(let a of A)for(let b of B)if(a.sector===b.sector){let [v,k]=pair(a,b,f1);sum+=BigInt(v);cnt[k]++;n++}return {sum:sum.toString(),cnt,n}}
// sum units 1e-6. Weights: F lambda=r1^8, T lambda=r2*r1^6.
let groups=[];for(let s=0;s<8;s++){let F=fs.filter(q=>q.sector===s),T=ts.filter(q=>q.sector===s);if(F.length+T.length)groups.push({s,F:F.length,T:T.length,FF:block(F,F),FT:block(F,T),TT:block(T,T),F1:block(F,F,true)})}

const den=10n**8n,a=24019373n,c=3922511n,fn=a**8n,tn=c*a**6n*den,base=1000000n*den**16n;
const capRat=(text)=>{let [x,y=""]=text.split(".");return [BigInt((x||"0")+y),10n**BigInt(y.length)]};
const less=(num,cap)=>{let [v,q]=capRat(cap);return num*q<v*base};
let all=0n;
for(let g of groups){let num=BigInt(g.FF.sum)*fn**2n+2n*BigInt(g.FT.sum)*fn*tn+BigInt(g.TT.sum)*tn**2n;all+=num;
 let cap=g.s===0?".000130563":g.T?".000003909":".000000112";
 assert(less(num,cap),"residual cap "+g.s);
 let n1=BigInt(g.F1.sum)*fn**2n,cap1=g.s===0?".000016571":g.T?".000000207":".000000027";assert(less(n1,cap1),"F1 cap "+g.s)
}
assert(less(all,".000142623"),"all residual cap");
return {groups,all:{F:fs.length,T:ts.length,D:ds.length,chords:chord.size},status:"PASS"};
})(),null,2));

