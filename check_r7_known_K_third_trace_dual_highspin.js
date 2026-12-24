// K sample covariance third-trace cap via actual disaggregation, outward fixed-point.
const Q=10n**30n,ce=(a,b)=>(a+b-1n)/b,mul=(a,b)=>ce(a*b,Q),min=(...x)=>x.reduce((a,b)=>a<b?a:b);
const P=x=>{let [a,b=""]=String(x).split(".");return BigInt(a||0)*Q+BigInt((b+"0".repeat(30)).slice(0,30))};
function rt(x){let l=0n,h=Q;while(h*h<x*Q)h*=2n;while(h-l>1n){const m=(h+l)/2n;if(m*m>=x*Q)h=m;else l=m}return h}
const sq=x=>mul(x,x), geo=(x,y)=>rt(mul(x,y)),pow=(x,n)=>{let y=Q;while(n--)y=mul(y,x);return y},r=P(".2402"),out=[];
for(let s=0;s<2;s++){
const l=s?ce(P(".000652"),3n):P(".00236"),h=P(s?".000036":".0013138"),R=P(s?".000046664":".000791124"),T=s?ce(P(".000155792897"),3n):P(".000155196914");
const E=[l,h,R,T], eta=[mul(pow(r,4),P(s?"4.43":"1.517")),mul(pow(r,6),P(s?"7.136":"71.12")),P(s?".009142":".016226"),rt(T)];
const a=P(s?".147503":".293469"),d=P(".013076"),q=P(s?".00000321":".00000665"),lh=P(s?".000021667":".0004942"),lq=P(s?".00000233":".0000081"),hq=geo(h,q);
const lp=sq(geo(a,l)+rt(lq)+geo(d,lh)),hp=sq(geo(a,lh)+rt(hq)+geo(d,h));
const f=P(s?".000000207":".000016571"),S=P(s?".000000000000075":".000000473"),W=P(s?"0":".000000867");
const lf=s?geo(l,f):P(".0000019"),hf=s?geo(h,f):P(".00003266"),lr=min(geo(l,R),lp+lf+geo(l,S)+geo(l,W)),hr=min(geo(h,R),hp+hf+geo(h,S)+geo(h,W));
const c=(i,j)=>i===j?E[i]:min(geo(E[i],E[j]),i+j===1?lh:(Math.min(i,j)===0&&Math.max(i,j)===2)?lr:(Math.min(i,j)===1&&Math.max(i,j)===2)?hr:Q);
const pair=(i,j)=>min(mul(eta[i],c(i,j)),mul(eta[j],E[i]));
let cube=0n;
for(let i=0;i<4;i++){cube+=mul(E[i],eta[i]);for(let j=i+1;j<4;j++){cube+=3n*(pair(i,j)+pair(j,i));for(let k=j+1;k<4;k++)cube+=6n*min(geo(pair(j,i),pair(k,i)),geo(pair(i,j),pair(k,j)),geo(pair(i,k),pair(j,k)),mul(eta[i],geo(E[j],E[k])),mul(eta[j],geo(E[i],E[k])),mul(eta[k],geo(E[i],E[j])),rt(mul(mul(c(i,j),c(i,k)),c(j,k))));}}
let e=0n;for(let i=0;i<4;i++)for(let j=0;j<4;j++)e+=c(i,j);
const B=E.map((x,i)=>E.map((y,j)=>i===j?eta[i]:min(rt(c(i,j)),geo(eta[i],eta[j]))));
const fp=x=>Number(x)/Number(Q);let v=eta.map(x=>Math.sqrt(fp(x)));
for(let k=0;k<32;k++){let w=B.map(row=>row.reduce((a,x,j)=>a+fp(x)*v[j],0)),ma=Math.max(...w);v=w.map(x=>Math.max(1e-20,x/ma));}
let z=v.map(x=>BigInt(Math.max(1,Math.ceil(x*1e12))));let capop=B.map((row,i)=>ce(row.reduce((a,x,j)=>a+x*z[j],0n),z[i])).reduce((a,b)=>a>b?a:b);let m0=eta.reduce((a,b)=>a+b,0n),op=min(capop,m0,rt(e));
console.log("NEW",s,"E",fp(e),"op",fp(op));
const cap=P(s?".000028100":".000321322");if(cube>=cap)throw Error("cap");out.push(cube);console.log(s,String(cube),Number(cube)/Number(Q),"PASS")
}
console.log("K double retain generic",String(mul(P(".000008509"),P(".004"))))
