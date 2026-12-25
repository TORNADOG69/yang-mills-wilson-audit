# Actual odd-three D7 imaginary frame self: same-anchor mixed spin transfer

Dec 25, 2026. Author exact BigInt replay PASS; independent review requested. Inputs inherit audit status of external Gauss-charge transfer and sharper neutral perturbation. No theta or scalar projections in this bound.

Each figure-eight imaginary mode I_P=(4/√3) ImW·ImP=−(2/√3)tr(W J_p), where W is straight Polyakov fundamental holonomy at base site and J_p=i p·σ is pure imaginary quaternion with norm |p|≤1. P is spatial perpendicular to W, restricted to four plaquettes around base spatial vertex at each of three time slices (12 marks/anchor, nine anchor sites/charge). For equal anchor, product of two W traces is exact trace in two external fundamental copies on same path, with J_p⊗I and I⊗J_q at their respective time slices, coefficient 4/3. External tensor representation decomposes spin0⊕spin1 at all time cuts. Local insertion is gauge covariant and contractible, so appropriate block maps between external gauge spaces are valid multiplication maps of norm≤1. Transfer propagates each total external spin separately.

If same time slice, the combined insertion J_p⊗J_q has singlet matrix element p·q (antisymmetric singlet has <σ_i⊗σ_j>=−δ_ij and i²=−1). Thus normalized singlet contribution is actual E(p·q), including coincident P=Q. Bound |E(p·q)|≤sqrt(E|p|² E|q|²)≤.738: exact 2D reference trace-square moment central 1+3r2(1), r2>.0392 exact Bessel; TV≤.000062 for one face gives E_ref χP²≥1+3*.0392−4*.000062. Actual vacuum ψ compared to reference u has ||ψ−u||≤.008162, expectation shift≤8δ because ||χP²||∞≤4; actual thermal correction ≤4h3≤4*.000289 by positive spectral mixture. Thus E_actual χP²≥1.0509, and E|ImP|²=1−EχP²/4≤.737275<.738. Adj trace term ≤A/Z, A=Σ adjoint HS_i³ from root. Same slice cap (4/3)(.738+A/Zlo).

If distinct slices, each separate J_p⊗I or I⊗J_q has singlet→singlet block zero because singlet one-particle reduced density I/2 and tr J=0. Expand trace over spin decompositions of the two time arcs (lengths 1 and 2). Pure triplet gives ≤A/Z. Two mixed terms bounded by Schatten Hölder (bounded insertion maps, three transfer factors), ≤a Z^(2/3)/Z and a² Z^(1/3)/Z with a=||G_adj||3≤A^(1/3), and ||G_singlet||3=Z^(1/3) exactly. Hence absolute bound (4/3)(x+x²+x³), x=(A/Zlo)^(1/3). No vacuum assumption and no arbitrary triple-product positivity.

Distinct anchors have ordinary external two fundamental Gauss trace with two spatial marks norm≤1; Schatten bound (4/3)g_d³/Zlo. Use g1=.300378360200,g2=.114794280310. At each same anchor 3×4²=48 same-time pairs and 6×4²=96 distinct-time pairs; 144 pairs for each other anchor, four each d1/d2. All 27 anchors over 3 charges, squared covariance weighted by r1^14, r1<.2402. Exact BigInt total E_I<.000002858438; same anchor .000002816836 approximately, distinct .000000041601 approx. This replaces generic previous upper .000015611268. If sharper neutral δ/h3 version not accepted, fallback same-time singlet bound ≤1 gives E_I<.000005094328 (float rounded generously; exact replay straightforward).

