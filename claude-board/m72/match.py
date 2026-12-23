import subprocess,numpy as np,sys
FA='/home/claude/m71/fa'
def F(bF,bA,L=8,seed=[100]):
    seed[0]+=1
    out=subprocess.run([FA,str(L),'%.5f'%bF,'%.5f'%bA,'300','700',str(seed[0]),'0'],capture_output=True,text=True).stdout.split('\n')
    d=np.array([[float(x) for x in l.split()[1:3]] for l in out if l.strip()])
    return d.mean(0)
def solve(c,a,x0):
    x=np.array(x0,float)
    for it in range(7):
        f=F(*x); r=f-np.array([c,a])
        if np.max(abs(r))<1.5e-3: break
        h=0.08; J=np.column_stack([(F(x[0]+h,x[1])-F(x[0]-h,x[1]))/(2*h),(F(x[0],x[1]+h)-F(x[0],x[1]-h))/(2*h)])
        x=x-np.linalg.solve(J,r)*0.8
    return x,F(*x)
targets=[('2.3 k0',0.6023,0.2739,(2.3,0)),('2.5 k0',0.6520,0.3297,(2.5,0)),('2.5 k1',0.5757,0.2437,(2.2,0)),('2.3 k1',0.4486,0.1411,(1.8,0)),
 ('2.5 k2',0.3921,0.1003,(1.6,0)),('2.3 k2',0.1776,0.0236,(0.75,0))]
for name,c,a,x0 in targets[int(sys.argv[1])::2]:
    x,f=solve(c,a,x0); print(name,'target c=%.4f a=%.4f -> bF=%.3f bA=%.3f (model c=%.4f a=%.4f)'%(c,a,x[0],x[1],f[0],f[1]),flush=True)
