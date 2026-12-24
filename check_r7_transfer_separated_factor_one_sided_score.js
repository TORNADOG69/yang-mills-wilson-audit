function gcd(a,b){a=a<0n?-a:a;b=b<0n?-b:b;while(b){let t=a%b;a=b;b=t}return a}
function F(a,b=1n){a=BigInt(a);b=BigInt(b);let g=gcd(a,b);return[a/g,b/g]}
let add=(x,y)=>F(x[0]*y[1]+y[0]*x[1],x[1]*y[1]),mul=(x,y)=>F(x[0]*y[0],x[1]*y[1]),div=(x,y)=>F(x[0]*y[1],x[1]*y[0]),sub=(x,y)=>add(x,F(-y[0],y[1])),pow=(x,n)=>[x[0]**BigInt(n),x[1]**BigInt(n)],lt=(x,y)=>x[0]*y[1]<y[0]*x[1],assert=(b,m)=>{if(!b)throw Error(m)};
function I(n,t){let a=F(t,2),q=pow(a,n);for(let k=1;k<=n;k++)q=div(q,F(k));let s=F(0);for(let k=0;k<=30;k++){s=add(s,q);q=div(mul(q,pow(a,2)),F((k+1)*(k+n+1)))}return[s,add(s,mul(q,F(64,63)))]}


let upper=(n,t)=>div(I(n+1,t)[1],I(1,t)[0]);assert(lt(upper(1,1),F(2402,10000))&&lt(upper(1,4),F(6581,10000))&&lt(upper(2,4),F(3421,10000)),"Bessel ratios");
const id=(x,y,z)=>((x+4)%4)+4*((y+4)%4)+16*((z+4)%4),xyz=u=>[u%4,(u>>2)%4,u>>4],dirs=[[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]],step=(u,d)=>id(...xyz(u).map((x,i)=>x+d[i])),adj=Array.from({length:64},(_,u)=>dirs.map(d=>step(u,d))),eid=(a,b)=>64*Math.min(a,b)+Math.max(a,b),conf=new Map;for(let u=0;u<64;u++)for(let i=0;i<3;i++)for(let j=i+1;j<3;j++){let v=step(u,dirs[2*i]),w=step(u,dirs[2*j]),x=step(v,dirs[2*j]);let es=[eid(u,v),eid(v,x),eid(x,w),eid(w,u)];for(let e of es){if(!conf.has(e))conf.set(e,new Set);for(let f of es)conf.get(e).add(f)}}function loops(L){let out=[];for(let s=0;s<64;s++){function dfs(path,seen){let u=path.at(-1);if(path.length===L){if(adj[u].includes(s)&&path[1]<u){let edges=path.map((v,i)=>eid(v,path[(i+1)%L]));let ax=new Set(path.map((v,i)=>xyz(v).findIndex((x,k)=>x!==xyz(path[(i+1)%L])[k])));out.push({v:new Set(path),e:new Set(edges),wind:ax.size===1});}return}for(let v of adj[u])if(v>s&&!seen.has(v)){seen.add(v);dfs([...path,v],seen);seen.delete(v)}}dfs([s],new Set([s]))}return out}let L4=loops(4),L6=loops(6);assert(L4.length===240&&L4.filter(a=>a.wind).length===48&&L6.length===2560,"cycles");
let key=a=>[...a.e].sort((x,y)=>x-y).join(","),known=new Set(L6.map(key)),done=new Set,reps=[];const perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]];
for(let a of L6){if(done.has(key(a)))continue;let keys=new Set;for(let p of perms)for(let sig=0;sig<8;sig++)for(let t=0;t<64;t++){let h=x=>id(...p.map((k,i)=>(sig>>i&1?-1:1)*xyz(x)[k]+xyz(t)[i]));let ke=[...a.e].map(e=>eid(h(e>>6),h(e&63))).sort((x,y)=>x-y).join(",");keys.add(ke)}for(let k of keys){if(!known.has(k))throw Error("orbit");done.add(k)}let q=0;for(let e of a.e){let i=xyz(e>>6),j=xyz(e&63);for(let k=0;k<3;k++)if(Math.abs(i[k]-j[k])===3)q^=1<<k}reps.push({keys:[...a.e],v:[...a.v],size:keys.size,q})}
if(done.size!==L6.length)throw Error("orbits");

