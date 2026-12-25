# Actual odd-three D8 double-charge 3+5 spatial-detour subset

Dec 25, 2026. Author exact BigInt assembly and geometry PASS; independent audit pending. Inputs inherited from earlier reviewed external pair transfer, neutral ground perturbation δ=.008162, thermal h3=.000289, single adjoint external HS caps. Thin D5 detours crossing winding time not included.

Fix unordered double center charge {x,y}, choose W3 winding x as transfer time. D5 winding y with transverse detour in third direction z stays wholly on one x-slice t. There are 18 such profiles per slice (a,a,b along y-time: a,b distinct z sites, choice of b position) and 54 total. Each has five distinct vertices (one at each y interval site and both endpoints at two transverse step slices). W3 x anchor can be any of nine yz sites, no shared edges; shared vertex iff anchor is among D5's five listed vertices, automatically exactly one. Thus 486 scalar WχD5 products; 270 extra shared-vertex imaginary modes I=(4/√3) ImW·ImD5, each Haar-normalized, all degree8 pure fundamental weight r1^8. 756 modes per chosen W axis, two choices per unordered double charge, three mutually orthogonal double charges. Means identically zero by center symmetry.

Both D5 marks are spatial relative to x-time. For different W anchors a,b, covariance is ordinary external two fundamental Gauss trace with bounded local insertions. For scalar χD5 norm≤2; imaginary mode I=−(2/√3)tr(W J_D5), pure imaginary quaternion matrix norm≤1, hence factor≤2/√3. Distinct-anchor entry cap product of these factors times g_d³/Zlo (d=1,2, g1=.300378360200,g2=.114794280310). Different slices insertion paths are still bounded maps; Schatten Hölder valid without arbitrary trace positivity.

For equal W anchor use exact spin decomposition:
- scalar-scalar χW²=1+χ2(W). Singlet correlation actual raw D5×D5 measured in y-winding profile (x-fixed,z-varying); each of three y-time intervals carries two external fundamental profiles, overlap allowed local fusion spin0⊕1. Use g0=(neutral upper cube+adj upper cube)^(1/3), g_d for distinct sites. Diagonal i=j sharpen to 1+A/Z because χD5²=1+χ2(D5), with adjoint path transport unitary; otherwise generic product g-profile/Z. Adjoint correction bounded by 4A/Z, A=sum single adjoint HS³. 
- scalar-imag χW I = −(2/√3)tr(J_p Ad W) by antisymmetric SO3 identity already audited D7. Multiply another bounded scalar trace; entry ≤(4/√3)A/Z.
- imag-imag same slice tensor W⊗W, insert J_p⊗J_q, singlet matrix element p·q. In 2D reference D5 contains at least two distinct collinear links on repeated transverse row; they share no plaquette, so conditional product spin-one expectation ≤3r2(2)², r2(2)<.133746. Thus E_ref χD5²≥1−3(.133746)². After actual ground shift ≤8δ and finite thermal correction≤4h3, E_actual χD5²>.876, giving E|ImD5|²<.781. Same holds D3 straight (three private collinear links, or choose any two). Singlet bound .781 by Cauchy, plus adjoint A/Z. Entry ≤(4/3)(.781+A/Z).
- imag-imag different slices as D7: each pure imaginary insertion has singlet→singlet block exactly zero. Pure triplet and two mixed spin paths, Schatten yielding bound (4/3)(x+x²+x³) with x=(A/Zlo)^(1/3), actual singlet trace Z cancels. No mean centering approximation.

Exact per-entry upper assembled over 756² ordered entries per W-axis group. Same unordered double charge two groups combined by PSD group triangle E≤4 E_one, op≤2 max row bound; charge orthogonality gives E across 3 doubles ≤12 E_one. Exact weighted E_all<.000007978179, η per double<.000784069542. These are for spatial subset only, not thin groups.

## Cross with D6 double charge

Neutral no cross. D6 double winding-pair consists W3_x×W3_y at one shared vertex or disjoint, same scalar/imag basis, fixed D3_y spatial loop in x-time. Each unordered double charge 81 scalar and 27 imaginary (108 modes). Cross with spatial D8 using exactly formulas above, singlet actual D5×D3 pair profile, shared W spin split; factor kinetic r1^14. Sum both D8 W-axis groups and all three charges gives one-way C_pair<.000007908092.

D6 simple mixed winding loops length6 must have three positive x moves and three equal-sign y moves (reverse global orientation fixes positive x), no third axis. Temporal site sequence is q_i=(y_i,z); choose 9 sites, y sign ±, and ordered y moves between x intervals a,b,c∈{0,1,2}, a+b+c=3 (7 choices). A run of 3 invalid due returning to same vertex before cycle end. These yield 126 oriented-profile supports per double charge, matching exact geometric census; repeats of profile with different paths correctly counted. In x-time target loop external fundamental profile, paired with constant W_x of spatial D8. Insert scalar D5 norm2 or imag local factor2/√3. Entry ≤mark norm×∏g_{distance(W,q_i)}/Zlo, with equal-site local fusion allowed. Exact one-way C_simple<.000037252481 across both spatial D8 orientations and three double charges. All raw means zero in nonneutral double sector, no cross covariance subtraction. Thin subset open.

