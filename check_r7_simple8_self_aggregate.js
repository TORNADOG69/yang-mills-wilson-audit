// Exact integer replay of final row-unit totals, not low-label geometry enumeration.
// See simple8-four-stub-parity-reference and simple8-planar-reference-cross for generation.
const S=1000000000000n, ce=(a,b)=>(a+b-1n)/b, mp=(a,b)=>ce(a*b,S);
const P=(x)=>{let p=String(x).split(".");return BigInt(p[0])*S+BigInt((p[1]||"").padEnd(12,"0"))};
const A=(b,m)=>{if(!b)throw Error(m)};
let w=S;for(let i=0;i<16;i++)w=mp(w,P(".2402"));
const rows=[
[3072,"100","44489988123020"],[1536,"100","43399076879904"],[1536,"100","47579697478146"],[1536,"100","36967011833528"],
[1536,"100","51126519725417"],[3072,"100","40216861563208"],[3072,"100","48554890533879"],[1536,"100","47100587960722"],
[1536,"000","93484419994514"],[3072,"000","87656143000736"],[3072,"000","113263546170607"],[1536,"000","113514309277284"],
[768,"100","35164120571929"],[768,"100","46032221015817"],[768,"000","64395784373009"],[768,"000","91595111545553"],
[768,"100","52498916447654"],[384,"100","39508219101511"],[768,"000","97958884374732"],[384,"000","123498346144800"]];
let z={"000":0n,"100":0n};for(let [orb,k,v]of rows) z[k]+=BigInt(orb)*BigInt(v);
A(z["000"]===1177632129480700416n,"neutral nonplanar units");A(z["100"]===874630745258509440n,"charged nonplanar units");
let eN=mp(z["000"],w), eS=mp(z["100"],w);
A(eN<=P(".000144849"),"neutral nonplanar");A(eS<=P(".000107580"),"charged nonplanar");
const self={n:246270105124502784n,s:150578143074425088n,d:31261180826419200n};
const cross={n:249136050398710272n,s:226160072233239552n};
A(mp(self.n,w)<=P(".000030292"),"neutral planar");A(mp(self.s,w)<=P(".000018522"),"charged planar");A(mp(self.d,w)<=P(".000003846"),"double planar");
A(mp(cross.n,w)<=P(".000030644"),"neutral planar/nonplanar");A(mp(cross.s,w)<=P(".000027818"),"charged planar/nonplanar");
let N=eN+mp(self.n,w)+2n*mp(cross.n,w), Sg=eS+mp(self.s,w)+2n*mp(cross.s,w), D=mp(self.d,w);
A(N<=P(".000236429"),"neutral total");A(Sg<=P(".000181738"),"single total");A(D<=P(".000003846"),"double total");A(N+Sg+D<=P(".000422013"),"full simple8 self");
console.log({neutral:Number(N)/Number(S),single:Number(Sg)/Number(S),double:Number(D)/Number(S),total:Number(N+Sg+D)/Number(S),status:"PASS exact aggregate; not independent geometry verification"});
