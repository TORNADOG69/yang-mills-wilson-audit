# B93 sheet observable: dW = <P_sheet>_thermal-ext - <P_sheet>_vortex-ext (B85 sign convention), same beta/mode/seed; runs2 = cond2, runs3 = cond3
import glob,re,math,collections,sys
for folder in ['runs2','runs3']:
    D=collections.defaultdict(dict)
    for f in glob.glob(folder+'/*.out'):
        m=re.match(folder+r'/b([\d.]+)_m(\d)_e(\d)_s(\d+)\.out',f); b,mo,e,s=m.group(1),int(m.group(2)),int(m.group(3)),int(m.group(4))
        for x in open(f):
            if x.startswith('sheet'): D[(b,mo,s)][e]=(float(x.split()[1]),float(x.split()[2]))
    for b in ['1.5','2.0','2.4']:
        for mo in [0,1,2,3]:
            ss=[k for k in D if k[0]==b and k[1]==mo and 0 in D[k] and 4 in D[k]]
            if not ss: continue
            d=[D[k][0][0]-D[k][4][0] for k in ss]; er=[math.hypot(D[k][0][1],D[k][4][1]) for k in ss]
            print(f"{folder} beta {b} mode {mo} ({len(ss)} seeds): sheet dW = {sum(d)/len(d):+.4f} ({math.sqrt(sum(x*x for x in er))/len(er):.4f})  per seed {[round(x,4) for x in d]}")