const L8=loops(8);assert(L8.length===39840,"L8");
let P4=[L4.find(a=>!a.wind),L4.find(a=>a.wind)].map(a=>({keys:[...a.e],v:[...a.v],size:a.wind?48:192,q:0}));
function info(a){a.keys=a.keys||[...a.e];a.v=[...a.v];a.q=0;for(let e of a.keys){let i=xyz(e>>6),j=xyz(e&63);for(let k=0;k<3;k++)if(Math.abs(i[k]-j[k])===3)a.q^=1<<k}a.vm=[0,0];a.sm=[0,0,0];for(let v of a.v){a.vm[v>>5]|=1<<(v&31);let x=xyz(v);for(let k=0;k<3;k++)a.sm[k]|=1<<x[k]}a.L=a.keys.length;return a}
for(let a of [...L4,...L6,...L8,...P4,...reps])info(a);
function maxmask(es){let best=0;function rec(i,chosen){if(chosen.length+es.length-i<=best)return;if(i===es.length){best=Math.max(best,chosen.length);return}rec(i+1,chosen);if(chosen.every(e=>!conf.get(e).has(es[i])))rec(i+1,[...chosen,es[i]])}rec(0,[]);return best}
for(let a of [...L4,...L6,...L8,...P4,...reps])a.k=maxmask(a.keys);
let pat=Array.from({length:16},()=>Array.from({length:16},()=>[]));function arc(s,l){let m=0;for(let j=0;j<=l;j++)m|=1<<((s+j)%4);return m}
for(let x=1;x<16;x++)for(let y=1;y<16;y++)if(!(x&y)){let p=new Set;for(let sf=0;sf<4;sf++)for(let lf=0;lf<=2;lf++)if((arc(sf,lf)&x)===x)for(let sc=0;sc<4;sc++)for(let lc=0;lc<=2;lc++)if((arc(sc,lc)&y)===y){let g1=((sc-sf+4)%4)-lf,g2=4-lf-lc-g1;if(g1>=1&&g2>=1){let st=[lf,lc,g1,g2].join(",");if(!p.has(st)){p.add(st);pat[x][y].push([lf,lc,g1,g2])}}}}
function groups(a,B){let M=new Map,G=[],ids=[];for(let b of B){let priv=maxmask(b.keys.filter(e=>!a.keys.includes(e))),key=[b.q,b.k,priv,...b.sm].join(",");let gid=M.get(key);if(gid===undefined){gid=G.length;M.set(key,gid);G.push({q:b.q,k:b.k,priv,sm:b.sm,L:b.L,n:0})}G[gid].n++;ids.push(gid)}return{G,ids}}
const Q=10n**18n,ce=(a,b)=>(a+b-1n)/b,cp=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||0)*Q+BigInt(b.padEnd(18,"0"))},cm=(a,b)=>ce(a*b,Q),pwr=(a,n)=>{let z=Q;for(let k=0;k<n;k++)z=cm(z,a);return z};
function sqrtq(a){let l=0n,u=Q;while(u*u<a*Q)u*=2n;while(u-l>1n){let m=(l+u)/2n;if(m*m>=a*Q)u=m;else l=m}return a===0n?0n:u}
const rr=cp(".0145"),hh=[0n,0n,cp(".000824"),cp(".00001195"),cp(".000000174")],ss=cp(".3421"),r4c=cp(".6581"),r1b=cp(".2402"),vs=Array.from({length:9},(_,k)=>Q+3n*pwr(ss,k));
function mn(a){if(a.q)return 0n;if(a.L===4)return cp(".485208");if(a.L===6)return cp(".192");let z=2n*pwr(r4c,a.k);return z<cp("1.317")?z:cp("1.317")}
let cache=new Map;
function cap(a,b,c,score,pattern,direct,innerScore){let[lf,lc,d1,d2]=pattern,key=[a.L,a.q?1:0,a.k,b.L,b.q?1:0,b.k,b.priv,c.L,c.q?1:0,c.k,score?1:0,direct?1:0,innerScore?1:0,...pattern].join(",");if(cache.has(key))return cache.get(key);
let MF=direct?4n*Q:2n*(2n*Q+mn(a)),tempF=hh[4-lf]+hh[4],VF=cm(vs[a.k],vs[direct?b.k:b.priv])+cm(cm(MF,MF),tempF),mF0=c.q?0n:sqrtq(cm(vs[a.k],vs[b.k]))+cm(MF,tempF),mF=innerScore&&mF0>cp('.2194')?cp('.2194'):mF0,NF=MF+mF;
let tempC=hh[4-lc]+hh[4],vc=score?cp(".109636"):sqrtq(vs[c.k]+4n*tempC),nc=score?cp("2.505"):2n*Q+mn(c)+(c.q?0n:2n*tempC);
let va=sqrtq(VF),small=innerScore&&va>cp('.2194')?cp('.2194'):va,rp=pwr(rr,d1),rq=pwr(rr,d2),lfac=cm(rp>rq?rp:rq,va)+cm(rp>rq?rq:rp,small);let z=cm(lfac,vc)+cm(cm(NF,nc),cm(hh[2],pwr(rr,d1+d2-2))+(c.q?0n:cm(hh[4-lf],hh[4-lc])));z=cm(z,z);cache.set(key,z);return z}
function lookup(a,b,c,direct){let m=null,sc=false;for(let axis=0;axis<3;axis++){let x=a.sm[axis]|b.sm[axis],y=c.sm[axis];for(let p of pat[x][y]){let score=c.L===4&&c.q===0&&(y&(y-1))!==0&&p[1]===1,am=a.sm[axis],bm=b.sm[axis],ap=(am&(am-1))!==0,oneB=(bm&(bm-1))===0,bitB=bm&(bm-1),twoB=bitB!==0&&(bitB&(bitB-1))===0,innerScore=!direct&&a.L===4&&a.q===0&&ap&&(oneB||(twoB&&am!==bm)),z=cap(a,b,c,score,p,direct,innerScore);if(m===null||z<m){m=z;sc=score}}}return[m,sc]}
function run(R,B,C){let same=B===C,ret={tot:0,qual:0,isoA:0,isoB:0,isoC:0,score:0,sep:0n,sectors:{}};
for(let a of R){let bg=groups(a,B),cg=same?bg:groups(a,C),BG=bg.G,CG=cg.G,N=new Uint32Array(BG.length*CG.length),qtot=0;
for(let i=0;i<B.length;i++){let b=B[i];for(let j=same?i+1:0;j<C.length;j++){let c=C[j];if((b.vm[0]&c.vm[0])||(b.vm[1]&c.vm[1])||((b.q^c.q)!==a.q))continue;let x=bg.ids[i],y=cg.ids[j];if(same&&x>y){let t=x;x=y;y=t}N[x*CG.length+y]++;qtot++}}
let q=0,e=0n,ia=0,ib=0,ic=0,sc=0,incB=Array(BG.length).fill(0n),incC=same?incB:Array(CG.length).fill(0n);
for(let i=0;i<BG.length;i++){let b=BG[i];for(let j=same?i:0;j<CG.length;j++){let c=CG[j],num=N[i*CG.length+j];if(!num)continue;let va=lookup(b,c,a,true),vb=lookup(a,c,b,false),vc=lookup(a,b,c,false),opt=[va,vb,vc],k=-1,val=null;for(let kk=0;kk<3;kk++)if(opt[kk][0]!==null&&(val===null||opt[kk][0]<val)){k=kk;val=opt[kk][0]}if(k<0)continue;
q+=num;e+=BigInt(num)*val;if(opt[k][1])sc+=num;if(k===0)ia+=num;else if(k===1){ib+=num;assert(num===b.n*c.n,"isolated B ensures full disjoint class pair");incC[j]+=BigInt(b.n)*cm(mn(b),mn(b))}else{ic+=num;assert(num===b.n*c.n,"isolated C ensures full disjoint class pair");incB[i]+=BigInt(c.n)*cm(mn(c),mn(c))}}}
ret.tot+=qtot*a.size;ret.qual+=q*a.size;ret.isoA+=ia*a.size;ret.isoB+=ib*a.size;ret.isoC+=ic*a.size;ret.score+=sc*a.size;ret.sep+=BigInt(a.size)*e;let sector=a.q?1:0,z=ret.sectors[sector]||(ret.sectors[sector]={tot:0,qual:0,isoA:0,sep:0n,inc:{}});z.tot+=qtot*a.size;z.qual+=q*a.size;z.isoA+=ia*a.size;z.sep+=BigInt(a.size)*e;
for(let[L,ar]of[[B[0].L,incB],[C[0].L,incC]]){let mx=ar.reduce((x,y)=>x>y?x:y,0n);if(mx>(z.inc[L]||0n))z.inc[L]=mx}
}
let p=R[0].L+12;ret.weighted=cm(ret.sep,pwr(r1b,p));for(let z of Object.values(ret.sectors)){z.weighted=cm(z.sep,pwr(r1b,p));for(let L of Object.keys(z.inc))z.inc[L]=cm(z.inc[L],pwr(r1b,12-(+L)))}
return ret}
assert(2n*(cp('.109636')+cm(cp('2.5'),hh[3])+cm(cp('.004809'),hh[4]))<cp('.2194'),"one-sided score endpoint");
const result={A4F66:run(P4,L6,L6),A6F66:run(reps,L6,L6),A4F48:run(P4,L4,L8),A6F48:run(reps,L4,L8)};
console.log(JSON.stringify(result,(_,v)=>typeof v==="bigint"?v.toString():v));

