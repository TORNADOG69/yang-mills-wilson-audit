# Actual odd-three D8 double-charge 3+5 spatial/ thin cross and thin-to-D6

Dec 25, 2026. Author exact BigInt and geometry PASS, independent audit pending. Inputs inherited from previous spatial D8 double and neutral 3+5 four-external profile caps. Full thin self not included.

Fix unordered double center charge {x,y}, W straight winding x, D5 winding y. Thin detour along x occurs on one of three positive x intervals t→t+1; along y at fixed z, choose starting y and upper row segment length1 or2. Exactly 3*3*3*2=54 D5 thin loops. External pair temporal sites u=(y,z),v=(y+k,z) distinct. W anchor w different from both excludes shared x edge, seven choices. Five D5 vertices includes unique third y on row z; W at this third site intersects exactly one vertex, otherwise none. Thus 378 scalar +54 imaginary modes per chosen W-axis group. All double-charge means vanish.

Thin loop in x-time has two temporal fundamentals (opposite orientations, pseudoreal SU2 unitary equivalence), on one interval; before/after spatial path injection/contraction. Matrix D(P) of each path has pointwise Frobenius norm √2, so daughter tensor injection on vacuum extra indices norm√2 (and adjoint contraction), with total two-map factor2. In shared-vertex imaginary mode, trace identity F1=(2/√3)(χ(WD5)−χ(W)χ(D5)/2) (sign convention immaterial), implemented by swap of two fundamental factors at common vertex using local covariant path transports, since tr((W⊗D5)Swap)=tr(WD5). Combined insertion (2/√3)(Swap−I/2) norm√3 (swap eigenvalues ±1). At thin shared vertex inside spatial arc, split path at vertex, insert swap on W and one daughter spin, transport unitaries on daughter factors. Norm of the injection map multiplied by at most √3. Thus thin mode total insertion norm≤2 (scalar) or 2√3 (imaginary). No arbitrary sup4 reduction; this accounts correctly for pair creation.

Spatial subset as prior: scalar bounded spatial D5 multiplication norm≤2, imaginary bounded insertion norm≤2/√3. For pair spatial F, thin H, external W fundamentals at every interval, with extra pair u,v on thin interval. Four-profile cap g4 from exact 13-type census, pair g_d (including equal site spin0⊕1) on other two. Generic raw expectation bound M_F M_H g_d² g4/Zlo. If same W anchor and thin scalar, fuse W globally: for spatial scalar singlet contributes actual D5_s×D5_t correlation (view along y-winding time; both monotone profiles); adjoint contribution uses single external adjoint on two intervals and adjoint plus two fundamentals on marked interval, norm factor4 from spatial mark2 times thin injection product2. If spatial imaginary and thin scalar same W, exact antisymmetric SO3 identity removes singlet: only adjoint term with factor (2/√3)*2. Other mode combinations use generic four-profile bound. 

Intersect all entry caps with actual one-mode variance Cauchy. W links collinear, pairwise plaquette-independent, no D5 shared edges: conditioning exterior W, spin-one multiplier per W link≤r2(4)<.342. Thus E[χW²|exterior]≤1+3r2³. D5 has at least two collinear links on repeated row, conditionally independent; EχD5²≤1+3r2², E|ImD5|²≤.75(1+r2²) via lower Eχ²≥1−3r2². For imaginary dot product (I=(4/√3)ImW·ImD5), conditional quadratic in W along fixed imaginary direction is unit-quaternion coordinate trace-square, bounded by |ImD5|²(1+3r2³)/4 using χ1²=1+χ2 after unitary quaternion rotation. Hence V_scalar=(1+3r2³)(1+3r2²)<1.513006, V_imag=(1+3r2³)(1+r2²)<1.251006. Same or looser caps cover straight D3 target loops.

Exact sum squares all spatial 756 × thin432 entries per W axis, weight r1^16, C_ST_one<.000001150394. One-way full D6 double winding pair (W3_x × W3_y spatial as in prior note) × D8 thin uses identical st formula, weight r1^14, over two W-axis groups in each of three charge sectors gives C<.000018056050. D6 simple mixed winding loops represented by 126 x-temporal profiles per double charge (as prior), target one external fundamental varying site q_i; combined with F_thin W at w and thin u,v extra on marked interval. Use pair g_{dist(w,q_i)} on two intervals and exact four-profile g4(w,q_i,u,v) marked interval, times thin injection coefficient 2 or 2√3; no other bounded factor. Exact C across six W axis groups <.000016188559. No full thin self or full finite seed.

