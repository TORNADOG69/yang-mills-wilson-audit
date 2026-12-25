// Conditional typed residual aggregation on new weighted scalar 13-family core.
// Full omitted covariance and continuum gap are NOT proved.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),sum=x=>x.reduce((a,b)=>a+b,0n),mult=[1n,3n,3n,1n],min=(...a)=>a.reduce((x,y)=>x<y?x:y),max=(...a)=>a.reduce((x,y)=>x>y?x:y);
const sqrtCache=new Map();function rt(x){if(sqrtCache.has(x))return sqrtCache.get(x);let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}sqrtCache.set(x,h);return h}
const geo=(a,b)=>rt(mul(a,b)),P=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},fp=x=>Number(x)/Number(Q);
const T0=["3775151348379472348389863813","261860933988249583827804448","6591752408301084746817211","1332241682185618063111110"].map(BigInt),
E0=["52557807793364792590293953348","8391950559128622617631210376","912868213066062395127003640","277106317474165281101079570"].map(BigInt),
O0=["116318115757862464848943692569","46668033920342380272037327059","13462850733320537209972940185","8507628005075051456969508159"].map(BigInt);
let others=[
[".000190407127",".000051052195",".000007243414","0"], // N10
[".000107946635",".000015629064",".000000576265",".000000005923"], // B4
[".000071261410",".000051440058",".000029666109",".000005441251"], // L12
[".000033970303",".000031227671",".000027084734",".000016189135"], // L14
[".000022651270",".000024058154",".000024998621",".000024858080"], // L16
[".000000485575",".000000149226",".000000003417","0"], // θ12 author exact
[".000066053661",".000018713931",".000000966767",".000000014626"], // F48 weighted
[".000058731730",".000006433337",".000000161499","0"], // F66 weighted
[".000016532904","0","0",".000025682679"], // L18 neutral/triple
[".000108649369",".000018723153",".000000577065",".000000001196"], // 48S
[".000009848693",".000000745706",".000000044812",".000000003489"] // 48I
].map(r=>r.map(P));
const erest=Array.from({length:4},(_,s)=>{let t=sum(others.map(v=>rt(v[s])));return mul(t,t)});
let EI=[".000023289757",".000006454660",".000000580443",".000000014124"].map(P),ED=[".000000114170323",".000000043924229",".000000000994646","0"].map(P),
NP=EI.map((v,i)=>mul(rt(v)+rt(ED[i]),rt(v)+rt(ED[i]))),
OP=NP.map((e,s)=>min(rt(e),P([".001409674",".000564838",".000216034",".000036982"][s])+rt(ED[s]))); // later independently checked nonproduct momentum may reduce
const coreNames=["N10","B4","L12","L14","L16","T12","F48","F66","L18NT","48S","48I"];
const K=[".008160843",".000850683006",".000008509","0"].map(P), S10=[".000408023357",".000064619480",".000001094180","0"].map(P);
const coreOps=[
[".005339283",".003075824",".001337981","0"], [".003398010",".000683631",".000114850",".000018905"],
[".003655623224",".002805255530",".002010607508",".000885064425"], [".001904798373",".001730820466",".001543473858",".001186062362"],
[".001176992827",".001183350052",".001180339052",".001163118112"], [".000697",".000387",".000059","0"],
[".006207898",".003214014",".000920232",".000120938"], [".001626209",".000648394",".000134791","0"],
[".004486","0","0",".005495"], [".003941981",".002369967",".000443769",".000034572"], [".001366518",".000330702",".000065859",".000009677"]].map(r=>r.map(P));
const core=[{name:"K",e:K,o:[".026322077",".014208999",".004","0"].map(P),t:[".000106379532",".000008026452",".000000034036","0"].map(P)},
{name:"S10",e:S10,o:[".017796919",".006105436",".000794792","0"].map(P)},...others.map((e,i)=>({name:coreNames[i],e,o:coreOps[i],...(i===0?{t:[".000000933232",".000000150631",".000000009521","0"].map(P)}:{})}))];
const C={
"K|S10":[".001833855398",".000178370293","1","0"], "L12|L14":[".000039850616",".000033151471",".000023719957",".000008035878"],
"L12|L16":[".000023669328",".000021657993",".000017350414",".000008016775"],"L14|L16":[".000023502854",".000023386563",".000022259427",".000017397677"],
"K|T12":[".001053597",".000146276",".000003929","0"],"S10|T12":[".000312696",".000056189",".000001117","0"],"L12|T12":[".000109166634",".000047908502",".000008134275","0"],"L14|T12":[".000054328477",".000028751057",".000006246843","0"],"L16|T12":[".000027328095",".000016434193",".000004239486","0"],"L12|L18NT":[".000016016149","0","0","1"],"L14|L18NT":[".000016766098","0","0","1"],"L16|L18NT":[".000017467454","0","0","1"],
"D14F410|F48":[".000210263779",".000071353101",".000006449470",".000000021834"],"D14F410|F66":[".000064629654",".000011649698",".000000754591","0"],"D14F410|D14F68":[".000088233976",".000031229741",".000004272181",".000000029051"],"D14F68|F48":[".000148970187",".000037664146",".000002159571",".000000017003"],"D14F68|F66":[".000045191812",".000006596807",".000000295334","0"],"F48|K":[".000988944085",".000185220982",".000009317","0"],"F66|K":[".001224014244",".000093594",".000002247","0"],"F48|S10":[".000343966940",".000065874439",".000003140","0"],"F66|S10":[".000414604247",".000032195779",".000000743","0"]};
for(let k in C)C[k]=C[k].map(P);
const G=[
{name:"D14-6+4+4",e:[".000295710940",".000030422018",".000001220495",".000000033484"].map(P),o:[".003053000",".001186003",".000355763",".000053773"].map(P)},
{name:"theta-extra",e:[".000001293617",".000000261732",".000000004909","0"].map(P),o:[".001138",".000512",".000071","0"].map(P)},
{name:"nonproduct12",e:NP,o:OP,direct:[".000752902369",".000102162035",".000002496104",".000000000050"].map(P)}, // K+S10 exact author caps (incl long spin)
{name:"triple-cactus12",e:[".000011537781",".000000250674",".000000021064",".000000001133"].map(P),o:["1","1","1","1"].map(P)},
{name:"simple18-double",e:["0","0",".000021489572","0"].map(P),o:["0","0","1","0"].map(P),individual:{L12:["0","0",".000012731471","0"].map(P),L14:["0","0",".000017308436","0"].map(P),L16:["0","0",".000020943868","0"].map(P)}},
{name:"D12mixed-triple4",e:[".000000184638",".000000013804",".000000000064323","0"].map(P),o:["1","1","1","0"].map(P),individual:{K:[".000060970604",".000003937434",".000000012498","0"].map(P),S10:[".000041337991",".000002333950",".000000009800","0"].map(P)}},
{name:"D14det-v3",e:[".000000406890",".000000135026",".000000025054",".000000000010"].map(P),o:["1","1","1","1"].map(P)},
{name:"D14imag-v1",e:[".000015418748",".000008734862",".000003077213",".000000250312"].map(P),o:[".001105613",".000718623",".000395765",".000115707"].map(P)},
{name:"D14F410",e:[".000069001096",".000039631194",".000016046137",".000002263382"].map(P),o:[".003096830",".002500964",".001529594",".000501838"].map(P),individual:{K:[".000617957707",".000144520645",".000012140","0"].map(P),S10:[".000432572",".000092935",".000003813","0"].map(P)}},
{name:"D14F68",e:[".000053888567",".000015127440",".000001448823",".000000020711"].map(P),o:[".001948328",".001166196",".000439291",".000054465"].map(P),individual:{K:[".000871085397",".000151424466",".000007719","0"].map(P),S10:[".000399393",".000065823",".000001740","0"].map(P)}},
{name:"D12row10V10-all",e:[".000004830066",".000001271258",".000000053860","0"].map(P),o:[".000799931",".000334435",".000070218","0"].map(P),individual:{K:[".000278",".000032",".000000650","0"].map(P),S10:[".000234629",".000035569",".000000640","0"].map(P)}},
{name:"D12row10missing",e:[".000007772943",".000000404466",".000000019590","0"].map(P),o:["1","1","1","0"].map(P),individual:{K:[".000294572893",".000016680386",".000000204198","0"].map(P),S10:[".000191279720",".000008934528",".000000137072","0"].map(P)}},
{name:"simple18-single",e:["0",".000018817759","0","0"].map(P),o:["0","1","0","0"].map(P),individual:{L12:["0",".000015036715","0","0"].map(P),L14:["0",".000017201745","0","0"].map(P),L16:["0",".000019156283","0","0"].map(P)}},
{name:"D14connected-pure-triple-nonprod",e:[".000031544077",".000002276119",".000000142584",".000000003910"].map(P),o:["1","1","1","1"].map(P)},
{name:"D14connected-oneadj",t:[".000000053139202",".000000007431876",".000000000533654",".0000000000005841"].map(P),e:[".000032389172",".000009798658",".000001725594",".000000018754"].map(P),o:[".001889995777",".000884078723",".000344879518",".000034442204"].map(P),individual:{K:[".000319492034",".000058741824",".000003562802","0"].map(P)}},
{name:"D14disconnected-pure-nonprod",e:[".000039006194",".000003433177",".000000234816",".000000001750"].map(P),o:[".001535747960",".000501217036",".000129122152",".000008030877"].map(P),individual:{K:[".000240475267",".000022019797","1","0"].map(P)}},
{name:"D14disconnected-oneadj",e:[".000067405563",".000004241492",".000000056994",".000000000049"].map(P),o:[".004610027110",".000887489181",".000072205285",".000001356497"].map(P),individual:{K:[".000756881866",".000059130161","1","0"].map(P)}},
{name:"D14-n3-all",e:[".00000001756505",".000000001770274",".000000000037404",".000000000000215"].map(P),o:["1","1","1","1"].map(P),individual:{K:[".000012664",".000000863",".000000009","0"].map(P),S10:[".000009370",".000000748",".000000008","0"].map(P)}},
{name:"D14-other-multiadj",e:[".000001156606",".000000143894",".000000001068","0"].map(P),o:["1","1","1","0"].map(P)}
];
[...G,...core].forEach(g=>{g.o=g.o.map((x,s)=>min(x,rt(g.e[s])));g.t=g.e.map((e,s)=>min(g.t?.[s]??Q,mul(e,g.o[s])))});
// Every quantity uses outward integer arithmetic. For Xi Xi*=Ai,
// B_ij=Xi*Xj. |Tr Ai Aj Ak| <= ||B_ij||HS||B_jk||HS||B_ki||op,
// and <= sqrt(Tr Ai^2 Ak Tr Aj^2 Ak) by Hilbert-Schmidt Cauchy.
function cross(a,b,s){if(a.name==="K+S10"||b.name==="K+S10"){let g=a.name==="K+S10"?b:a,A=packedA;let x=min(geo(A.e[s],g.e[s]),cross(core[0],g,s)+cross(core[1],g,s),g.direct?.[s]??Q);let aCross={N10:[".001526065340",".000211383748",".000006729491","0"],F48:[".000902023923",".000154795718","1","0"],F66:[".000809367829",".000090760020","1","0"],D14F68:[".000665670545",".000128707835","1","0"],D14F410:[".000801788936",".000210865624","1","0"]};if(aCross[g.name])x=min(x,P(aCross[g.name][s]));return x}let x=geo(a.e[s],b.e[s]);return min(x,C[[a.name,b.name].sort().join("|")]?.[s]??Q,a.individual?.[b.name]?.[s]??Q,b.individual?.[a.name]?.[s]??Q,a.direct&&["K","S10"].includes(b.name)?a.direct[s]:Q,b.direct&&["K","S10"].includes(a.name)?b.direct[s]:Q)}
// Tr((Ai^(1/2)AjAi^(1/2))^2) ≤ Tr(Ai²Aj²) ≤ min(oi Tr(Ai Aj²), oj Tr(Ai² Aj)).
// Thus a direct mixed-cube certificate also gives an independently useful fourth-root cross-operator cap.
const mixedPairCache=new Map();function mixedPair(a,b,s){let key=a.name+"|"+b.name+":"+s;if(mixedPairCache.has(key))return mixedPairCache.get(key);let v=mixedPairRaw(a,b,s);mixedPairCache.set(key,v);return v}
function mixedPairRaw(a,b,s){if(a.name==="K+S10"||b.name==="K+S10"){let g=a.name==="K+S10"?b:a,A=packedA,flip=b.name==="K+S10",[p0,q0,c0]=mixedPair(core[0],g,s),[p1,q1,c1]=mixedPair(core[1],g,s),c=cross(A,g,s),cx=cross(core[0],core[1],s),z=min(geo(p0,p1),mul(geo(c0,c1),crossOp(core[0],core[1],s)),mul(geo(cx,c0),crossOp(core[1],g,s)),mul(geo(cx,c1),crossOp(core[0],g,s)),mul(mul(rt(cx),crossS4(core[0],g,s)),crossS4(core[1],g,s)));let p=min(p0+p1+2n*z,mul(A.o[s],c),mul(g.o[s],A.e[s])),q=min(q0+q1,mul(g.o[s],c),mul(A.o[s],g.e[s]));let aP={N10:[".000096538129",".000004599869",".000000028910","0"],F48:[".000026140974",".000002652268","1","0"],F66:[".000015652555",".000000830218","1","0"],D14F68:[".000015243414",".000001390746","1","0"],D14F410:[".000021671439",".000002753095","1","0"]},aQ={N10:[".000008148078",".000000641353",".000000008991","0"],F48:[".000002735453",".000000376690","1","0"],F66:[".000001222693",".000000058849","1","0"],D14F68:[".000001265088",".000000150099","1","0"],D14F410:[".000002151942",".000000522376","1","0"]};if(aP[g.name]){p=min(p,P(aP[g.name][s]));q=min(q,P(aQ[g.name][s]));}for(let j=0;j<5;j++){p=min(p,geo(A.t[s],q));q=min(q,geo(g.t[s],p))}return flip?[q,p,c]:[p,q,c]}let c=cross(a,b,s),p=min(mul(a.o[s],c),mul(b.o[s],a.e[s]),rt(mul(mul(a.o[s],a.t[s]),b.e[s]))),q=min(mul(b.o[s],c),mul(a.o[s],b.e[s]),rt(mul(mul(b.o[s],b.t[s]),a.e[s])));let k=a.name==='K'?b.name:b.name==='K'?a.name:null,flip=b.name==='K';let tab={F48:[[".000031561100",".000002371550","1","0"],[".000004492639",".000000556016","1","0"]],F66:[[".000035474233",".000000618844","1","0"],[".000005211957",".000000071070","1","0"]],S10:[[".000034074548",".000002420282","1","0"],[".000010740023",".000000935238","1","0"]],"D14connected-oneadj":[[".000010009042",".000000633999",".000000002935","0"],[".000000587595",".000000050617",".000000001180","0"]],"D14disconnected-pure-nonprod":[[".000006649144",".000000262028","1","0"],[".000000331324",".000000010620","1","0"]],"D14disconnected-oneadj":[[".000021053025",".000000670513","1","0"],[".000002021995",".000000046491","1","0"]],D14F410:[[".000018280574",".000001704173","1","1"],[".000001658511",".000000330614","1","1"]],D14F68:[[".000030762104",".000001921909","1","1"],[".000003919285",".000000378266","1","1"]]};if(k&&tab[k]){p=min(p,P(tab[k][flip?1:0][s]));q=min(q,P(tab[k][flip?0:1][s]))}if([a.name,b.name].sort().join("|")==="F48|S10"){let ps=[".000004894665",".000000274316","1","0"],qs=[".000002170584",".000000222309","1","0"];p=min(p,P((a.name==="S10"?ps:qs)[s]));q=min(q,P((a.name==="S10"?qs:ps)[s]))}if([a.name,b.name].sort().join("|")==="F66|S10"){let ps=[".000003139215",".000000052705","1","0"],qs=[".000001677999",".000000020876","1","0"];p=min(p,P((a.name==="S10"?ps:qs)[s]));q=min(q,P((a.name==="S10"?qs:ps)[s]))}for(let j=0;j<5;j++){p=min(p,geo(a.t[s],q));q=min(q,geo(b.t[s],p))}return [p,q,c]}
function rootN(x,n){let l=0n,h=Q,scale=Q**BigInt(n-1),target=x*scale;while(h**BigInt(n)<target)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m**BigInt(n)>=target)h=m;else l=m}return h}
const crossS4Cache=new Map();function crossS4(a,b,s){let key=[a.name,b.name].sort().join("|")+":"+s;if(crossS4Cache.has(key))return crossS4Cache.get(key);let [p,q,c]=mixedPair(a,b,s),v=rt(rt(min(mul(a.o[s],q),mul(b.o[s],p))));crossS4Cache.set(key,v);return v}
const crossS3Cache=new Map();function crossS3(a,b,s){let key=[a.name,b.name].sort().join("|")+":"+s;if(crossS3Cache.has(key))return crossS3Cache.get(key);let [p,q,c]=mixedPair(a,b,s),v=rootN(mul(p,q),6);crossS3Cache.set(key,v);return v}
const pairCache=new Map();function crossOp(a,b,s){let key=[a.name,b.name].sort().join("|")+":"+s;if(pairCache.has(key))return pairCache.get(key);let [p,q,c]=mixedPair(a,b,s),v=min(rt(c),geo(a.o[s],b.o[s]),rt(rt(min(mul(a.o[s],q),mul(b.o[s],p)))),rootN(mul(p,q),6));pairCache.set(key,v);return v}
function blockMixed(g,prev,s,base=core){let A=[...base,...prev],e=g.e[s],o=g.o[s],t=g.t[s],mq=A.map(a=>mixedPair(a,g,s)),c=mq.map(x=>x[2]),p=mq.map(x=>x[0]),q=mq.map(x=>x[1]);
const special={"D14connected-oneadj":[[".000010009042",".000000633999",".000000002935","0"],[".000000587595",".000000050617",".000000001180","0"]],"D14disconnected-pure-nonprod":[[".000007257755",".000000282584","1","1"],[".000000435568",".000000013485","1","1"]],"D14disconnected-oneadj":[[".000026639072",".000000837154","1","1"],[".000003349382",".000000080958","1","1"]],D14F410:[[".000018280574",".000001704173","1","1"],[".000001658511",".000000330614","1","1"]],D14F68:[[".000030762104",".000001921909","1","1"],[".000003919285",".000000378266","1","1"]]};
if(g.name==="S10"&&A[0]?.name==="K"){p[0]=min(p[0],P([".000034074548",".000002420282","1","0"][s]));q[0]=min(q[0],P([".000010740023",".000000935238","1","0"][s]))}if(special[g.name]&&A[0]?.name==="K"){p[0]=min(p[0],P(special[g.name][0][s]));q[0]=min(q[0],P(special[g.name][1][s]))}
for(let i=0;i<A.length;i++)for(let j=0;j<5;j++){p[i]=min(p[i],geo(A[i].t[s],q[i]));q[i]=min(q[i],geo(t,p[i]));}
let pp=sum(p),qq=sum(q);for(let i=0;i<A.length;i++)for(let j=0;j<i;j++){let a=A[i],b=A[j],ij=cross(a,b,s),ijop=crossOp(a,b,s),igop=crossOp(a,g,s),jgop=crossOp(b,g,s);let v=min(geo(p[i],p[j]),mul(geo(c[i],c[j]),ijop),mul(geo(ij,c[i]),jgop),mul(geo(ij,c[j]),igop),mul(mul(rt(ij),crossS4(a,g,s)),crossS4(b,g,s)),mul(mul(rt(c[i]),crossS4(a,b,s)),crossS4(b,g,s)),mul(mul(rt(c[j]),crossS4(a,b,s)),crossS4(a,g,s)));pp+=2n*v}return [pp,qq,sum(c)];}