Standalone exact JS:
```js
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(36)).slice(0,36))},mul=(a,b)=>ce(a*b,Q),flmul=(a,b)=>a*b/Q,p=(a,n,f=mul)=>{let v=Q;while(n--)v=f(v,a);return v},div=(a,b)=>ce(a*Q,b),A=(x,m)=>{if(!x)throw Error(m)},min=(a,b)=>a<b?a:b,root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m}return h};
function root3(x){let a=0n,b=Q,q=x*Q*Q;while(b*b*b<q)b*=2n;while(b-a>1n){let m=(a+b)/2n;if(m**3n>=q)b=m;else a=m}return b}
const L=Q+36n*p(P(".24019"),6,flmul),Z=p(L,3,flmul),r=P(".2402"),adjHS=[".039795101399",".083212993477",".083212993477",".008562760364"].map(P);
const Aadj=adjHS.reduce((s,x)=>s+p(x,3),0n),neutral3=p(Q+P(".016061497274"),3)+mul(P(".001490844824"),P(".016061497274"))+2n*mul(P(".004812773381"),P(".027418381829"))+mul(P(".000061894880"),P(".007867329879"));
let ga=root3(neutral3+Aadj),g=[ga,P(".300378360200"),P(".114794280310")],distance=(a,b)=> +(a%3!==b%3)+ +(Math.floor(a/3)!==Math.floor(b/3)),pro=a=>a.reduce(mul,Q);
let aover=div(Aadj,Z),ax=root3(aover),ifac=root(div(4n*Q,3n*Q)),ifac2=div(4n*Q,3n*Q),sameI=mul(ifac2,P(".781")+aover),difI=mul(ifac2,ax+p(ax,2)+p(ax,3));
let refLower=Q-3n*p(P(".133746"),2)-8n*P(".008162")-4n*P(".000289");A(refLower>P(".876"),'imag variance .781 guard');
let D5=[];for(let t=0;t<3;t++)for(let a=0;a<3;a++)for(let b=0;b<3;b++)if(a!==b)for(let k=0;k<3;k++){let z=[a,a,a];z[k]=b;let prof=z.map(x=>t+3*x);let vertices=[];for(let y=0;y<3;y++)for(let j of new Set([z[y],z[(y+2)%3]]))vertices.push(y+3*j);A(vertices.length===5,'D5 five vertices');D5.push({t,z,prof,vertices})}A(D5.length===54,'54 spatial detour');
let D3=[];for(let t=0;t<3;t++)for(let z=0;z<3;z++)D3.push({t,z:[z,z,z],prof:[t+3*z,t+3*z,t+3*z],vertices:[0+3*z,1+3*z,2+3*z]});
function fam(D){let F=[];for(let d of D)for(let w=0;w<9;w++){F.push({w,d,im:false});if(d.vertices.includes(w))F.push({w,d,im:true})}return F}
let F=fam(D5),H=fam(D3);A(F.length===756&&F.filter(a=>a.im).length===270,'D8 spatial modes');A(H.length===108&&H.filter(a=>a.im).length===27,'D6 winding pair modes');
function pairD(a,b){if(a===b)return Q+aover;return div(pro(a.prof.map((x,i)=>g[distance(x,b.prof[i])])),Z)}
function pair(a,b){if(a.w!==b.w){let fa=a.im?ifac:2n*Q,fb=b.im?ifac:2n*Q;return mul(mul(fa,fb),div(p(g[distance(a.w,b.w)],3),Z))}
if(!a.im&&!b.im)return pairD(a.d,b.d)+4n*aover;
if(a.im&&b.im)return a.d.t===b.d.t?sameI:difI;
return mul(2n*ifac,aover);}
let sum=0n,parts={},rowmax=0n;for(let a of F){let row=0n;for(let b of F){let v=pair(a,b);row+=v;let sq=p(v,2);sum+=sq;let k=(a.im?'I':'S')+(b.im?'I':'S');parts[k]=(parts[k]||0n)+sq;}if(row>rowmax)rowmax=row}
let Eone=mul(p(r,16),sum),Eall=12n*Eone,eta=2n*mul(p(r,8),rowmax);
let Cpair=0n;for(let a of F)for(let b of H)Cpair+=p(pair(a,b),2);Cpair=6n*mul(p(r,14),Cpair);
let loops=[];for(let x=0;x<3;x++)for(let z=0;z<3;z++)for(let s of [-1,1])for(let a=0;a<3;a++)for(let b=0;b<3;b++){let c=3-a-b;if(c<0||c>2)continue;let ys=[x,(x+s*a+6)%3,(x+s*(a+b)+6)%3];loops.push(ys.map(y=>y+3*z))}A(loops.length===126,'D6 simple mixed winding');let Cs=0n;for(let a of F)for(let b of loops){let cap=div(mul(a.im?ifac:2n*Q,pro(b.map(x=>g[distance(x,a.w)]))),Z);Cs+=p(cap,2)}Cs=6n*mul(p(r,14),Cs);
console.log(JSON.stringify({Eone:String(Eone),Eall:String(Eall),eta:String(eta),rawSq:String(sum),rowmax:String(rowmax),parts:Object.fromEntries(Object.entries(parts).map(([k,v])=>[k,String(v)])),Cpair:String(Cpair),Cs:String(Cs),sameI:String(sameI),difI:String(difI)}));
```