Standalone exact JS:
```js
const transforms=[]; for(let dx=0;dx<3;dx++)for(let dy=0;dy<3;dy++)for(let sw=0;sw<2;sw++)for(let sx of [-1,1])for(let sy of [-1,1]){transforms.push(Array.from({length:9},(_,i)=>{let x=i%3,y=Math.floor(i/3);if(sw)[x,y]=[y,x];return (3+sx*x+dx)%3+3*((3+sy*y+dy)%3)}))}
function canon(ext){return transforms.map(T=>{let a=Array(9).fill(0);for(let i=0;i<9;i++)a[T[i]]=ext[i];return a.join("")}).sort()[0]}
let reps=new Map(),mol=new Map();const fuse=[[[0,1]],[[1,1]],[[0,1],[2,1]],[[1,2],[3,1]],[[0,2],[2,3],[4,1]]];
for(let a=0;a<9;a++)for(let b=a;b<9;b++)for(let c=b;c<9;c++)for(let d=c;d<9;d++){let M=Array(9).fill(0);[a,b,c,d].forEach(i=>M[i]++);let key=canon(M);if(mol.has(key))continue;let ext=Array(9).fill(0),R=[];function rec(i,m){if(i===9){let s=canon(ext);reps.set(s,ext.slice());R.push([s,m]);return;}for(let [n,k]of fuse[M[i]]){ext[i]=n;rec(i+1,m*k)}}rec(0,1);mol.set(key,R)}
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(36)).slice(0,36))},mul=(a,b)=>ce(a*b,Q),flmul=(a,b)=>a*b/Q,p=(a,n,f=mul)=>{let v=Q;while(n--)v=f(v,a);return v},div=(a,b)=>ce(a*Q,b),A=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m}return h};
function root3(x){let a=0n,b=Q,q=x*Q*Q;while(b*b*b<q)b*=2n;while(b-a>1n){let m=(a+b)/2n;if(m**3n>=q)b=m;else a=m}return b}
const L=Q+36n*p(P(".24019"),6,flmul),Z=p(L,3,flmul),r=P(".2402"),adjHS=[".039795101399",".083212993477",".083212993477",".008562760364"].map(P);
const Aadj=adjHS.reduce((s,x)=>s+p(x,3),0n),neutral3=p(Q+P(".016061497274"),3)+mul(P(".001490844824"),P(".016061497274"))+2n*mul(P(".004812773381"),P(".027418381829"))+mul(P(".000061894880"),P(".007867329879"));
let ga=root3(neutral3+Aadj),g=[ga,P(".300378360200"),P(".114794280310")],distance=(a,b)=> +(a%3!==b%3)+ +(Math.floor(a/3)!==Math.floor(b/3)),pro=a=>a.reduce(mul,Q);
let aover=div(Aadj,Z),ax=root3(aover),ifac=root(div(4n*Q,3n*Q)),ifac2=div(4n*Q,3n*Q),sameI=mul(ifac2,P(".781")+aover),difI=mul(ifac2,ax+p(ax,2)+p(ax,3));
let refLower=Q-3n*p(P(".133746"),2)-8n*P(".008162")-4n*P(".000289");A(refLower>P(".876"),'imag variance .781 guard');

let caps=Object.fromEntries(Object.entries({"000000022":113687436998,"000000112":387797534565,"000001012":386849297181,"000001021":126312284700,"000001120":134586998871,"000002020":29188969594,"000002110":54792576442,"001010200":48286109027,"000001111":184989986559,"000011011":183737231994,"000011101":132258357893,"001010101":81387885909,"001001110":95748766741}).map(([k,v])=>[k,BigInt(v)*10n**24n]));caps["000000000"]=root3(neutral3);caps["000000002"]=root3(Aadj);caps["000000011"]=g[1];caps["000001010"]=g[2];
let four=new Map();for(let [k,v]of mol)if(v.every(([key])=>caps[key]!==undefined))four.set(k,root3(v.reduce((s,[key,m])=>s+BigInt(m)*p(caps[key],3),0n)));
let capcache=new Map(),trcache=new Map();
function c4(a,b,c,d){let k=[a,b,c,d].sort((x,y)=>x-y).join("");if(capcache.has(k))return capcache.get(k);let ext=Array(9).fill(0);[a,b,c,d].forEach(x=>ext[x]++);let z=four.get(canon(ext));A(z!==undefined,'four cap');capcache.set(k,z);return z}
function triple(w,a,b){let k=[w,Math.min(a,b),Math.max(a,b)].join("");if(trcache.has(k))return trcache.get(k);A(w!==a&&w!==b,'adj site distinct');let ext=Array(9).fill(0);ext[w]=2;let z;if(a===b){ext[a]=2;z=root3(Aadj+p(caps[canon(ext)],3))}else{ext[a]=ext[b]=1;z=caps[canon(ext)]}A(z!==undefined,'triple cap');trcache.set(k,z);return z}
const adj=root3(Aadj),gam=root(3n*Q),Vsc=mul(Q+3n*p(P(".342"),3),Q+3n*p(P(".342"),2)),Vim=mul(Q+3n*p(P(".342"),3),Q+p(P(".342"),2));
function modeV(a){return a.im?Vim:Vsc}
let D5=[];for(let t=0;t<3;t++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b)for(let k=0;k<3;k++){let z=[a,a,a];z[k]=b;let prof=z.map(x=>t+3*x);let vertices=[];for(let y=0;y<3;y++)for(let j of new Set([z[y],z[(y+2)%3]]))vertices.push(y+3*j);D5.push({t,z,prof,vertices})}
let D3=[];for(let t=0;t<3;t++)for(let z=0;z<3;z++)D3.push({t,z:[z,z,z],prof:[t+3*z,t+3*z,t+3*z],vertices:[0+3*z,1+3*z,2+3*z]});
function spatial(D){let F=[];for(let d of D)for(let w=0;w<9;w++){F.push({w,d,im:false});if(d.vertices.includes(w))F.push({w,d,im:true})}return F}
let F=spatial(D5),H=spatial(D3);
let DT=[];for(let t=0;t<3;t++)for(let z=0;z<3;z++)for(let y=0;y<3;y++)for(let k of [1,2]){let x=[t,t,t];for(let j=0;j<k;j++)x[(y+j)%3]=(t+1)%3;let u=y+3*z,v=(y+k)%3+3*z,other=([0,1,2].find(j=>j!==y&&j!==(y+k)%3))+3*z;DT.push({t,z,x,prof:x.map(a=>a+3*z),u,v,other})}A(DT.length===54,'thin loops');
let T=[];for(let d of DT)for(let w=0;w<9;w++)if(w!==d.u&&w!==d.v){T.push({w,d,im:false});if(w===d.other)T.push({w,d,im:true})}A(T.length===432&&T.filter(a=>a.im).length===54,'thin modes');
function pairD(a,b){if(a===b)return Q+aover;return div(pro(a.prof.map((x,i)=>g[distance(x,b.prof[i])])),Z)}
function st(a,b){let fa=a.im?ifac:2n*Q,fb=2n*(b.im?gam:Q),d=g[distance(a.w,b.w)],g4=c4(a.w,b.w,b.d.u,b.d.v);
let val=div(mul(mul(fa,fb),mul(p(d,2),g4)),Z);
if(a.w===b.w&&!b.im){let adjPart=div(mul(mul(fa,2n*Q),mul(p(adj,2),triple(a.w,b.d.u,b.d.v))),Z);if(a.im)val=min(val,adjPart);else val=min(val,pairD(a.d,b.d)+adjPart)}
return min(val,root(mul(modeV(a),modeV(b))))}
let Cst=0n,parts={};for(let a of F)for(let b of T){let v=st(a,b),sq=p(v,2);Cst+=sq;let k=(a.im?'I':'S')+(b.im?'I':'S');parts[k]=(parts[k]||0n)+sq;}
let Cpair=0n;for(let a of H)for(let b of T)Cpair+=p(st(a,b),2);
let loops=[];for(let x=0;x<3;x++)for(let z=0;z<3;z++)for(let s of [-1,1])for(let a=0;a<3;a++)for(let b=0;b<3;b++){let c=3-a-b;if(c<0||c>2)continue;loops.push([x,(x+s*a+6)%3,(x+s*(a+b)+6)%3].map(y=>y+3*z))}
let Cs=0n;for(let a of T)for(let H of loops){let z=H.map((w,i)=>i===a.d.t?c4(a.w,w,a.d.u,a.d.v):g[distance(a.w,w)]),cap=div(mul(2n*(a.im?gam:Q),pro(z)),Z);Cs+=p(cap,2)}
console.log(JSON.stringify({CstOne:String(mul(p(r,16),Cst)),parts:Object.fromEntries(Object.entries(parts).map(([k,v])=>[k,String(v)])),CpairThin:String(6n*mul(p(r,14),Cpair)),CsimThin:String(6n*mul(p(r,14),Cs)),Vsc:String(Vsc),Vim:String(Vim)}));
```
