# Actual odd-three D8 same-winding product to D4 direct centered covariance

Dec 25, 2026. Author exact geometry and outward BigInt PASS. Inputs inherited from root/q48 exact external Gauss-charge profile and derivative caps, independent audit requested. Only neutral no-edge 3+5 product family, no full D8/finite seed claim.

Choose one winding direction as transfer time on 3³. A length5 monotone winding detour has three temporal links and exactly two transverse moves between adjacent sites a,b in 3×3 slice. Profile of its three temporal sites is a,a,b in any cyclic ordering; all 108 distinct profiles per orientation (9*4*3) uniquely determine detour. A disjoint straight winding W at site w must avoid both a,b; seven choices per detour, hence 756 products per orientation. In same winding orientation this ensures no shared vertices, ordinary scalar WχD5 unique Haar-normalized product, kinetic weight r1^8. There are 2268 across three orientations. Mean may be nonzero in neutral sector.

For a plaquette χQ, covariance of F=WχD5 with χQ is E[F(χQ−μ)], exact. Since external pair anchors w and detour site p_i distinct each time interval, charge Hilbert space is two fundamental external sites. The temporal propagation factor is G_{w,p_i}; the spatial detour insertion is gauge-covariant unitary transport on corresponding external factor, norm1. Their product trace equals actual marked Wilson expectation divided by Z. For spatial Q, bounded multiplication M=2.498 for centered trace; for temporal Q in interval i, replace G_i by centered kernel D_e−αG_i with α=μ−2r1≤.01762. Schatten Hölder with three transfer factors yields cap M∏g_{d_i}/Zlo spatial, or v_{d_i}∏_{j≠i}g_{d_j}/Zlo temporal. Here d_i=1 if sites share coordinate, else 2. Actual aggregate Schatten-3 caps g1=.300378360200, g2=.114794280310; centered marked v≤gder+.01762g with positive derivative caps .607385608174,.235497364479. Denominator Z≥[1+36(.24019)^6]^3. Every product has 27 spatial and 18 temporal marks in each of three intervals.

Exact geometry counts per orientation by ordered distance sequence: 111 has108; 222 has216; each of six other sequences has72. Square caps and sum all D4 and D8 pairs across three orientations, weight r1^12, r1<.2402. Exact C (one-way squared cross HS) <.000004447985, raw scaled 10^36 value 4447983938865331964212186734150. Does not assume mean zero of neutral F or independence.

Standalone exact JS:
```js
{
let D=[];for(let a=0;a<9;a++)for(let b=0;b<9;b++)if(a!==b&&((a%3===b%3)||(Math.floor(a/3)===Math.floor(b/3))))for(let k=0;k<3;k++){let p=[a,a,a];p[k]=b;D.push(p)}if(D.length!==108)throw Error('D5 census');
let F=[];for(let P of D)for(let w=0;w<9;w++)if(!P.includes(w))F.push({w,P});if(F.length!==756)throw Error('product census');

let profileDistance=(a,b)=> +(a%3!==b%3)+ +(Math.floor(a/3)!==Math.floor(b/3));
let h={};for(let a of F){let d=a.P.map(x=>profileDistance(a.w,x));if(d.includes(0))throw Error('disjoint');let k=d.join("");h[k]=(h[k]||0)+1}
if(JSON.stringify(h)!==JSON.stringify({"111":108,"112":72,"121":72,"122":72,"211":72,"212":72,"221":72,"222":216}))throw Error('profile count');
}
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(36)).slice(0,36))},mul=(a,b)=>ce(a*b,Q),floorMul=(a,b)=>a*b/Q,p=(a,n,f=mul)=>{let v=Q;while(n--)v=f(v,a);return v},div=(a,b)=>ce(a*Q,b),A=(x,m)=>{if(!x)throw Error(m)};
const L=Q+36n*p(P(".24019"),6,floorMul),Z=p(L,3,floorMul),r=P(".2402"),G=[0n,P(".300378360200"),P(".114794280310")],D=[0n,P(".607385608174"),P(".235497364479")],V=D.map((x,i)=>x+mul(P(".01762"),G[i]));
let hist={"111":108,"112":72,"121":72,"122":72,"211":72,"212":72,"221":72,"222":216};let sum=0n,rows=[];for(let [k,n]of Object.entries(hist)){let g=[...k].map(x=>G[Number(x)]),prod=g.reduce(mul,Q),sp=div(mul(P("2.498"),prod),Z),tm=[...k].map((x,i)=>div(mul(V[Number(x)],g.filter((_,j)=>j!==i).reduce(mul,Q)),Z)),row=27n*p(sp,2)+18n*tm.reduce((s,y)=>s+p(y,2),0n);sum+=BigInt(n)*row;rows.push({k,sp:String(sp),tm:tm.map(String),row:String(row)})}let cross=3n*mul(p(r,12),sum);console.log(JSON.stringify({scale:String(Q),sum:String(sum),cross:String(cross),rows}));
```
