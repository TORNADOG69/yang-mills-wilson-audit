# Pure adjoint plaquette D8 actual frame
Author exact replay, independent review requested. 81 neutral plaquettes, weight r2^4. Reference one-face χ2²=1+χ2+χ4, r2(1)<.039226,r4(1)<.000481, relative torus density bound as D4 (one selected face), centered variance <1.107, mean <.118. Two distinct faces ref centered cross <.00028 by independent face variables + relative error .000244. Ref one-plane op <1.054. Actual vacuum δ perturb and finite mixture as prior. D4 same-face χ1χ2=χ1+χ3 gives covariance <.444; different ref <.0003. P6 reference rectangle constituent χ1(XY) conditional r1 χ1(X), covariance with χ2 constituent <.109, disjoint <.002; constituent iff share3 boundary edges (rectangle omits internal chord). 
Temporal adj mark B=3 V*R_adjpair V; adjacent sites full per-charge η<.158 and all HS via eval diagonal sum <.004255145, centered QHS add |μ|√h2. Vacuum-adjacent paths direct D2 n2 eigen r2 leading constant 3r2δ. D3 fundamental triangle winding charge odd excluded from vacuum class. D4 wrap adj path (weight r2², projected χ2 winding norm<1.001); two fundamental plaquette cycle tensors with adjoint endpoint norm3/4 (normalized TT projection4/3), overlap direct adj path=χ1(plaquette)/√3; contribution ≤2r1⁴*.481*.953 after factor3. D>=6 neutral tail eval ≤.000005718707, op M√tail; add3 tail +3*.158δ vacuum replacement. Thus projected endpoints <.036. 
Actual sameplane self/cross vs D4 and P6 reference Gram, parallel width0, perpendicular thin mark group QHS. N6 always thin, choose time normal adj plane. Exact E_adj8=.0000000008983300683607011, direct one-way C4=.0000003236632400052299, C_simple6=.00000009047214547399865. Lower pair6/adj winding6 use rigorous block HS min from E caps: pair≤.0000002323 (outward .000000233), adj winding≤.0000000114 (outward .000000012). Other D8 crosses PSD tiny; no full seed.
Standalone checker:
```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));

const modes={};for(let a of all[8]){let n=[0,0,0];for(let e of a.es)n[E[e][2]]++;let t=[];for(let i=0;i<3;i++){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size===2&&n[i]===2)t.push(i)}let k=a.q+";"+n.sort((a,b)=>a-b).join(",")+";thin="+t.length;modes[k]=(modes[k]||0)+1}console.log(modes);

const mask=es=>es.reduce((m,e)=>m|(1n<<BigInt(e)),0n), bit=e=>1n<<BigInt(e),deg=es=>{let d=Array(27).fill(0);for(let e of es){d[E[e][0]]++;d[E[e][1]]++}return d},Q8=new Map,Q6=new Map,rank=(d)=>d.reduce((p,n)=>p*(n===4?2:1),1);
for(let a of all[8])Q8.set(mask(a.es),{es:a.es,q:a.q,kind:"simple8",rank:1});
for(let [l,m]of [[3,5],[4,4]])for(let i=0;i<all[l].length;i++)for(let j=l===m?i+1:0;j<all[m].length;j++){let a=all[l][i],b=all[m][j];if(a.es.some(e=>b.es.includes(e)))continue;let es=a.es.concat(b.es),key=mask(es),d=deg(es),v={es,q:a.q^b.q,kind:l+"+"+m,rank:rank(d)};if(Q8.has(key)){let p=Q8.get(key);if(p.rank!==v.rank||p.q!==v.q)throw Error("conflict");p.kind="multi";}else Q8.set(key,v)}
for(let a of all[6])Q6.set(mask(a.es),{es:a.es,q:a.q});for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j],es=a.es.concat(b.es);Q6.set(mask(es),{es,q:a.q^b.q})}
let out={};function add(k,q,r){let p=out[k+";"+q]||[0,0];p[0]++;p[1]+=r;out[k+";"+q]=p}
for(let a of Q8.values())add(a.kind,a.q,a.rank);
for(let a of all[4]){let A=new Set(a.path);for(let v=0;v<27;v++)if(!A.has(v)){let c=adj[v].filter(([w])=>A.has(w));for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++){if(c[i][0]===c[j][0])continue;add("4+n2path",0,1)}}}
for(let a of Q6.values()){let d=deg(a.es),M=mask(a.es);for(let e=0;e<E.length;e++){if(M&bit(e))continue;let [u,v]=E[e];if(!d[u]||!d[v])continue;let r=rank(d);if(d[u]===4)r=r/2*3;if(d[v]===4)r=r/2*3;add("6+n2chord",a.q,r)}}
for(let a of all[4])add("adj4",0,1);
console.log("D8 support/mode by kind",out);

let mix=[];
for(let a of all[4]){let A=new Set(a.path);for(let v=0;v<27;v++)if(!A.has(v)){let c=adj[v].filter(([w])=>A.has(w));for(let i=0;i<c.length;i++)for(let j=i+1;j<c.length;j++)mix.push({odd:a.es,adj:[c[i][1],c[j][1]],q:0,kind:"theta4"})}}
for(let a of Q6.values()){let d=deg(a.es),M=mask(a.es);for(let e=0;e<E.length;e++){if(M&bit(e))continue;let [u,v]=E[e];if(!d[u]||!d[v])continue;let ds=Array.from({length:27},(_,i)=>i),find=i=>{while(ds[i]!==i)i=ds[i];return i};for(let f of a.es){let[x,y]=E[f],i=find(x),j=find(y);ds[i]=j}mix.push({odd:a.es,adj:[e],q:a.q,kind:find(u)===find(v)?"theta6":"bridge66"})}}
console.log("mixed kind counts",count(mix,a=>a.kind+";"+a.q))

const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x),bm=e=>1n<<BigInt(e);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),cf=E.map((_,i)=>bm(i));for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
const r1=P(".658048"),r2=P(".341953"),r1ref=P(".433128"),r2ref=P(".133746"),w6=mul(pow(P(".2402"),6),P(".039226")),w4=mul(pow(P(".2402"),4),pow(P(".039226"),2));
function vertexDegree(es){let d=Array(27).fill(0);for(let e of es){let[u,v]=E[e];d[u]++;d[v]++}return d}
function pathsTheta(a){let dd=vertexDegree(a.adj),[u,v]=dd.map((d,i)=>d===1?i:-1).filter(i=>i>=0),res=[];function rec(w,vs,es){if(w===v){res.push(mask(es));return}for(let[z,e]of adj[w])if(a.odd.includes(e)&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);if(res.length!==2||res[0]&res[1]||(res[0]|res[1])!==mask(a.odd))throw Error("theta paths");return res}
function pathsBridge(a){let m=mask(a.odd),z=E[a.odd[0]][0],vs=new Set([z]),todo=[z],es=[];while(todo.length){let w=todo.pop();for(let[v,e]of adj[w])if(a.odd.includes(e)){es.push(e);if(!vs.has(v)){vs.add(v);todo.push(v)}}}let A=mask([...new Set(es)]);return[A,m^A]}
function variance(a,t){let[A,B]=a.paths,best=a.kind==="bridge66"?P("5.34"):P("12"),es=a.odd;for(let m=0;m<1<<es.length;m++){let S=0n,ka=0,kb=0,ok=true;for(let j=0;j<es.length;j++)if(m>>j&1){let e=es[j],x=bm(e);if(S&cf[e]){ok=false;break}S|=x;if(A&x)ka++;else kb++}if(!ok)continue;let x=pow(t,ka),y=pow(t,kb),v=a.kind==="bridge66"?Q+ce(x+y,3n)+ce(11n*mul(x,y),3n):Q+2n*(x+y)+7n*mul(x,y);best=min(best,v)}return best}
for(let a of mix){a.f=mask(a.odd);a.ad=mask(a.adj);a.m=a.f|a.ad;a.paths=a.kind==="bridge66"?pathsBridge(a):pathsTheta(a);a.M=a.kind==="bridge66"?P("2.309402"):P("3.464102");a.V=variance(a,r2);a.Vref=variance(a,r2ref);a.w=a.kind==="theta4"?w4:w6}
const memo=new Map,memoRef=new Map;
function best(f,a,ref=false){if(!f&&!a)return Q;let memo0=ref?memoRef:memo,k=f+":"+a,z=memo0.get(k);if(z!==undefined)return z;let x=(f|a)&-(f|a),e=x.toString(2).length-1,rr=f&x?(ref?r1ref:r1):(ref?r2ref:r2);z=min(best(f&~x,a&~x,ref),mul(rr,best(f&~cf[e],a&~cf[e],ref)));memo0.set(k,z);return z}
function cov(a,b,ref=false){if(a.q!==b.q)return 0n;let fa=a.f&~b.m,aa=a.ad&~b.m,fb=b.f&~a.m,ab=b.ad&~a.m,A=ref?a.Vref:a.V,B=ref?b.Vref:b.V;return min(root(mul(A,B)),mul(mul(a.M,b.M),best(fa|fb,aa|ab,ref)),mul(mul(a.M,best(fa,aa,ref)),root(B)),mul(mul(b.M,best(fb,ab,ref)),root(A)))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,reps=[],lookup=new Map(mix.map(a=>[a.f+":"+a.ad,a]));for(let a of mix){let k=a.f+":"+a.ad;if(seen.has(k))continue;let orbit=new Set(ts.map(z=>mask(a.odd.map(e=>z[e]))+":"+mask(a.adj.map(e=>z[e]))));for(let s of orbit){if(!lookup.has(s))throw Error("orbit");seen.add(s)}reps.push({a,n:orbit.size})}console.log("mixed reps",reps.length);
let caps={};for(let {a,n}of reps){let s={};for(let b of mix)if(a.q===b.q){let k=a.kind+":"+b.kind+":"+(a.q?1:0),v=mul(mul(a.w,b.w),sq(cov(a,b)));caps[k]=(caps[k]||0n)+BigInt(n)*v;s[b.kind]=(s[b.kind]||0)+num(v)}console.log("rep",a.kind,a.q,n,"V",num(a.V),"Vref",num(a.Vref),s)}
console.log("actual weighted local",Object.fromEntries(Object.entries(caps).map(([k,v])=>[k,num(v)])));

const h2=P(".011179"),h3=P(".000726"),de=P(".0201"),r0=P(".038612"),rD=P(".007868");
function normal(a){let d=new Set([...a.odd,...a.adj].map(e=>E[e][2]));return [0,1,2].find(i=>!d.has(i))}
function plane(a,i){return xyz(E[a.odd[0]][0])[i]}
function mis(r){let m=0;for(let n=0;n<r.length;n++){}return 0} // no use
function sLoop(a){let m=mask(a.es),j=new Set(a.es.map(e=>E[e][2])),norm=[0,1,2].find(i=>!j.has(i));let va=Q+3n*r2,vr=Q+3n*r2ref,c=2n*best(m,0n,true);
if(a.es.length===4){va=P("1.1");vr=P(".889");c=P(".481")}
if(a.es.length===6&&!a.q&&norm!==undefined){va=P("1.048064");vr=P("1.005");c=P(".117")}
return {...a,f:m,ad:0n,m,M:2n*Q,V:va,Vref:vr,w:pow(P(".2402"),a.es.length),norm,c:a.q?0n:c,odd:a.es,adj:[]}}
let loops={};for(let l of [4,6,8])loops[l]=all[l].map(sLoop);
for(let a of mix)a.c=a.q?0n:mul(a.M,best(a.f,a.ad,true));

const cov0=cov;
function inv(ns){let d=[1];for(let n of ns){let a=Array(d.length+n).fill(0);for(let j=0;j<d.length;j++)if(d[j])for(let k=Math.abs(j-n);k<=j+n;k+=2)a[k]+=d[j];d=a}return d[0]||0}
function root3(x){let t=x*Q*Q,lo=0n,hi=Q;while(hi**3n<t)hi*=2n;while(hi-lo>1n){let m=(hi+lo)/2n;if(m**3n>=t)hi=m;else lo=m}return hi}
let cache1D=new Map;
function profileNorm(ext){let key=ext.map(r=>r.slice().sort().join(",")).join(";");if(cache1D.has(key))return cache1D.get(key);let t=pow(P(".2402"),3),sum=0n,N=8,D=ext.flat().reduce((p,n)=>p*BigInt(n+1),1n);for(let a=0;a<=N;a++)for(let b=0;b<=N;b++)for(let c=0;c<=N;c++){let n=inv([a,c,...ext[0]])*inv([a,b,...ext[1]])*inv([b,c,...ext[2]]);if(n)sum+=BigInt(n)*pow(t,a+b+c)}
let den=Q-t,tail=ce(3n*D*pow(t,N+1)*Q**3n,den**3n);let v=root3(sum+tail);cache1D.set(key,v);return v}
function internalTheta(a){return a.kind==="theta6"&&!a.q&&normal(a)!==undefined&&a.paths.every(m=>{let n=0;for(let x=m;x;x&=x-1n)n++;return n===3})}
function wrapTheta(a){return a.kind==="theta4"||a.kind==="theta6"&&!a.q&&normal(a)!==undefined&&!internalTheta(a)}
function thetaProfiles(a,b=null){let axis=E[a.adj[0]][2],other=[0,1,2].find(i=>i!==axis&&i!==normal(a)),ext=Array.from({length:3},()=>Array.from({length:3},()=>[]));
for(let e of a.odd){let[u,v,j]=E[e];if(j===axis)ext[xyz(u)[axis]][xyz(u)[other]].push(1)}for(let e of a.adj){let[u,v,j]=E[e];if(j===axis)ext[xyz(u)[axis]][xyz(u)[other]].push(2)}
if(b)for(let e of b.es){let[u,v,j]=E[e];if(j===axis)ext[xyz(u)[axis]][xyz(u)[other]].push(1)}
let ans=Q;for(let e of ext)ans=mul(ans,profileNorm(e));return ans}
for(let a of mix){if(internalTheta(a)){a.Vref=mul(Q+P(".0016"),Q+4n*P(".039226")+7n*sq(P(".039226")));a.c=P(".202")}
else if(wrapTheta(a))a.c=min(a.c,mul(P("1.154701"),thetaProfiles(a)))}
function refCross4(a,b){if(internalTheta(a)){let constituent=a.paths.some(p=>(p|a.ad)===b.m);return P(constituent?".373":".0018")}if(wrapTheta(a)){let raw=mul(P("2.309402"),thetaProfiles(a,b));return raw+mul(P(".481"),a.c)}return 100n*Q}
function rCov(a,b,ref=false){let z=cov0(a,b,ref);if(ref){if(a.kind&&b.es&&b.es.length===4)z=min(z,refCross4(a,b));else if(b.kind&&a.es&&a.es.length===4)z=min(z,refCross4(b,a))}return z}
function frame(list,opCap){let row=0n,hs=0n,D=0n,V=0n,F=0n,cmax=0n,sm=0n;for(let a of list){let rr=0n;for(let b of list){let v=rCov(a,b,true);rr+=v;hs+=sq(v)}if(rr>row)row=rr;let d=mul(de,a.M+a.c);D+=sq(d);let v=root(a.Vref)+d;if(v>V)V=v;let f=a.M+a.c+mul(2n*a.M,de);if(f>F)F=f;if(a.c>cmax)cmax=a.c;sm+=sq(a.M+a.c)}
let op=root(row);if(opCap)op=min(op,opCap);let Dh=root(D);return{list,op,H:root(hs),D:Dh,vac:op+Dh,V,F,cmax,sm}}
function same(A,B,ident=false){let H=root(A.list.reduce((s,a)=>s+B.list.reduce((s,b)=>s+sq(rCov(a,b,true)),0n),0n)),v=H+mul(A.op,B.D)+mul(B.op,A.D)+mul(A.D,B.D);if(!ident)v+=mul(sq(de),mul(A.op,B.op));return sq(v+mul(6n*h3,root(mul(A.sm,B.sm))))}
function parallel(A,B,q=0){return sq(mul((q?rD:r0)+sq(q?rD:r0),mul(A.V,B.V))+mul(mul(A.F,B.F),h3+(q?0n:sq(h3))))}
const F4=frame(loops[4].filter(b=>b.norm===2&&plane(b,2)===0),P(".968"));F4.vac=P("1.118");F4.V=P(".995");F4.F=P("2.562");
let planar=mix.filter(a=>normal(a)!==undefined),frames={};
function cat(a){return a.kind+":"+(a.q?1:0)}
for(let k of ["theta4:0","theta6:0","theta6:1","bridge66:0"]){let list=planar.filter(a=>cat(a)===k&&normal(a)===2&&plane(a,2)===0&&(!a.q||a.q===3));frames[k]=frame(list);console.log("frame",k,list.length,Object.fromEntries(Object.entries(frames[k]).filter(([k,v])=>typeof v==="bigint").map(([k,v])=>[k,num(v)])))}
const sqrt3=P("1.732051"),M=P("2.682"),RR=P(".2402"),F4n=P("2.562"),B4=P("1.118"),V4=P(".995"),rq=P(".027419");
const etaF=P(".293"),hsF=P(".327"),etaTriple=P(".157"),hsTriple=mul(M,root(4n*P(".003422706280"))),etaAdj=P(".044"),hsAdj=mul(M,root(4n*P(".000266681249")));
function thinInfo(a,i){let verts=new Set(a.odd.flatMap(e=>E[e].slice(0,2))),cs=new Set([...verts].map(v=>xyz(v)[i])),cr=a.odd.filter(e=>E[e][2]===i);if(cs.size!==2||cr.length!==2)return null;let lo=[...cs].find(p=>!cs.has((p+2)%3));return{lo}}
function marked(a,i){
if(a.kind==="bridge66"){if(E[a.adj[0]][2]!==i)return null;let lo=xyz(E[a.adj[0]][0])[i],bop=mul(P("2.309402"),etaAdj),hs=mul(P("2.309402"),hsAdj)+(a.q?0n:mul(bop,root(h2)));return{lo,cap:[bop,bop],norm:a.q?bop:2n*bop,hs}}
let ti=thinInfo(a,i);if(!ti)return null;let {lo}=ti,adjT=a.adj.filter(e=>E[e][2]===i);
if(a.kind==="theta6"&&adjT.length===1){let bop=mul(2n*sqrt3,etaTriple),eta=mul(M,root(P(".000093873249"))),n=mul(2n*sqrt3,mul(pow(RR,2),de)+eta+mul(etaTriple,de)),hs=mul(2n*sqrt3,hsTriple)+mul(bop,root(h2));return{lo,cap:[n,n],norm:2n*bop,hs}}
if(!adjT.length){let s=xyz(E[a.adj[0]][0])[i],near=(s-lo+3)%3,bop=mul(2n*sqrt3,etaF),hs=mul(2n*sqrt3,hsF)+mul(bop,root(h2)),isNP=normal(a)===undefined,even=!isNP&&a.kind==="theta6",tail=mul(M,root(even?P(".000205889"):P(".000035950"))),err=mul(2n*sqrt3,tail+mul(etaF,de)),nNear,nFar;
if(even){nNear=mul(mul(pow(RR,2),P("1.154701")),P("1.001"))+err;nFar=mul(mul(2n*pow(RR,2),sqrt3),de)+err}
else{nNear=mul(mul(RR,isNP?sqrt3:P("1.154701")),isNP?P(".953"):P("1.001"))+mul(mul(2n*pow(RR,3),P(".240323")),2n*sqrt3)+err;nFar=mul(mul(2n*RR,sqrt3),de)+mul(mul(2n*pow(RR,3),sqrt3),P(".953"))+err}
let cap=near===0?[nNear,nFar]:[nFar,nNear];return{lo,cap,norm:2n*bop,hs}}
return null}
function wideCap(a,i){if(a.kind==="bridge66")return null;let ad=a.adj.filter(e=>E[e][2]===i).length,odd=a.odd.filter(e=>E[e][2]===i).length;if(a.kind==="theta4"&&ad===2&&odd===2)return P(".001843"); // factor2/sqrt3 *.327*(4^(1/3)*.044)^2
if(a.kind==="theta6"&&normal(a)!==undefined&&ad===1&&odd===4)return P(".00867"); // factor2/sqrt3 *.327²*(4^(1/3)*.044)
return null}
function group(a,i,g,F,p){if(!g.length)return 0n;let x=marked(a,i),w=wideCap(a,i),raw=g.reduce((s,b)=>s+sq(cov(a,b)),0n);if(w!==null)return min(raw,BigInt(g.length)*sq(mul((a.q?1n:2n)*F.F,w)));if(!x)return raw;let d=(p-x.lo+3)%3,t=mul(mul(F.F,x.hs),mul(r0,root(h2)))+(a.q?0n:mul(mul(F.F,x.norm),mul(h2,h3)))+(d===2?0n:mul(sq(a.q?rD:r0),mul(F.V,x.cap[1-d]))),bound=d===2?BigInt(g.length)*sq(mul(mul(a.q?rD:r0,F.V),x.cap[0]+x.cap[1])+t):sq(mul(F.vac,x.cap[d])+mul(root(BigInt(g.length)*Q),t));return min(raw,bound)}
function pairBound(a,b){let best=sq(cov(a,b));for(let i=0;i<3;i++){let x=marked(a,i),y=marked(b,i);if(!x||!y)continue;let d=(y.lo-x.lo+3)%3;if(!d)continue;let r=a.q?rD:r0,z=d===1?mul(x.cap[1],y.cap[0])+mul(r,mul(x.cap[0],y.cap[1])):mul(x.cap[0],y.cap[1])+mul(r,mul(x.cap[1],y.cap[0]));z+=mul(r0,mul(x.hs,y.hs));if(!a.q)z+=mul(mul(x.norm,y.norm),sq(h2));best=min(best,sq(z))}return best}
function simpleMarked(a,i){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi);if(te.length!==2)return null;
let uu=te.map(e=>E[e].slice(0,2).find(v=>xyz(v)[i]===lo)),U=xyz(uu[0]),V=xyz(uu[1]),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),base=es=>es.map(e=>{let p=xyz(E[e][0]);p[i]=0;return id(...p)+","+E[e][2]}).sort().join(";"),same=base(x)===base(y);let cap;
if(d===1){if(x.length===2&&y.length===2&&same)cap=[P(".126"),P(".126")];else if(x.length===1&&y.length===3)cap=[P(".079"),P(".301")];else if(x.length===3&&y.length===1)cap=[P(".301"),P(".079")];else throw Error("adj geom")}
else{if(x.length!==2||y.length!==2)throw Error("diag geom");cap=[P(same?".097":".138"),P(same?".097":".138")]}return{lo,cap,hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444")}}
let D6=loops[6],N6=D6.filter(a=>!a.q&&a.norm===undefined),P6=D6.filter(a=>!a.q&&a.norm!==undefined),Ch6=D6.filter(a=>a.q);
let F6=frame(P6.filter(b=>b.norm===2&&plane(b,2)===0),P("1.55"));F6.vac=root(mul(Q+h3,P("3.507071086")));F6.V=root(mul(Q+h3,P("1.048064")));F6.F=P("2.165");
let FC6=frame(Ch6.filter(b=>b.q===3&&b.norm===2&&plane(b,2)===0),root(P("13.715163961")));FC6.vac=P("3.964");FC6.V=P("1.225");FC6.F=2n*Q;
let D6map=new Map(D6.map(a=>[a.f,a])),seen6=new Set,rep6=[];for(let a of D6){if(seen6.has(a.f))continue;let orbit=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let m of orbit){if(!D6map.has(m))throw Error("D6 orbit");seen6.add(m)}rep6.push({a,n:orbit.size})}
function groupSimple(a,i,g,F,p){let x=simpleMarked(a,i);if(!x)return null;let raw=g.reduce((s,b)=>s+sq(cov(a,b)),0n),d=(p-x.lo+3)%3,t=mul(mul(F.F,x.hs),mul(r0,root(h2)))+mul(mul(F.F,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r0),mul(F.V,x.cap[1-d]))),bound=d===2?BigInt(g.length)*sq(mul(mul(r0,F.V),x.cap[0]+x.cap[1])+t):sq(mul(F.vac,x.cap[d])+mul(root(BigInt(g.length)*Q),t));return min(raw,bound)}

const adjW=pow(P(".039226"),4),rAdj1=P(".039226"),rAdj4=P(".051717"),adjP=loops[4].map(b=>({...b,kind:"adj4",f:0n,ad:b.m,odd:[],adj:b.es,M:3n*Q,V:Q+3n*r2+5n*rAdj4,Vref:P("1.107"),c:P(".118"),w:adjW}));
// explicit plane for adj plaque (its odd list empty)
function apPlane(a,i){return xyz(a.path[0])[i]}
let J=frame(adjP.filter(a=>a.norm===2&&apPlane(a,2)===0),P("1.054"));J.D=mul(3n*Q,mul(P("3.118"),de));J.vac=J.op+J.D;J.V=root(P("1.107"))+mul(P("3.118"),de);J.F=P("3.239");J.cmax=P(".118");J.sm=9n*sq(P("3.118"));
function sameRefSpecial(A,B,type){let hs=0n;for(let a of A.list)for(let b of B.list){let v;if(type==="adjAdj")v=a.m===b.m?P("1.107"):P(".00028");else if(type==="adjD4")v=a.m===b.m?P(".444"):P(".0003");else if(type==="adjP6")v=((a.m&b.m).toString(2).replaceAll("0","").length===3)?P(".109"):P(".002");else v=cov(a,b,true);hs+=sq(v)}let H=root(hs)+mul(A.op,B.D)+mul(B.op,A.D)+mul(A.D,B.D);if(type!=="adjAdj")H+=mul(sq(de),mul(A.op,B.op));return sq(H+mul(6n*h3,root(mul(A.sm,B.sm))))}
function adjMark(a,i){if(i===a.norm)return null;let cs=new Set(a.path.map(v=>xyz(v)[i])),lo=[...cs].find(v=>!cs.has((v+2)%3));let etaTail=mul(M,root(P(".000005718707"))),n=mul(3n*rAdj1,de)+mul(sq(rAdj1),P("1.001"))+mul(mul(2n*pow(RR,4),P(".481")),P(".953"))+3n*etaTail+mul(3n*P(".158"),de);if(n>=P(".036"))throw Error("adj endpoint");let bop=P(".474"),hs=mul(3n*M,root(P(".004255145")))+mul(bop,root(h2));return{lo,cap:[P(".036"),P(".036")],norm:2n*bop,hs}}
function groupWith(x,g,F,p,a){let d=(p-x.lo+3)%3,t=mul(mul(F.F,x.hs),mul(r0,root(h2)))+mul(mul(F.F,x.norm),mul(h2,h3))+(d===2?0n:mul(sq(r0),mul(F.V,x.cap[1-d]))),bound=d===2?BigInt(g.length)*sq(mul(mul(r0,F.V),x.cap[0]+x.cap[1])+t):sq(mul(F.vac,x.cap[d])+mul(root(BigInt(g.length)*Q),t));return min(bound,g.reduce((s,b)=>s+sq(cov(a,b)),0n))}
function pairWith(a,b,x,y){let best=sq(cov(a,b));if(!x||!y)return best;let d=(y.lo-x.lo+3)%3;if(!d)return best;let z=d===1?mul(x.cap[1],y.cap[0])+mul(r0,mul(x.cap[0],y.cap[1])):mul(x.cap[0],y.cap[1])+mul(r0,mul(x.cap[1],y.cap[0]));z+=mul(r0,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(h2));return min(best,sq(z))}
let Es=9n*sameRefSpecial(J,J,"adjAdj"),Ep=0n,Eo=0n,C4s=9n*sameRefSpecial(J,F4,"adjD4"),C4p=0n,C4o=0n,C6s=9n*sameRefSpecial(J,F6,"adjP6"),C6p=0n,C6o=0n;
let a=adjP[0],i=a.norm,p0=apPlane(a,i);
for(let b of adjP)if(b.norm===i&&apPlane(b,i)!==p0)Ep+=81n*min(sq(cov(a,b)),parallel(J,J));for(let b of loops[4])if(b.norm===i&&plane(b,i)!==p0)C4p+=81n*min(sq(cov(a,b)),parallel(J,F4));
for(let j=0;j<3;j++)if(j!==i)for(let z=0;z<3;z++){let g=adjP.filter(b=>b.norm===j&&apPlane(b,j)===z);Eo+=81n*groupWith(adjMark(a,j),g,J,z,a);let g4=loops[4].filter(b=>b.norm===j&&plane(b,j)===z);C4o+=81n*groupWith(adjMark(a,j),g4,F4,z,a)}
for(let b of P6)if(b.norm===i&&plane(b,i)!==p0)C6p+=81n*min(sq(cov(a,b)),parallel(J,F6));
for(let {a:b,n}of rep6)if(!b.q){if(b.norm===undefined){for(let i=0;i<3;i++)for(let p=0;p<3;p++){let g=adjP.filter(a=>a.norm===i&&apPlane(a,i)===p);C6o+=BigInt(n)*groupWith(simpleMarked(b,i),g,J,p,b)}}else{let j=b.norm;for(let i=0;i<3;i++)if(i!==j&&simpleMarked(b,i))for(let p=0;p<3;p++){let g=adjP.filter(a=>a.norm===i&&apPlane(a,i)===p);C6o+=BigInt(n)*groupWith(simpleMarked(b,i),g,J,p,b)}}}
for(let j=0;j<3;j++)if(j!==i)for(let z=0;z<3;z++){let g=P6.filter(b=>b.norm===j&&plane(b,j)===z&&!simpleMarked(b,i));C6o+=81n*groupWith(adjMark(a,j),g,F6,z,a)}
console.log("adjP marked",adjMark(a,[0,1,2].find(j=>j!==i)).cap.map(num),"frame",J.vac&&num(J.vac),num(J.V));
console.log("adjP E",num(mul(sq(adjW),Es+Ep+Eo)),"C4",num(mul(mul(adjW,pow(RR,4)),C4s+C4p+C4o)),"C6 simple",num(mul(mul(adjW,pow(RR,6)),C6s+C6p+C6o)),[Es,Ep,Eo,C4s,C4p,C4o,C6s,C6p,C6o].map(num));

```

