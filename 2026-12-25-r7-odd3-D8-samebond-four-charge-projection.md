# Actual same-bond four-distinct-endpoint D8 nonplanar self improvement
Author conditional analytic+directed exact arithmetic; independent review requested. Uses audited four-open parity fixed-forest tail, corrected r1(2)<.433128, prior D8 nonplanar corrected caps. No full D8 or seed.

A,B thin simple loops same temporal bond with four distinct crossing endpoints: product mark operator C_AB=4 V_top* R_four V_bottom, where V on each slice inserts product normalized spin-half path pairing tensors, each path tensor pointwise norm1; two distinct temporal traces each give factor2. Four-charge cover normalized transfer in endpoint covariant space is positive PSD. Two path-pair tensors at slice A=[α1,α2] and B=[β1,β2]. Their seam charge parity matches when loops have equal global charge. Relative overlap of product pairing tensors is product of two normalized SU2 traces if pairing same; if different, contraction forms one alternating loop and scalar factor1/2 times normalized trace (normalized singlet contraction). Signs irrelevant for absolute bounds. Any edge used exactly once among four paths can be integrated conditionally under normalized 2D Wilson reference, selecting private mask no plaquette conflict. Fundamental coefficient≤.433128 per edge; hence reference coefficient abs ≤.433128^k times factor1 or1/2. Actual vacuum coefficient differs ≤δ=.0201 by isometry and ||ψ−u||.

Low total highest-weight D<=4 census in each four distinct endpoint sector all acyclic. Enumerate pair of simple connector paths (3 pairings) with length sum≤4, dedup edge label mask (n=1 union, n=2 intersection), all vertex parity/rank checked. For rank1 fundamental forest, unique product pairing tensor. For rank2 fundamental forest, three distinct pairings give normalized invariant tensors with pairwise overlap magnitude1/2 under gauge-fixed tree; their positive frame sum has eigenvalues 3/2 each (trace3 and HS²4.5), so exact projection=(2/3) sum. If n2 bridge (D4 only, unique edge used twice) cross path-pair state has singlet component ±1/2 times disconnected pairing tensor along forest after removing bridge. Normalized spin1 state=(2/√3)(cross−±.5 disconnected), bound overlap by 1.154701(cross_abs+.5 disc_abs). All low coefficient weight rank sums match exactly prior 5-orbit charge-resolved D2-D4 forest counts; explicit validation in checker can compare. Multiply each low basis coefficient (actual abs≤min(1, reference_abs+δ)) top*bottom by kinetic r1^D and weight1 or ceil(2/3). 

Tail next D>=5 odd seam parity or D>=6 even (odd torus parity equals open seam parity plus fixed endpoint parity). For any V u, R_tail quadratic energy≤7.191 r1^D because raw kinetic K_tail op≤r1^D, weighted multiplication √M V u has L² norm²≤||M||₂²/z_s≤7.191, λ0≥1. Then actual Vψ energy square-root≤sqrt(7.191*r1^D)+δ sqrt(η_tail), where η_tail≤2.682 sqrt(charge-specific evaluation diagonal) by established symmetric density HS argument. Product tail matrix element ≤this square by PSD Cauchy-Schwarz. Charge-specific diagonal made available by exact parity high-tail table; map actual endpoint set to canonical orbit via dihedral translation, then compute seam q of transformed parity mask, no guessing offset. Full R_four operator ≤.222 (max four-charge squared eval diagonal <.0068482 including D2 and charge-specific D>=3; 2.682√ <.222). Trace with two blank R gives vacuum μ_AB≤4(low+tail) plus all-Q≤.888*h2. Divide by trace≥1. 
Neutral covariance additionally subtract finite means: |cov|≤|μ_AB|+|μ_A μ_B|. Individual μ cap obtained by ordinary two-endpoint path low projection D1-D3, using same private coefficient and δ, tail quadratic energy 7.191*r1^D plus δ sqrtη_tail; thermal 2η_open_max h2, min local 2*.658048^MIS. Ground-state individual mean not assumed positive. All charged marks means zero. 
For each ordered pair of N8 same charge: baseline local mask and distinct-bond temporal caps retained; same-bond four-distinct candidate min if applicable; repeated endpoints ignored by this new mechanism. Exact cubic orbit row sums, all directed fixed precision, weighted r1^16. 
Corrected baseline E_N8=.00016587093067666934, E_ch8 all3=.0003097622629249986. New E_N8=.00008252759523473932, E_ch8 all3=.00016925094407712094. Improvement on 4,520,610 /10,351,800 ordered pairs respectively. No full D8 covariance; planar/reducible and cross lower terms remain. 
Exact replay follows. 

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

for(let {a,n}of reps8)if(!a.q){let m=mc(a);for(let z of ts)cacheMean.set(mask(a.es.map(e=>z[e])),m)}
let E8N=0n,E8ch=0n,CHcount=0,Ncount=0,oldN=0n,oldC=0n,CHbase=0n,Nbase=0n;
for(let {a,n}of reps8)if(a.thin.some(Boolean)){let row=0n,prior=0n,imp=0;let arr=a.q?all[8].filter(b=>b.q===a.q&&b.thin.some(Boolean)):N8;
for(let b of arr){let best=cov(a,b),other=best;for(let i=0;i<3;i++){let x=a.thin[i],y=b.thin[i];if(!x||!y)continue;let d=(y.lo-x.lo+3)%3;if(!d){let m=markAB(a,b,i);if(m!==null){let cap=sq(m+mul(mc(a),mc(b)));other=min(other,cap)}continue}
let r=a.q?rqD:r0,z=d===1?mul(x.caps[1],y.caps[0])+mul(r,mul(x.caps[0],y.caps[1])):mul(x.caps[0],y.caps[1])+mul(r,mul(x.caps[1],y.caps[0]));z+=mul(r0,mul(x.hs,y.hs));if(!a.q)z+=mul(mul(x.norm,y.norm),sq(H2));best=min(best,sq(z));other=min(other,sq(z))}
prior+=best;row+=other;if(other<best)imp++}
if(a.q){E8ch+=BigInt(n)*row;CHbase+=BigInt(n)*prior;CHcount+=n*imp}else{E8N+=BigInt(n)*row;Nbase+=BigInt(n)*prior;Ncount+=n*imp}console.log("samebond row",a.q,n,num(row),num(prior),imp)}
console.log("samebond E_N,E_ch",num(mul(pow(rr,16),E8N)),num(mul(pow(rr,16),E8ch)),"baseline",num(mul(pow(rr,16),Nbase)),num(mul(pow(rr,16),CHbase)),"improved pair counts",Ncount,CHcount)

for(let t of tab){let ext=t.e,bs=lowbasis(ext,2),out=Array.from({length:4},()=>Array(5).fill(0n));for(let p of bs)out[p.q][p.D]+=p.weight;console.log("low rank check",ext,out.map(r=>r.map(num)))}
```
