// Exact positive scaled-integer arithmetic with later charged6/refined known bounds; conditional archived inputs.
console.log(JSON.stringify((function(){
const S=10n**40n;const d=x=>{let [a,b=""]=String(x).split(".");return BigInt((a||"0")+b)*10n**BigInt(40-b.length)};
const up=(a,b)=> (a+b-1n)/b,add=(...xs)=>xs.reduce((x,y)=>x+y,0n),mul=(a,b)=>up(a*b,S),pow=(a,n)=>{let r=S;while(n--)r=mul(r,a);return r},isqrt=n=>{if(n<2n)return n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){let y=(x+n/x)>>1n;if(y>=x)return x;x=y}},sqrt=a=>{let n=a*S,q=isqrt(n);return q*q===n?q:q+1n},root4=a=>sqrt(sqrt(a)),sq=a=>mul(a,a),m=(a,b)=>mul(a,BigInt(b)*S),A=(b,t)=>{if(!b)throw Error(t)},out={};
let s=d(".000768242"),c=d(".00518"),EL=d(".002533"),EO=d(".001447"),EOL=d(".000613"),EQ=d(".0000136"),ELQ=d(".000025");
let A2=m(s,382);A(A2<d(".293469"),"A2");
let aL=mul(s,add(m(EL,190),m(mul(c,sqrt(EL)),192))),aO=mul(s,add(m(EOL,190),m(mul(c,sqrt(EO)),192))),linself=mul(pow(s,2),add(m(EL,190**2),m(mul(c,sqrt(EL)),2*190*192),m(pow(c,2),192**2)));
A(aL<d(".000408187")&&aO<d(".000118542")&&linself<d(".000065779"),"elementary linear");
let crossL=sq(add(sqrt(aL),sqrt(ELQ))),crossO=sq(add(sqrt(aO),root4(mul(EO,EQ)))),self=sq(add(sqrt(linself),m(mul(sqrt(A2),sqrt(ELQ)),2),sqrt(EQ)));
A(crossL<d(".00063523")&&crossO<d(".00051674")&&self<d(".00029638"),"elementary raw");
let d2=d(".013076"),cross=sq(add(sqrt(add(crossL,crossO)),sqrt(mul(d2,add(EO,EOL))))),fullself=sq(add(sqrt(self),mul(d2,sqrt(EO)),m(sqrt(mul(d2,crossO)),2)));
A(cross<d(".001532")&&fullself<d(".000525"),"elementary recoupled");
A(add(d(".006065"),m(d(".001532"),2),d(".000525"))<d(".009655"),"base elementary");
let neutralBase=add(d(".005147"),m(d(".001532"),2),d(".000525"));A(neutralBase<=d(".008736"),"neutralBase");
let r=d(".2402"),r12=pow(r,12),r16=pow(r,16),EQw=mul(r16,sqrt(mul(d("440438"),d("4110")))),EWQ=mul(r12,d("72"));A(EQw<d(".000005225")&&EWQ<d(".000002656"),"PW moments");
let EW=d(".00021956"),E6=d(".000036"),EH=d(".000001"),EOw=sq(add(sqrt(E6),sqrt(EH))),EOW=add(d(".000021667"),sqrt(mul(EH,EW))),EKw=add(EW,m(EOW,2),EOw);
A(EOw<=d(".000049")&&EOW<d(".00003649")&&EKw<d(".000342"),"charged known");
let a2w=m(s,192),cw=sq(add(sqrt(mul(a2w,EW)),sqrt(EWQ))),co=sq(add(sqrt(mul(a2w,EOW)),root4(mul(EOw,EQw)))),p=sq(add(mul(a2w,sqrt(EW)),m(sqrt(mul(a2w,EWQ)),2),sqrt(EQw)));
let cfull=sq(add(sqrt(add(cw,co)),sqrt(mul(d2,add(EOw,EOW))))),sfull=sq(add(sqrt(p),mul(d2,sqrt(EOw)),m(sqrt(mul(d2,co)),2))),pwinc=add(m(cfull,2),sfull);
A(pwinc<d(".00028292"),"PW inc");
let ww0=up(mul(r16,d("36990")),4n),wwd=mul(r16,d("4110"));
A(ww0<d(".000001136")&&wwd<d(".000000505"),"WW caps");
let er0=sq(add(sqrt(d(".000016571")),sqrt(d(".000001136")))),inc0=add(m(sqrt(mul(d(".008736"),er0)),2),er0);
let inc1=add(m(sqrt(mul(d(".000625"),d(".000000207"))),2),d(".000000207"));
let er2=sq(add(sqrt(d(".000000505")),sqrt(d(".000000027")))),inc2=add(m(sqrt(mul(d(".000001"),er2)),2),er2);
A(inc0<d(".0009867")&&inc1<d(".00002296")&&inc2<d(".000002517"),"sector updates");
let total=add(d(".009655"),m(d(".00028292"),3),d(".0009867"),m(d(".00002296"),3),m(d(".000002517"),3));
A(total<d(".011568"),"total");
const show=a=>Number(a)/Number(S);
return {elementaryBound:.009655,neutralBase:show(neutralBase),PWincBound:.00028292,PWdirectCross:show(EWQ),WWsame:show(ww0),WWdiff:show(wwd),inc0:show(inc0),inc1:show(inc1),inc2:show(inc2),total:show(total),residualCap:(Math.sqrt(.0147)-Math.sqrt(show(total)))**2,status:"PASS conditional arithmetic"};

})(),null,2));

