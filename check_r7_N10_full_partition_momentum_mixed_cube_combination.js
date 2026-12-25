
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),sum=x=>x.reduce((a,b)=>a+b,0n),min=(...a)=>a.reduce((x,y)=>x<y?x:y);
function rt(x){if(!x)return 0n;let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){let m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m;}return h}
const geo=(a,b)=>rt(mul(a,b)),P=s=>{let[a,b=""]=String(s).split(".");return BigInt(a||"0")*Q+BigInt((b+"0".repeat(30)).slice(0,30))},Z=s=>BigInt(s)*10n**6n;
const B={"XC":[["89627139577226954112","109872783021318598272","78156298920705696768","208982609916475576704","303844262657128198272"],["11775493528991484160","14508924444847947136","29965098277864164352","28754097304508317440","70036033583575156352"],["0","0","1789729996680827392","1794651637717477120","2610567540557911296"],["0","0","0","0","0"]],"typed":["46723118129246843262","3398155236702750493","27077896574442496","0"]},H={"EH":["36247137115990538523","2046562977067050240","44615708292892800","0"],"OH":["6020559535125496832081","1430581342345499150192","211224308006661013656","0"],"XB":["41551790931612391680","5947343209446945920","306748158695126272","0"],"PB":["151028294499156864","15173016626871168","385960655961344","0"],"EC":["735582245577098757016","56344100471632754742","534541456312336000","0"],"pc":["49815010209950616159","1281452779550809015","1831516988899328","0"],"qc":["2566406049223478100","50728156512560975","112908149210446","0"]};
const EB=[".000071056408",".000037110945",".000006585301","0"].map(P),OB=[".002757945",".002551226",".001258233","0"].map(P),EA=[".021270348",".002290731",".0000462","0"].map(P),OA=[".070803",".024787",".004795","0"].map(P);
const oldE=[".000234933",".000061468",".000008932","0"].map(P),oldO=[".015327525",".007840154",".002988646","0"].map(P);
function triple(cij,cik,cjk,oi,oj,ok){return min(mul(geo(cij,cik),min(rt(cjk),geo(oj,ok))),mul(geo(cij,cjk),min(rt(cik),geo(oi,ok))),mul(geo(cik,cjk),min(rt(cij),geo(oi,oj))));}
let out=[];
for(let s=0;s<4;s++){
 let eb=EB[s],ob=OB[s],eh=Z(H.EH[s]),oh=min(Z(H.OH[s]),[P(".002581338"),P(".000524598"),P(".000079748"),0n][s]),tb=mul(eb,ob),th=mul(eh,oh),ea=EA[s],oa=OA[s],ta=mul(ea,oa),cbh=min(Z(H.XB[s]),geo(eb,eh)),pbh=min(Z(H.PB[s]),mul(ob,cbh),mul(oh,eb)),qbh=min(mul(oh,cbh),mul(ob,eh));
 for(let j=0;j<6;j++){pbh=min(pbh,geo(tb,qbh));qbh=min(qbh,geo(th,pbh));}
 let en=min(oldE[s],eb+eh+2n*cbh),on=min(oldO[s],ob+oh,rt(en)),tn=min(mul(on,en),tb+th+3n*(pbh+qbh));
 let cab=min(sum(B.XC[s].map(Z)),geo(ea,eb)),pab=min(Z(B.typed[s]),mul(oa,cab),mul(ob,ea)),qab=min(mul(ob,cab),mul(oa,eb));
 for(let j=0;j<6;j++){pab=min(pab,geo(ta,qab));qab=min(qab,geo(tb,pab));}
 let cah=min(Z(H.EC[s]),geo(ea,eh)),pah=min(Z(H.pc[s]),mul(oa,cah),mul(oh,ea)),qah=min(Z(H.qc[s]),mul(oh,cah),mul(oa,eh));
 for(let j=0;j<6;j++){pah=min(pah,geo(ta,qah));qah=min(qah,geo(th,pah));}
 let cn=min(cab+cah,geo(ea,en)),pn=min(pab+pah,mul(oa,cn),mul(on,ea)),cross=min(geo(qab,qah),triple(cab,cah,cbh,oa,ob,oh)),qn=min(qab+qah+2n*cross,mul(on,cn),mul(oa,en));
 for(let j=0;j<6;j++){pn=min(pn,geo(ta,qn));qn=min(qn,geo(tn,pn));}
 out.push({en,on,tn,cbh,pbh,qbh,cab,pab,qab,cah,pah,qah,cn,pn,qn,cross});}
console.log(JSON.stringify(out,(_,x)=>typeof x==="bigint"?String(x):x));


const caps={en:[".000190407127",".000051052195",".000007243414"],on:[".005339284",".003075825",".001337982"],tn:[".000000933232",".000000150631",".000000009521"],cn:[".001526065340",".000211383748",".000006729491"],pn:[".000096538129",".000004599869",".000000028910"],qn:[".000008148078",".000000641353",".000000008991"]};for(let k in caps){for(let s=0;s<3;s++)if(!(out[s][k]<P(caps[k][s])))throw Error("guard "+k+" "+s);if(out[3][k]!==0n)throw Error("triple charge");}console.log("N10 momentum mixed cube guards PASS");
