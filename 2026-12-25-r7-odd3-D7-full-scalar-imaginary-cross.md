# Actual full scalar × imaginary D7 one-way cross

Dec 25, 2026. Author exact BigInt replay PASS, independent audit pending. Uses root/q48's external Gauss-charge norm caps; all conditional status inherited. Scalar block includes all 81 WχP products per anchor (ordinary and theta product components with effective weight ≤r1^7), but theta's detour5 subtraction is separate. Imaginary block has 12 shared-only-vertex plaquette marks perpendicular to W per anchor, based at the shared lattice site, and normal Haar weight r1^7.

Write quaternion W=w0+w and P=p0+p. Imaginary mark I_P=(4/√3) w·p. For equal W, χ1(W)I_P=(8/√3)w0 w·p. In SO3 identify antisymmetric matrix J_p=[p]×, Ad(W)=(2w0²−1)I+2wwᵀ+2w0[w]× (orientation sign immaterial under absolute values). tr(J_p Ad(W))=−4w0 p·w. Thus χ1(W) I_P=−(2/√3) tr(J_p Ad(W)) exactly, hence only external adjoint sectors contribute, with bounded insertion ||J_p||≤1 on the spatial slice at base of P. Multiply by other scalar plaquette χQ or χQ−μ. This handles different base slices because trace χ1(W) independent of base, and based adjoint holonomy at P's vertex is exactly the transfer external insertion at that slice.

For distinct W,W', I_P=−(2/√3) tr(W J_p^fund), where J_p^fund is pure imaginary SU2 quaternion matrix (norm |p|≤1), and tr refers to 2×2 fundamental. Product with χ1(W') is the ordinary external two fundamental Gauss trace with one bounded insertion at P slice. P perpendicular to W, so insertion is spatial. Contractible plaquette fields and matrices commute with center projections, while gauge covariance makes insertion well-defined within corresponding external charge Hilbert space. If Q spatial, another bounded multiplication (norm M); if Q temporal, one marked transfer D_e−αG (centered) or D_e+2r1G (raw). Schatten Hölder gives spatial pair cap (2/√3)M g³/Zlo and temporal cap (2/√3)g² v/Zlo. Here g and v are aggregate Schatten-3 bounds over relative center sectors, and no product of three distinct PSD factors is presumed positive. For equal anchor use sector-by-sector sums S_i³, S_i²V_i from same-W scalar note (tighter than aggregate), with M=2 or 2.498. For distinct anchors use root/q48 certified/candidate caps:
- distance1 g=.300378360200, raw v=.751683601986, positive derivative v_der=.607385608174.
- distance2 g=.114794280310, raw v=.290643095813, positive derivative v_der=.235497364479.
Centered v≤v_der+.01762g. Denominator actual normalized Z≥[1+36(.24019)^6]^3.

Per ordered anchor pair, 12 imaginary spatial P choices times 27 scalar spatial Q =324; times 54 temporal Q =648. Across three charges 27 starting anchors, one same, four d1, four d2 each. Multiply squared caps by r1^14 (r1<.2402). Exact same-W raw C<.000000000585, centered<.000000000515. Full raw one-way C<.000001160688; full centered<.000001022739. The D5 basis subtraction is not included; use appropriate group triangle/cross. Does not prove whole finite seed or continuum gap.

Exact standalone JS (includes previous same-W scalar check, then cross):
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
```