const guard=[
["A4F66",151372416,178642944,cp(".000041734"),cp(".006408"),cp(".006288")],
["A6F66",1206434944,1603117056,cp(".000014579"),cp(".006408"),cp(".006288")],
["A4F48",382287168,451356672,cp(".000101709"),null,null],
["A6F48",3216274944,4276912128,cp(".000039551"),null,null]];
for(let[n,q,t,base,i0,i1]of guard){let g=result[n];assert(g.qual===q&&g.tot===t,n+" exact geometry");assert(g.weighted<base,n+" base cross");if(i0){assert(g.sectors[0].inc[6]<i0&&g.sectors[1].inc[6]<i1,n+" incidence")}}
function corrected66(g,g0,g1){let t=0n;for(let s of[0,1]){let z=g.sectors[s],corr=cm(z.inc[6],s?3n*g1:g0);let b=sqrtq(z.weighted)+sqrtq(corr);t+=cm(b,b)}return t}
const t4=corrected66(result.A4F66,cp(".0004942"),cp(".000021667")),t6=corrected66(result.A6F66,cp(".0013138"),cp(".000036"));assert(t4<cp(".000070")&&t6<cp(".000047"),"conditional qualifying F66 corrected");
console.log("separated factor exact guards PASS",String(t4),String(t6));