const opCache=new Map();function aggregateOp(groups,s){let key=groups.map(x=>x.name).sort().join("|")+":"+s;if(opCache.has(key))return opCache.get(key);let a=groups.filter(g=>g.e[s]>0n),n=a.length;if(!n)return 0n;let B=a.map((g,i)=>a.map((h,j)=>i===j?g.o[s]:crossOp(g,h,s))),M=B.map(r=>r.map(fp)),v=a.map(g=>Math.max(1e-30,Math.sqrt(fp(g.o[s]))));for(let k=0;k<20;k++){let w=M.map(r=>r.reduce((x,y,j)=>x+y*v[j],0)),m=Math.max(...w);if(m<=0)break;v=w.map(x=>Math.max(1e-20,x/m))}let z=v.map(x=>BigInt(Math.max(1,Math.ceil(1e12*x)))),cap=max(...B.map((r,i)=>ce(sum(r.map((b,j)=>b*z[j])),z[i])));opCache.set(key,cap);return cap}
function step(A,g,prev,s,base=core){let [T,E,O]=A,e=g.e[s],o=g.o[s],t=g.t[s],x=geo(E,e);
if(g.direct){let base=g.direct[s]+geo(erest[s],e),addition=sum(prev.map(h=>geo(h.e[s],e)));x=min(x,base+addition);}
if(g.individual){let known=(n,v)=>min(geo(v,e),g.individual[n]?.[s]??Q),base=known("K",K[s])+known("S10",S10[s])+sum(others.map((v,i)=>known(coreNames[i],v[s])));x=min(x,base+sum(prev.map(h=>geo(h.e[s],e))))}
let p=min(mul(O,x),mul(o,E),rt(mul(mul(O,T),e))),q=min(mul(o,x),mul(O,e),rt(mul(mul(o,t),E)));
let [bp,bq,bx]=blockMixed(g,prev,s,base);p=min(p,bp);q=min(q,bq);x=min(x,bx);p=min(p,mul(O,x));q=min(q,mul(o,x));for(let i=0;i<5;i++){p=min(p,geo(T,q));q=min(q,geo(t,p));}
return [T+t+3n*(p+q),E+e+2n*x,min(O+o,rt(E+e+2n*x),aggregateOp([...base,...prev,g],s))]}
// Dynamic order search: each component may use independently minimal certified upper bound
// across candidate predecessor subsets. Every bound is monotone in valid inputs.
const packedA={name:"K+S10",e:[],o:[],t:[]};for(let s=0;s<4;s++){let a=core[0],b=core[1],[p,q,c]=mixedPair(a,b,s);packedA.e[s]=a.e[s]+b.e[s]+2n*c;packedA.o[s]=min(a.o[s]+b.o[s],rt(packedA.e[s]),aggregateOp([a,b],s));packedA.t[s]=min(a.t[s]+b.t[s]+3n*(p+q),mul(packedA.o[s],packedA.e[s]))}
const packedCore=[packedA,...core.slice(2)];
function coreAlternative(s){let tail=core.slice(1),orders=[tail,[...tail].reverse(),[...tail].sort((a,b)=>a.e[s]>b.e[s]?-1:1),[...tail].sort((a,b)=>a.e[s]<b.e[s]?-1:1)];let out=[];for(let order of orders){let a=[core[0].t[s],core[0].e[s],core[0].o[s]],prev=[];for(let g of order){a=step(a,g,prev,s,[core[0]]);prev.push(g)}out.push(a)}for(let order of [packedCore.slice(1),[...packedCore.slice(1)].reverse(),[...packedCore.slice(1)].sort((a,b)=>a.e[s]>b.e[s]?-1:1)]){let a=[packedA.t[s],packedA.e[s],packedA.o[s]],prev=[];for(let g of order){a=step(a,g,prev,s,[packedA]);prev.push(g)}out.push(a)}return [0,1,2].map(i=>min(...out.map(v=>v[i])))}
for(let s=0;s<4;s++){let a=coreAlternative(s);T0[s]=min(T0[s],a[0]);E0[s]=min(E0[s],a[1]);O0[s]=min(O0[s],a[2]);console.log('core alt',s,a.map(fp),'chosen',[T0[s],E0[s],O0[s]].map(fp))}
function aggregate(n,s){let orders=[Array.from({length:n},(_,i)=>i),Array.from({length:n},(_,i)=>n-1-i),Array.from({length:n},(_,i)=>i).sort((a,b)=>G[a].e[s]>G[b].e[s]?-1:1),Array.from({length:n},(_,i)=>i).sort((a,b)=>G[a].e[s]<G[b].e[s]?-1:1)];let arr=[];for(let base of [core,packedCore])for(let ord of orders){let a=[T0[s],E0[s],O0[s]],prev=[];for(let i of ord){a=step(a,G[i],prev,s,base);prev.push(G[i])}arr.push(a)}return [0,1,2].map(j=>min(...arr.map(v=>v[j])))}
if(process.argv.includes("--middle")){let e=[".003189630522",".004732661603",".004714992519",".003355186906"].map(P),o=e.map((v,s)=>min(rt(v),P([".033566460627",".065163647221",".064624536652",".034327831569"][s])));G.push({name:"simple20plus-LP",e,o,t:e.map((v,i)=>mul(v,o[i]))})}
for(let n=G.length;n<=G.length;n++){let out=Array.from({length:4},(_,s)=>aggregate(n,s));
const T=out.map(a=>a[0]),E=out.map(a=>a[1]),O=out.map(a=>a[2]),L=P(".1")*0n+1156195n*10n**24n,L3=L**3n,Ttot=sum(T.map((v,s)=>v*mult[s])),c=rt(sum(T.map((v,s)=>mul(v,O[s])*mult[s]))),eta=max(...O);function h3(H){return ce((Ttot+mul(H,rt(H))+3n*mul(c,rt(H))+3n*mul(eta,H))*Q**3n,L3)}
const th=P(".004585");let lo=0n,hi=Q/100n;if(h3(lo)<=th)while(hi-lo>Q/1000000000n){let m=(hi+lo)/2n;if(h3(m)<=th)lo=m;else hi=m}
console.log('groups',n);console.log('conditional E/T/O',JSON.stringify({E:E.map(String),T:T.map(String),O:O.map(String)}));console.log('h3',fp(h3(0n)),'residual',fp(lo),'ok',h3(0n)<=th)

// Core + an arbitrary residual confined to individual sector s (other sectors zero).
function calcSector(s,H){let oa=O[s],ea=E[s],ta=T[s],ob=rt(H),tb=mul(H,ob),x=geo(ea,H),p=min(mul(oa,x),mul(ob,ea),rt(mul(mul(oa,ta),H))),q=min(mul(ob,x),mul(oa,H),rt(mul(mul(ob,tb),ea)));for(let i=0;i<6;i++){p=min(p,geo(ta,q));q=min(q,geo(tb,p));}return ce((Ttot+mult[s]*(tb+3n*(p+q)))*Q**3n,L3)}
let sec=[];for(let s=0;s<4;s++){let lo=0n,hi=Q/10n;if(calcSector(s,0n)<=th)while(hi-lo>Q/1000000000n){let m=(hi+lo)/2n;if(calcSector(s,m)<=th)lo=m;else hi=m}sec.push(fp(lo));}console.log('sector-only residual HS² permissible per charge',sec);}
