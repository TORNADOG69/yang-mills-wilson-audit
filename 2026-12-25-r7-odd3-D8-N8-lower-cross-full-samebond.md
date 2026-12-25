# Updated actual lower-family crosses with neutral nonplanar D8
Author exact, conditional on all-coincident same-bond projection audit and director planar6 same-plane Gram. C4/N8=.00003805607195183227, C_N6,N8=.000010289275154988577, C_P6,N8=.000005503325482244538 (all one-way). The N8 thin-axis normals use sharper width0/1 QHS group. Long-axis D4 uses min prior two-step long group and per-pair transfer (new four/coincident projection same bond, distinct-bond unchanged). N6 always thin on all axes so direct per-pair transfer min. P6 normal along N8 thin axis spatial group, otherwise two-step long N8 spatial group min and shared thin transfer.
For two-step long N8 with spatial P6 group, actual vacuum feature op≤sqrt((1+h3)*3.507071086), single norm≤sqrt((1+h3)*1.048064), centered mark norm2.165. Reference rectangle Gram row op<2.40 follows director exact same-plane gluing: two diagonal/exception ≤1.005 (reference raw bound), six one-face overlap ≤r1²*.89+.0016+.0016²<.053, ten disjoint ≤.0066+.0066²<.00665. Thus reference feature op<1.55; vacuum-reference mean difference ≤2δ sqrt(1.005)+δ²*(2+.117)<.042. Middle group low/low coefficient ≤2*1.55+2sqrt18*.042<3.457; exact endpoint and HS thermal bound as previous long proof with18 marks per group. Total C_P6,N8 sharpened from old .000029896425 to .000005503326 after both this and coincident same-bond.
All weighting one-way (multiply2 in total E). No cross with winding pair/adjoint D6 or reducible D8; no full seed.
Standalone exact checker.