function corrected48(g,e0,e1,c0,c1){let t=0n;for(let s of[0,1]){let z=g.sectors[s],low4=s?3n*c1:c0,low8=s?3n*sqrtq(cm(e1,ce(cp(".000155792897"),3n))):sqrtq(cm(e0,cp(".000155196914")));let corr=cm(z.inc[4],low4)+cm(z.inc[8],low8);let b=sqrtq(z.weighted)+sqrtq(corr);t+=cm(b,b)}return t}
let t48a=corrected48(result.A4F48,cp(".00236"),ce(cp(".000652"),3n),cp(".00236"),ce(cp(".000652"),3n)),t48b=corrected48(result.A6F48,cp(".0013138"),cp(".000036"),cp(".0004942"),cp(".000021667"));
assert(t48a<cp(".000526")&&t48b<cp(".000225"),"conditional qualifying F48 corrected");
console.log("F48 qualifying using generic actual simple8 E guard",String(t48a),String(t48b),"PASS");

function sectorCap(n,s){let z=result[n].sectors[s],E=n.startsWith("A4")?(s?ce(cp(".000652"),3n):cp(".00236")):(s?cp(".000036"):cp(".0013138")),LH=s?cp(".000021667"):cp(".0004942"),corr;if(n.endsWith("F66"))corr=cm(z.inc[6],(s?3n:1n)*(n.startsWith("A4")?LH:E));else{let C4=n.startsWith("A4")?E:LH,ET=s?ce(cp(".000155792897"),3n):cp(".000155196914"),C8=sqrtq(cm(E,ET));corr=(s?3n:1n)*(cm(z.inc[4],C4)+cm(z.inc[8],C8))}let v=cm(sqrtq(z.weighted)+sqrtq(corr),sqrtq(z.weighted)+sqrtq(corr));return s?ce(v,3n):v}
for(let[n,x,y]of[["A4F66",".000059561171",".000001138374"],["A6F66",".000040549492",".000001959731"],["A4F48",".000390056951",".000029992324"],["A6F48",".000175839639",".000015939546"]])assert(sectorCap(n,0)<cp(x)&&sectorCap(n,1)<cp(y),n+" sector guards");
console.log("exact one-sided per-sector guards PASS");