Standalone exact source (includes preceding scalar and scalar×imag checks):
```js
const Q=10n**36n,ce=(a,b)=>(a+b-1n)/b,P=x=>{let[a,b=""]=String(x).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(36)).slice(0,36))},mul=(a,b)=>ce(a*b,Q),floorMul=(a,b)=>a*b/Q,p=(a,n,f=mul)=>{let v=Q;while(n--)v=f(v,a);return v},root=a=>{let l=0n,h=Q;while(h*h<a*Q)h*=2n;while(h-l>1n){let m=(l+h)/2n;if(m*m>=a*Q)h=m;else l=m;}return h},div=(a,b)=>ce(a*Q,b),A=(x,m)=>{if(!x)throw Error(m)};
let S=[".039795101399",".083212993477",".083212993477",".008562760364"].map(P),D=[".080803903140",".168800080498",".168800080498",".017639119118"].map(P),T=[".226289963396",".471733930186",".471733930186",".051070591976"].map(P);
let L=Q+36n*p(P(".24019"),6,floorMul),Z=p(L,3,floorMul),r=P(".2402"),sum=f=>S.reduce((x,s,i)=>x+f(s,i),0n);
function calc(m,shift){let V=D.map((d,i)=>d+mul(shift,S[i]));let pp=div(mul(p(m,2),sum(s=>p(s,3))),Z),pt=div(mul(m,sum((s,i)=>mul(p(s,2),V[i]))),Z),tt=div(sum((s,i)=>mul(s,p(V[i],2))),Z),ts=div(sum((s,i)=>mul(p(s,2),T[i])),Z);let E=729n*p(pp,2)+2916n*p(pt,2)+1944n*p(tt,2)+972n*p(ts,2);return {pp,pt,tt,ts,E}}
let c=calc(P("2.498"),P(".01762")),a=calc(P("2"),P(".4804")),E4=P("109.573839"),mu=P(".498"),sumCov=81n*root(P("10.359001"))+1458n*P(".044260815")+972n*root(P(".034645822"))+1458n*P(".039382557"),Sraw=E4+2n*mul(p(mu,2),sumCov)+6561n*p(mu,4);
let EC=27n*mul(p(r,14),p(root(E4)+root(c.E),2)),ER=27n*mul(p(r,14),p(root(Sraw)+root(a.E),2));A(EC<P(".000006900941"),"centered same W");A(ER<P(".000047258616"),"raw same W");let out={Z,c,a,sumCov,Sraw,EC,ER};console.log(JSON.stringify(out,(k,v)=>typeof v==="bigint"?String(v):v));
let siFactor=root(div(4n*Q,3n*Q)),SIR=27n*mul(p(r,14),324n*p(mul(siFactor,div(2n*sum(s=>p(s,3)),Z)),2)+648n*p(mul(siFactor,div(sum((s,i)=>mul(p(s,2),D[i]+mul(P(".4804"),s))),Z)),2)),SIC=27n*mul(p(r,14),324n*p(mul(siFactor,div(mul(P("2.498"),sum(s=>p(s,3))),Z)),2)+648n*p(mul(siFactor,div(sum((s,i)=>mul(p(s,2),D[i]+mul(P(".01762"),s))),Z)),2));
A(SIR<P(".000000001"),"raw scalar imag same");A(SIC<P(".000000001"),"centered scalar imag same");
console.log(JSON.stringify({SIR:String(SIR),SIC:String(SIC)}));
let dist=[[P(".300378360200"),P(".751683601986"),P(".607385608174")],[P(".114794280310"),P(".290643095813"),P(".235497364479")]];
let distSI=(cen)=>dist.map(([g,v,d])=>{let M=cen?P("2.498"):P("2"),V=cen?d+mul(P(".01762"),g):v;let A=mul(siFactor,div(mul(M,p(g,3)),Z)),B=mul(siFactor,div(mul(p(g,2),V),Z));return 108n*mul(p(r,14),324n*p(A,2)+648n*p(B,2));});
let raw=distSI(false),center=distSI(true),rawAll=SIR+raw.reduce((a,b)=>a+b,0n),centerAll=SIC+center.reduce((a,b)=>a+b,0n);
A(rawAll<P(".000001160688"),"raw all scalar imag");A(centerAll<P(".000001022739"),"center all scalar imag");
console.log(JSON.stringify({raw:raw.map(String),center:center.map(String),rawAll:String(rawAll),centerAll:String(centerAll)}))
function root3(x){let a=0n,b=Q,q=x*Q*Q;while(b*b*b<q)b*=2n;while(b-a>1n){let m=(a+b)/2n;if(m*m*m>=q)b=m;else a=m;}return b;}
let Aadj=sum(s=>p(s,3)),aa=div(Aadj,Z),xx=root3(aa);
let p2lo=Q+3n*P(".0392")-4n*P(".000062")-8n*P(".008162")-4n*P(".000289");A(p2lo>P("1.048"),"plaquette trace-square lower");let imVar=P(".738"),factor=div(4n*Q,3n*Q),same=mul(factor,imVar+aa),dif=mul(factor,xx+p(xx,2)+p(xx,3));
let E_same=27n*mul(p(r,14),48n*p(same,2)+96n*p(dif,2)),ds=dist.map(([g])=>mul(factor,div(p(g,3),Z))),E_dist=108n*144n*mul(p(r,14),p(ds[0],2)+p(ds[1],2)),E_I=E_same+E_dist;
A(E_I<P(".000002858438"),"imaginary self");console.log(JSON.stringify({E_I:String(E_I),E_same:String(E_same),E_dist:String(E_dist),same:String(same),dif:String(dif),p2lo:String(p2lo)}));
function Ibound(n){let fact=[1n];for(let k=1;k<100;k++)fact.push(fact[k-1]*BigInt(k));let lo=0n,hi=0n;for(let k=0;k<=25;k++){let z=2n**BigInt(2*k+n)*fact[k]*fact[k+n];lo+=Q/z;hi+=ce(Q,z)}let k=26,z=2n**BigInt(2*k+n)*fact[k]*fact[k+n];hi+=ce(2n*Q,z);return[lo,hi];}
A(Ibound(3)[0]*Q/Ibound(1)[1]>P(".0392"),"r2 lower");
```