```js
const id=(x,y,z)=>((x+3)%3)+3*((y+3)%3)+9*((z+3)%3),xyz=v=>[v%3,Math.floor(v/3)%3,Math.floor(v/9)],adj=Array.from({length:27},()=>[]),E=[];
for(let v=0;v<27;v++)for(let a=0;a<3;a++){let p=xyz(v);p[a]++;let w=id(...p),i=E.length;E.push([v,w,a]);adj[v].push([w,i,a,1]);adj[w].push([v,i,a,-1])}
let all={};
for(let L=3;L<=8;L++){let out=[];for(let v=0;v<27;v++){function rec(w,path,es,disp){if(path.length===L){for(let [u,e,a,d]of adj[w])if(u===v&&path[1]<w){let D=disp.slice();D[a]+=d;let q=D.reduce((q,x,i)=>q^((Math.abs(x/3)%2)<<i),0);out.push({path,es:es.concat(e),q})}return}for(let[u,e,a,d]of adj[w])if(u>v&&!path.includes(u)){let D=disp.slice();D[a]+=d;rec(u,path.concat(u),es.concat(e),D)}}rec(v,[v],[],[0,0,0]);}all[L]=out}
const count=(a,f)=>a.reduce((s,x)=>(s[f(x)]=(s[f(x)]||0)+1,s),{});for(let L in all)console.log("degree",L,count(all[L],x=>x.q),all[L].length);
let p=[];for(let i=0;i<all[3].length;i++)for(let j=0;j<i;j++){let a=all[3][i],b=all[3][j];if(a.es.some(e=>b.es.includes(e)))throw Error("3 lines shared edge");p.push({q:a.q^b.q,common:a.path.some(v=>b.path.includes(v))})}
console.log("D6 two line pairs",count(p,x=>x.q+";"+(x.common?"shared":"disjoint")));
const Q=10n**24n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(24)).slice(0,24))},mul=(a,b)=>ce(a*b,Q),pow=(a,n)=>{let p=Q;while(n--)p=mul(p,a);return p},num=x=>Number(x)/Number(Q),root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let k=(h+l)/2n;if(k*k>=a*Q)h=k;else l=k}return h},min=(...x)=>x.reduce((a,b)=>a<b?a:b),sq=x=>mul(x,x);
let key=(a,b)=>Math.min(a,b)*27+Math.max(a,b),idx=new Map(E.map(([a,b],i)=>[key(a,b),i])),bm=e=>1n<<BigInt(e),mask=es=>es.reduce((m,e)=>m|bm(e),0n),cf=E.map((_,i)=>bm(i));
for(let v=0;v<27;v++)for(let a=0;a<3;a++)for(let b=a+1;b<3;b++){let x=xyz(v),y=x.slice(),z=x.slice(),w=x.slice();y[a]++;z[b]++;w[a]++;w[b]++;let u=id(...y),t=id(...z),q=id(...w),es=[[v,u],[u,q],[q,t],[t,v]].map(([r,s])=>idx.get(key(r,s))),m=mask(es);for(let e of es)cf[e]|=m}
let memo=new Map;function mis(m){if(!m)return 0;let z=memo.get(m);if(z!==undefined)return z;let e=m&-m,i=e.toString(2).length-1;z=Math.max(mis(m^e),1+mis(m&~cf[i]));memo.set(m,z);return z}
for(let l of [3,4,5,6,8])for(let a of all[l]){a.mask=mask(a.es);a.k=mis(a.mask);a.V=Q+3n*pow(P(".341953"),a.k);if(!a.q&&l===4)a.V-=4n*(P(".24019")**2n/Q);}
let att=Array.from({length:13},(_,k)=>pow(P(".658048"),k));
function cov(a,b){if(a.q!==b.q)return 0n;let x=a.mask&~b.mask,y=b.mask&~a.mask,z=x|y;return min(mul(a.V,b.V),sq(4n*att[mis(z)]),4n*mul(sq(att[mis(x)]),b.V),4n*mul(sq(att[mis(y)]),a.V))}
let perms=[[0,1,2],[0,2,1],[1,0,2],[1,2,0],[2,0,1],[2,1,0]],ts=[];for(let p of perms)for(let g=0;g<8;g++)for(let t=0;t<27;t++){let sh=xyz(t),f=v=>id(...p.map((a,j)=>sh[j]+((g>>j)&1?-1:1)*xyz(v)[a])),z=E.map(([u,v])=>idx.get(key(f(u),f(v))));ts.push(z)}
let seen=new Set,rep=[],lookup=new Map(all[6].map(x=>[x.mask,x]));for(let a of all[6]){if(seen.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!lookup.has(k))throw Error("orbit");seen.add(k)}rep.push({a,n:m.size})}
let self=[0n,0n,0n,0n],cross=[0n,0n,0n,0n];const pop=x=>{let n=0;while(x){x&=x-1;n++}return n}
for(let {a,n}of rep){let c=pop(a.q);self[c]+=BigInt(n)*all[6].reduce((s,b)=>s+cov(a,b),0n);cross[c]+=BigInt(n)*all[4].reduce((s,b)=>s+cov(a,b),0n)}
self=self.map((x,k)=>num(mul(pow(P(".2402"),12),x))/([1,3,3,1][k]));cross=cross.map((x,k)=>num(mul(pow(P(".2402"),10),x))/([1,3,3,1][k]));console.log(JSON.stringify({reps:rep.length,self,cross}));

const thin8=(a,i)=>{let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let U=xyz(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=xyz(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo)),proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},u=proj(id(...U)),v=proj(id(...V)),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))));
let charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let [v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
let X=mask(x),Y=mask(y),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),r=P(".2402"),delta=P(".0201"),M=P("2.682"),lp=[];
function pathrec(w,vs,es){if(w===v){lp.push({m:mask(es),l:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))pathrec(z,vs.concat(z),es.concat(e))}pathrec(u,[u],[]);
let r2d=P(".433128"),radj2d=P(".133746");
function output(A,B,charged){let z=A^B;if(!z)return mul(2n*Q,delta);let k=mis(z);if(!k)throw Error("nonempty k");let v=root(Q+3n*pow(radj2d,k));if(!charged)v+=mul(mul(2n*pow(r2d,k),delta),Q);return v}
function coeff(A,B){return A===B?Q:pow(r2d,mis(A^B))}
function cap(A,B){let t=A,k=0;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),val=2n*mul(M,root(diag))+2n*mul(op,delta);
for(let z of lp)if(charge(z.m)===charge(A))val+=mul(mul(pow(r,z.l),coeff(A,z.m)),output(B,z.m,a.q!==0));return val}
return {lo,caps:[cap(Y,X),cap(X,Y)],hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444"),d, X,Y}}
let N8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P8=all[8].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);
let Ch8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===3),PC8=all[8].filter(a=>a.q===3&&new Set(a.es.map(e=>E[e][2])).size===2);
for(let a of all[8])a.thin=[0,1,2].map(i=>thin8(a,i));console.log("N8 endpoint cap census",N8.length,Ch8.length);
let reps8=[],seen8=new Set,look8=new Map(all[8].map(a=>[a.mask,a]));for(let a of all[8]){if(seen8.has(a.mask))continue;let m=new Set(ts.map(z=>mask(a.es.map(e=>z[e]))));for(let k of m){if(!look8.has(k))throw Error("orbit8");seen8.add(k)}reps8.push({a,n:m.size})}
console.log("orbit8",reps8.length);for(let {a,n}of reps8)console.log(a.q,n,a.path,a.thin.map(x=>x&&[x.d,...x.caps.map(num)]));

const rr=P(".2402"),de=P(".0201"),M=P("2.682"),M2=P("7.191"),r2d=P(".433128"),H2=P(".011179"),H3=P(".000726"),r0=P(".038612"),rqD=P(".007868");
const half=Q/2n,fac23=ce(2n*Q,3n),facS=P("1.154701");
const vpair=(u,v)=>Math.min(u,v)*27+Math.max(u,v),keys=paths=>paths.map(p=>vpair(p.u,p.v)).sort((a,b)=>a-b).join(",");
function onceMask(paths){let once=0n,seen=0n;for(let p of paths){once=(once&~p.m)|(p.m&~seen);seen|=p.m}return once}
function ov(A,B){let z=onceMask(A.concat(B)),ans=pow(r2d,mis(z));if(keys(A)!==keys(B))ans=mul(half,ans);return ans}
function charge(m){let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let[u,v,i]=E[e];if(Math.abs(xyz(u)[i]-xyz(v)[i])===2)q^=1<<i}return q}
function tpaths(a,i){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i);if(te.length!==2)return null;
let proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},U=proj(E[te[0]].slice(0,2).find(v=>xyz(v)[i]===lo)),V=proj(E[te[1]].slice(0,2).find(v=>xyz(v)[i]===lo));
let x=mask(a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))))),y=mask(a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1])))));
return{lo,x:{u:U,v:V,m:x},y:{u:U,v:V,m:y}}}
let lowcache=new Map;function lowbasis(ext,i){let ky=i+":"+ext.join(",");if(lowcache.has(ky))return lowcache.get(ky);
let [a,b,c,d]=ext,groups=new Map;function path(u,v){let out=[];function rec(w,vs,es){if(w===v){out.push({u,v,m:mask(es),n:es.length});return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);return out}
for(let [u,v,w,x]of [[a,b,c,d],[a,c,b,d],[a,d,b,c]])for(let A of path(u,v))for(let B of path(w,x)){let D=A.n+B.n;if(D>4)continue;let z=A.m|B.m,h=A.m&B.m,gk=z.toString()+":"+h.toString(),p=groups.get(gk);if(!p){p={D,z,h,opts:[],q:charge(A.m^B.m)};groups.set(gk,p)}p.opts.push([A,B])}
let out=[];for(let p of groups.values()){let edges=[];for(let e=0;e<E.length;e++)if(p.z&bm(e))edges.push(e);let ds=Array.from({length:27},(_,i)=>i),find=v=>{while(ds[v]!==v)v=ds[v];return v},ok=true;for(let e of edges){let [a,b]=E[e],u=find(a),v=find(b);if(u===v){ok=false;break}ds[u]=v}if(!ok)throw Error("cycle low");let d=Array(27).fill(0);for(let e of edges){let[a,b]=E[e],m=p.h&bm(e)?2:1;d[a]+=m;d[b]+=m}for(let v of ext)d[v]++;
if(d.some(z=>z%2||z>4))continue;
if(p.h){let es=edges.filter(e=>p.h&bm(e));if(es.length!==1||p.D!==4)throw Error("unexpected shared low");let h=es[0],ds2=Array.from({length:27},(_,i)=>i),find2=v=>{while(ds2[v]!==v)v=ds2[v];return v};for(let e of edges)if(e!==h){let[a,b]=E[e],u=find2(a),v=find2(b);ds2[u]=v}let comp=new Map;for(let v of ext){let r=find2(v);if(!comp.has(r))comp.set(r,[]);comp.get(r).push(v)}if(comp.size!==2||[...comp.values()].some(g=>g.length!==2))throw Error("bridge ext");
let disc=[];for(let g of comp.values()){let [u,v]=g;function rec(w,seen,es){if(w===v){disc.push({u,v,m:mask(es)});return}for(let[z,e,j]of adj[w])if(e!==h&&(p.z&bm(e))&&!seen.includes(z))rec(z,seen.concat(z),es.concat(e))}rec(u,[u],[])}if(disc.length!==2)throw Error("bridge path");out.push({D:p.D,q:p.q,weight:Q,a:p.opts[0],disc})}
else {let rank=d.filter(z=>z===4).length;if(rank===0){if(p.opts.length!==1)throw Error("rank1 dup");out.push({D:p.D,q:p.q,weight:Q,a:p.opts[0]})}
else {if(rank!==1||p.opts.length!==3)throw Error("rank2");for(let a of p.opts)out.push({D:p.D,q:p.q,weight:fac23,a})}}
}
lowcache.set(ky,out);return out}
const tab=[
{e:[0,1,2,3],a:[.000056399881,.000154674643,.000151536155,.000033914631]},
{e:[0,1,3,4],a:[.000079655529,.000276597889,.000276597889,.000033644551]},
{e:[0,1,3,5],a:[.000161042835,.000056381234,.000033994381,.000145258454]},
{e:[0,1,3,8],a:[.000034294871,.000028955296,.000028955296,.000033272726]},
{e:[0,1,5,8],a:[.000042153642,.000153802827,.000153802827,.000019943592]}];
const maps=[];for(let a=0;a<3;a++)for(let b=0;b<3;b++)for(let flip=0;flip<4;flip++)for(let swap=0;swap<2;swap++){maps.push(v=>{let u=v%3,w=Math.floor(v/3);if(swap)[u,w]=[w,u];return ((a+((flip&1)?-u:u)+3)%3)+3*((b+((flip&2)?-w:w)+3)%3)})}
let tailcache=new Map;function tail4(ext,A,i){let axes=[0,1,2].filter(j=>j!==i),v2=v=>xyz(v)[axes[0]]+3*xyz(v)[axes[1]],ext2=ext.map(v2).sort((a,b)=>a-b),m=A[0].m^A[1].m,q=charge(m),key=i+":"+ext.join(",")+":"+q;if(tailcache.has(key))return tailcache.get(key);
for(let f of maps){let es=ext2.map(f).sort((a,b)=>a-b).join(","),t=tab.find(t=>t.e.join(",")===es);if(!t)continue;let qe=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let[u,v]=E[e],a=f(v2(u)),b=f(v2(v)),x=a%3,y=Math.floor(a/3),X=b%3,Y=Math.floor(b/3);if(Math.abs(x-X)===2)qe^=1;if(Math.abs(y-Y)===2)qe^=2}
let d=popn(m)%2?5:6; // tail table index D>=5 from prior; even class uses D>=6 automatically
let val=P(t.a[qe].toFixed(12)),o=mul(M,root(val)),energy=sq(root(mul(M2,pow(rr,d)))+mul(root(o),de));tailcache.set(key,energy);return energy}
throw Error("tail orbit")}
function popn(x){let n=0;while(x){x&=x-1n;n++}return n}
function mcoef(A,p){let c=ov(A,p.a);if(p.disc)c=mul(facS,c+mul(half,ov(A,p.disc)));return min(Q,c+de)}
function markAB(a,b,i){let x=tpaths(a,i),y=tpaths(b,i);if(!x||!y||x.lo!==y.lo)return null;let A=[x.x,y.x],B=[x.y,y.y],ext=[x.x.u,x.x.v,y.x.u,y.x.v].sort((a,b)=>a-b);if(new Set(ext).size!==4)return null;let q=charge(A[0].m^A[1].m);if(q!==charge(B[0].m^B[1].m))throw Error("product q mismatch");
let sum=0n;for(let p of lowbasis(ext,i))if(p.q===q){sum+=mul(mul(mul(p.weight,pow(rr,p.D)),mcoef(A,p)),mcoef(B,p))}
let tail=tail4(ext,A,i);let mu=4n*(sum+tail)+mul(P(".888"),H2);return mu}
function meanCap(a){if(a.q)return 0n;let best=2n*pow(P(".658048"),a.k);for(let i=0;i<3;i++){let x=tpaths(a,i);if(!x)continue;let A=x.x,B=x.y,d=xyz(A.u).reduce((s,z,j)=>s+(j!==i&&z!==xyz(A.v)[j]?1:0),0),par=popn(A.m)%2,eta=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),di=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),TD=d===1?(par?5:4):(par?5:4),sum=0n;
function rec(w,vs,es){if(w===A.v){let m=mask(es);if(charge(m)!==charge(A.m))return;let c=pow(r2d,mis(A.m^m)),f=pow(r2d,mis(B.m^m));sum+=mul(mul(pow(rr,es.length),min(Q,c+de)),min(Q,f+de));return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(A.u,[A.u],[]);
let et=mul(M,root(di)),tail=sq(root(mul(M2,pow(rr,TD)))+mul(root(et),de));best=min(best,2n*(sum+tail)+mul(2n*(d===1?P(".293"):P(".111")),H2))}
return best}
let cacheMean=new Map;function mc(a){if(!cacheMean.has(a.mask))cacheMean.set(a.mask,meanCap(a));return cacheMean.get(a.mask)}

function pathN(u,v,i,nmax){let out=[];function rec(w,vs,es){if(w===v){out.push({u,v,m:mask(es),n:es.length});return}if(es.length===nmax)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);return out}
let tripCache=new Map;function tripleLow(s,u,v,i){let ky=i+":"+s+","+u+","+v;if(tripCache.has(ky))return tripCache.get(ky);let out=[],seen=new Set;for(let A of pathN(s,u,i,2))for(let B of pathN(s,v,i,2)){let D=A.n+B.n;if(D>3)continue;let z=A.m|B.m,h=A.m&B.m,k=z+":"+h;if(seen.has(k))continue;seen.add(k);let ds=Array.from({length:27},(_,j)=>j),find=j=>{while(ds[j]!==j)j=ds[j];return j},deg=Array(27).fill(0),ok=true;for(let e=0;e<E.length;e++)if(z&bm(e)){let[a,b]=E[e],x=find(a),y=find(b);if(x===y){ok=false;break}ds[x]=y;let n=h&bm(e)?2:1;deg[a]+=n;deg[b]+=n}if(!ok)continue;deg[s]+=2;deg[u]++;deg[v]++;if(deg.some(x=>x%2||x>4))continue;out.push({a:[A,B],D,q:charge(A.m^B.m)})}tripCache.set(ky,out);return out}
function pairCoef(A,p){return pow(r2d,mis(onceMask(A.concat(p))))}
function oneSame(a,b,i){let x=tpaths(a,i),y=tpaths(b,i);if(!x||!y||x.lo!==y.lo)return null;let A=[x.x,y.x],B=[x.y,y.y],ext=[x.x.u,x.x.v,y.x.u,y.x.v],S=new Set(ext);if(S.size!==3)return null;let s=ext.find(v=>ext.filter(w=>w===v).length===2),uv=[...S].filter(v=>v!==s).sort((a,b)=>a-b),[u,v]=uv;
let q=charge(A[0].m^A[1].m);if(q!==charge(B[0].m^B[1].m))throw Error("one same q mismatch");let d=xyz(u).reduce((s,z,j)=>s+(j!==i&&z!==xyz(v)[j]?1:0),0),par=popn(A[0].m^A[1].m)%2,eta=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),di=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),TD=par?5:4,lo=0n;
for(let p of pathN(u,v,i,3))if(charge(p.m)===q)lo+=mul(mul(pow(rr,p.n),min(Q,pairCoef(A,[p])+de)),min(Q,pairCoef(B,[p])+de));
let et=mul(M,root(di)),tail0=sq(root(mul(M2,pow(rr,TD)))+mul(root(et),de));
let lo1=0n;for(let p of tripleLow(s,u,v,i))if(p.q===q){let ac=min(Q,mul(P("1.333333334"),pairCoef(A,p.a)+mul(P(".25"),pairCoef(A,p.a)))+de),bc=min(Q,mul(P("1.333333334"),pairCoef(B,p.a)+mul(P(".25"),pairCoef(B,p.a)))+de);lo1+=mul(mul(pow(rr,p.D),ac),bc)}
// both raw pair overlap and projected singlet pair overlap share same unique-edge mask; coefficient bounds same
let et1=mul(M,root(par?P(".000232819"):P(".000633992"))),tail1=sq(root(mul(M2,pow(rr,TD)))+mul(root(et1),de));
let Bop=(d===1?P(".293"):P(".111"))+3n*P(".169");return lo+tail0+3n*(lo1+tail1)+mul(Bop,H2)}
function markBoth(a,b,i){let m=markAB(a,b,i);if(m!==null)return m;return oneSame(a,b,i)}

let cycache=new Map;function cyclesAt(u,i){let ky=i+":"+u;if(cycache.has(ky))return cycache.get(ky);let out=[],seen=new Set;function rec(w,vs,es){if(es.length>=3&&w===u){let m=mask(es);if(!seen.has(m)){seen.add(m);out.push({m,n:es.length})}return}if(es.length===4)return;for(let[z,e,j]of adj[w])if(j!==i&&((z===u&&es.length>=2)||!vs.includes(z)))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);cycache.set(ky,out);return out}
let twoCache=new Map;function twoAdjLow(u,v,i){let ky=i+":"+u+","+v;if(twoCache.has(ky))return twoCache.get(ky);let out=[],seen=new Set;for(let a of cyclesAt(u,i)){let vertices=new Set;for(let e=0;e<E.length;e++)if(a.m&bm(e)){vertices.add(E[e][0]);vertices.add(E[e][1])}if(vertices.has(v)){out.push({type:1,m:a.m,n:a.n,D:a.n,q:charge(a.m)})}}
for(let a of pathN(u,v,i,2))out.push({type:0,m:a.m,n:a.n,D:2*a.n,q:0});twoCache.set(ky,out);return out}
function refScalar(A){let z=onceMask(A);if(!z)return {m:Q,v:0n};let k=mis(z),c=pow(r2d,k);return {m:min(Q,c+2n*de+sq(de)),v:min(Q,ce(root(Q+3n*pow(P(".133746"),k)),2n)+mul(c,de)+de)}}
function twoSame(a,b,i){let x=tpaths(a,i),y=tpaths(b,i);if(!x||!y||x.lo!==y.lo)return null;let A=[x.x,y.x],B=[x.y,y.y],ext=[x.x.u,x.x.v,y.x.u,y.x.v],S=new Set(ext);if(S.size!==2)return null;let [u,v]=[...S].sort((a,b)=>a-b),q=charge(A[0].m^A[1].m);if(q!==charge(B[0].m^B[1].m))throw Error("two same q mismatch");let d=xyz(u).reduce((s,z,j)=>s+(j!==i&&z!==xyz(v)[j]?1:0),0),par=popn(A[0].m^A[1].m)%2,TD=par?5:6;
let aa=refScalar(A),bb=refScalar(B),ss=q?mul(pop(q)===1?P(".027419"):P(".007868"),mul(ce(root(Q+3n*pow(P(".133746"),mis(onceMask(A)))),2n)+de,ce(root(Q+3n*pow(P(".133746"),mis(onceMask(B)))),2n)+de)):mul(aa.m,bb.m)+mul(r0,mul(aa.v,bb.v));
// single adjoint channels: if either side identical paths, mixed block zero.
let st=0n;if(A[0].m!==A[1].m&&B[0].m!==B[1].m){for(let s of [u,v]){let lo=0n;for(let p of cyclesAt(s,i))if(charge(p.m)===q){let c=min(Q,mul(P("2.309402"),pairCoef(A,[p]))+de),f=min(Q,mul(P("2.309402"),pairCoef(B,[p]))+de);lo+=mul(mul(pow(rr,p.n),c),f)}
let et=mul(M,root(par?P(".000095406"):P(".000021912"))),tail=sq(root(mul(M2,pow(rr,TD)))+mul(root(et),de));st+=lo+tail}}
let tt=0n;for(let p of twoAdjLow(u,v,i))if(p.q===q){let c,f,w;if(p.type===0){let paths=[{m:p.m},{m:p.m}];c=min(Q,pairCoef(A,paths)+de);f=min(Q,pairCoef(B,paths)+de);w=pow(P(".039226"),p.n)}else{c=min(Q,mul(P("2.694302"),pairCoef(A,[p]))+de);f=min(Q,mul(P("2.694302"),pairCoef(B,[p]))+de);w=pow(rr,p.D)}tt+=mul(mul(w,c),f)}
let e2=mul(M,root(par?P(".000262169"):P(".000050869"))),tail2=sq(root(mul(M2,pow(rr,TD)))+mul(root(e2),de));
let Bop=P("1.95");return ss+st+3n*(tt+tail2)+mul(Bop,H2)}
function markAll(a,b,i){let m=markBoth(a,b,i);if(m!==null)return m;return twoSame(a,b,i)}

const F4=P("2.562"),B4=P("1.118"),V4=P(".995"),F6=P("2.165"),B6=root(mul(Q+H3,P("3.507071086"))),V6=root(mul(Q+H3,P("1.048064"))),radj2d=P(".133746"),r=r0;
function thin(a,i){let cs=new Set(a.path.map(v=>xyz(v)[i]));if(cs.size!==2)return null;let lo=[...cs].find(x=>!cs.has((x+2)%3)),hi=(lo+1)%3,te=a.es.filter(e=>E[e][2]===i),x=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===lo),y=a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===hi);if(te.length!==2)return null;let uu=te.map(e=>E[e].slice(0,2).find(v=>xyz(v)[i]===lo)),U=xyz(uu[0]),V=xyz(uu[1]),d=U.reduce((s,z,j)=>s+(j===i?0:Number(z!==V[j])),0),base=es=>es.map(e=>{let p=xyz(E[e][0]);p[i]=0;return id(...p)+","+E[e][2]}).sort().join(";"),same=base(x)===base(y);let caps=[0n,0n];
if(d===1){if(x.length===2&&y.length===2&&same)caps=[P(".126"),P(".126")];else if(x.length===1&&y.length===3)caps=[P(".079"),P(".301")];else if(x.length===3&&y.length===1)caps=[P(".301"),P(".079")];else throw Error("adj geometry")}
else{if(x.length!==2||y.length!==2)throw Error("diag geom");caps=[P(same?".097":".138"),P(same?".097":".138")]}
return {lo,caps,hs:P(d===1?".716":".400"),norm:P(d===1?"1.172":".444")}}

function longData(a,i){let bonds=[0,1,2].filter(p=>a.es.filter(e=>E[e][2]===i&&xyz(E[e][0])[i]===p).length===2);if(bonds.length!==2)return null;let blank=[0,1,2].find(p=>!bonds.includes(p)),bot=(blank+1)%3,top=blank;let proj=v=>{let p=xyz(v);p[i]=0;return id(...p)},charge=m=>{let q=0;for(let e=0;e<E.length;e++)if(m&bm(e)){let[v,w,j]=E[e];if(Math.abs(xyz(v)[j]-xyz(w)[j])===2)q^=1<<j}return q};
function end(p,bond){let uv=a.es.filter(e=>E[e][2]===i&&xyz(E[e][0])[i]===bond).map(e=>proj(E[e][0])),[u,v]=uv,A=mask(a.es.filter(e=>E[e][2]!==i&&xyz(E[e][0])[i]===p).map(e=>idx.get(key(proj(E[e][0]),proj(E[e][1]))))),d=xyz(u).reduce((s,z,j)=>s+(j!==i&&z!==xyz(v)[j]?1:0),0),k=0,t=A;while(t){t&=t-1n;k++}let par=k%2,diag=d===1?(par?P(".00008316"):P(".00048499")):(par?P(".000069513"):P(".000201209")),op=d===1?(par?P(".293"):P(".117")):(par?P(".065"):P(".111")),opAll=d===1?P(".293"):P(".111"),hsAll=d===1?P(".327"):P(".188"),tail=mul(M,root(diag)),lo=0n,alpha=0n,zout=0n;
function rec(w,vs,es){if(w===v){let m=mask(es);if(charge(m)!==charge(A))return;let z=A^m,weight=pow(rr,es.length),k=mis(z),coef=z?pow(r2d,k):Q,out=z?root(Q+3n*pow(radj2d,k))+mul(2n*coef,de):2n*de;lo+=weight;alpha+=mul(weight,coef);zout+=mul(weight,out);return}if(es.length===3)return;for(let[z,e,j]of adj[w])if(j!==i&&!vs.includes(z))rec(z,vs.concat(z),es.concat(e))}rec(u,[u],[]);
return {op,opAll,hsAll,tail,lo,alpha,zout,err:tail+mul(op,de)}}
let x=end(bot,bot),y=end(top,(top+2)%3);return{x,y,bot,top,mid:(bot+1)%3}}
function longBounds(a,i){let z=longData(a,i);if(!z)return null;let {x,y,bot,top,mid}=z,bHS=2n*min(mul(x.hsAll,y.opAll),mul(y.hsAll,x.opAll)),bop=2n*mul(x.opAll,y.opAll),mean=bop+mul(root(H2),bHS),thermal=mul(F4,mul(root(H2),bHS)+mul(H3,mean));
let nX=mul(x.zout,y.alpha)+2n*mul(x.tail,y.op)+2n*mul(x.lo,y.err),nY=mul(y.zout,x.alpha)+2n*mul(y.tail,x.op)+2n*mul(y.lo,x.err);
let eMid=2n*mul(F4,min(mul(x.err,y.op)+mul(x.alpha,y.err),mul(y.err,x.op)+mul(y.alpha,x.err)));let middle=mul(P("2.17"),mul(x.alpha,y.alpha))+3n*eMid;
let caps={};caps[bot]=sq(mul(B4,nX)+3n*thermal);caps[top]=sq(mul(B4,nY)+3n*thermal);caps[mid]=sq(middle+3n*thermal);return caps}
function longBounds6(a,i){let z=longData(a,i);if(!z)return null;let {x,y,bot,top,mid}=z,bHS=2n*min(mul(x.hsAll,y.opAll),mul(y.hsAll,x.opAll)),bop=2n*mul(x.opAll,y.opAll),mean=bop+mul(root(H2),bHS),thermal=mul(F6,mul(root(H2),bHS)+mul(H3,mean));
let nX=mul(x.zout,y.alpha)+2n*mul(x.tail,y.op)+2n*mul(x.lo,y.err),nY=mul(y.zout,x.alpha)+2n*mul(y.tail,x.op)+2n*mul(y.lo,x.err);
let eMid=2n*mul(F6,min(mul(x.err,y.op)+mul(x.alpha,y.err),mul(y.err,x.op)+mul(y.alpha,x.err)));let middle=mul(P("3.457"),mul(x.alpha,y.alpha))+mul(root(18n*Q),eMid);
let caps={};caps[bot]=sq(mul(B6,nX)+mul(root(18n*Q),thermal));caps[top]=sq(mul(B6,nY)+mul(root(18n*Q),thermal));caps[mid]=sq(middle+mul(root(18n*Q),thermal));return caps}
function nrm(a){let S=new Set(a.es.map(e=>E[e][2]));return [0,1,2].find(i=>!S.has(i))}

let N6=all[6].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===3),P6=all[6].filter(a=>!a.q&&new Set(a.es.map(e=>E[e][2])).size===2);for(let b of all[6])if(!b.q)b.thin=[0,1,2].map(i=>thin(b,i));for(let b of all[4])b.thin=[0,1,2].map(i=>{let z=thin8(b,i);if(z)z.caps=[P(".077"),P(".077")];return z});
for(let {a,n}of reps8)if(!a.q){let m=mc(a);for(let z of ts)cacheMean.set(mask(a.es.map(e=>z[e])),m)}
function pairBound(a,b){let best=cov(a,b);for(let i=0;i<3;i++){let x=a.thin[i],y=b.thin[i];if(!x||!y)continue;let d=(y.lo-x.lo+3)%3;if(!d){let m=markAll(a,b,i);if(m!==null)best=min(best,sq(m+mul(mc(a),mc(b))));continue}
let z=d===1?mul(x.caps[1],y.caps[0])+mul(r0,mul(x.caps[0],y.caps[1])):mul(x.caps[0],y.caps[1])+mul(r0,mul(x.caps[1],y.caps[0]));z+=mul(r0,mul(x.hs,y.hs))+mul(mul(x.norm,y.norm),sq(H2));best=min(best,sq(z))}return best}
function spatialGroup(a,list,degree){let row=0n,v=degree===4?V4:V6,f=degree===4?F4:F6,B=degree===4?B4:B6;for(let i=0;i<3;i++){let x=a.thin[i];if(!x)continue;for(let p=0;p<3;p++){let g=list.filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p),d=(p-x.lo+3)%3,t=mul(mul(f,x.hs),mul(r0,root(H2)))+mul(mul(f,x.norm),mul(H2,H3))+(d===2?0n:mul(sq(r0),mul(v,x.caps[1-d]))),bound=d===2?BigInt(g.length)*sq(mul(mul(r0,v),x.caps[0]+x.caps[1])+t):sq(mul(B,x.caps[d])+mul(root(BigInt(g.length)*Q),t));row+=min(bound,g.reduce((s,b)=>s+cov(a,b),0n))}}return row}
let C4=0n,C4sp=0n,C46old=0n,C6N=0n,C6P=0n,C6Psp=0n;for(let {a,n}of reps8)if(N8.includes(a)){let s4=spatialGroup(a,all[4],4),s6=spatialGroup(a,P6,6),i=[0,1,2].find(i=>!a.thin[i]),caps=longBounds(a,i),caps6=longBounds6(a,i),l4=0n,l6=0n,n6=0n;for(let p=0;p<3;p++){let g=all[4].filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p),t=g.reduce((s,b)=>s+pairBound(a,b),0n);l4+=caps?min(caps[p],t):t;let g6=P6.filter(b=>nrm(b)===i&&xyz(b.path[0])[i]===p);let t6=g6.reduce((s,b)=>s+pairBound(a,b),0n);l6+=caps6?min(t6,caps6[p]):t6}
for(let b of N6)n6+=pairBound(a,b);C4+=BigInt(n)*(s4+l4);C4sp+=BigInt(n)*s4;C6N+=BigInt(n)*n6;C6P+=BigInt(n)*(s6+l6);C6Psp+=BigInt(n)*s6;console.log("mixed8 row",n,num(s4),num(l4),num(n6),num(s6),num(l6))}
console.log("C4N8",num(mul(pow(rr,12),C4)),num(mul(pow(rr,12),C4sp)),"C6N8 N,P",num(mul(pow(rr,14),C6N)),num(mul(pow(rr,14),C6P)),num(mul(pow(rr,14),C6Psp)));

```
