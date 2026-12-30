# D48 analysis: per (beta, bc) mean <Re U_p> per depth bin over batches and seeds (batch-means errors, first 2 batches dropped);
# differences to cold; spread over boundaries per depth.
import glob, re, math, collections, sys
data=collections.defaultdict(list); bins={}
for f in sorted(glob.glob('raw/r_*.txt')):
    m=re.match(r'raw/r_([\d.]+)_(.+)_(\d+)\.txt$',f); b,bc,s=m.group(1),m.group(2),m.group(3)
    for line in open(f):
        if line.startswith('BINS'): bins=[int(x.split(':')[0]) for x in line.split()[1:]]; cnt=[int(x.split(':')[1]) for x in line.split()[1:]]
        if line.startswith('B '):
            v=line.split(); 
            if int(v[1])<2: continue
            data[(b,bc)].append([float(x) for x in v[2:]])
def ms(rows,k):
    x=[r[k] for r in rows]; n=len(x); mu=sum(x)/n; var=sum((y-mu)**2 for y in x)/(n-1) if n>1 else float('nan'); return mu, math.sqrt(var/n)
betas=sorted(set(k[0] for k in data)); bcs=['cold','coldG','hot','vortex','naflux1.5708','flux3.14159']
print("depth bins (doubled units):",bins)
for b in betas:
    print(f"\nbeta {b}  (batches per bc: {[len(data[(b,c)]) for c in bcs]})")
    print("bin  " + "  ".join(f"{c[:8]:>17s}" for c in bcs))
    for k in range(len(bins)):
        row=[]
        for c in bcs:
            if not data[(b,c)]: row.append(" "*17); continue
            mu,e=ms(data[(b,c)],k); row.append(f"{mu:.5f}({e*1e5:4.0f})")
        print(f"{bins[k]:3d}  "+"  ".join(row))
    print("diff to cold, in units of its error (z), and spread max-min over the non-control boundaries:")
    for k in range(len(bins)):
        if not data[(b,'cold')]: continue
        m0,e0=ms(data[(b,'cold')],k); out=[]; vals=[]
        for c in bcs[1:]:
            if not data[(b,c)]: out.append("     "); continue
            mu,e=ms(data[(b,c)],k); dz=(mu-m0)/math.hypot(e,e0); out.append(f"{mu-m0:+.5f}({dz:+5.1f})");
            if c!='coldG': vals.append((mu,e))
        vals.append((m0,e0))
        sp=max(v[0] for v in vals)-min(v[0] for v in vals); spe=max(v[1] for v in vals)*math.sqrt(2)
        print(f"{bins[k]:3d}  "+"  ".join(out)+f"   spread {sp:.5f} (noise ~{spe:.5f})")

# decay rates: weighted LS fit of log|diff to cold| vs depth (lattice units = bin/2) over bins where |diff| > 4 sigma, bins >= 3
print("\nDecay of |<P>_bc - <P>_cold| with depth (fit over bins >= 3 with z > 4; rate per lattice unit):")
for b in betas:
    for c in ['hot','naflux1.5708','flux3.14159']:
        if not data[(b,c)] or not data[(b,'cold')]: continue
        pts=[]
        for k in range(len(bins)):
            if bins[k]<3: continue
            m0,e0=ms(data[(b,'cold')],k); mu,e=ms(data[(b,c)],k); dd=abs(mu-m0); ee=math.hypot(e,e0)
            if dd>4*ee: pts.append((bins[k]/2, math.log(dd), ee/dd))
        if len(pts)>=2:
            W=[1/s**2 for _,_,s in pts]; X=[x for x,_,_ in pts]; Y=[y for _,y,_ in pts]; Sw=sum(W)
            xm=sum(w*x for w,x in zip(W,X))/Sw; ym=sum(w*y for w,y in zip(W,Y))/Sw
            sxx=sum(w*(x-xm)**2 for w,x in zip(W,X)); sxy=sum(w*(x-xm)*(y-ym) for w,x,y in zip(W,X,Y))
            sl=sxy/sxx; print(f"  beta {b} {c:13s}: rate {-sl:.2f} +- {1/math.sqrt(sxx):.2f} from depths {[x for x in X]}")
        else: print(f"  beta {b} {c:13s}: resolved at <= 1 depth >= 1.5 ({len(pts)} points)")
