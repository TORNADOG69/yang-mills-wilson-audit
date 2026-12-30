import math
def newton(t):
    x=t*k/(1+k)
    for _ in range(60):
        e=1e-4
        d1=dh(x,t); d2=(dh(x+e,t)-dh(x-e,t))/(2*e); x-=d1/d2
    return x
k=.7
q=lambda x:x+.4*x**2+.3*x**3+.2*x**4
dq=lambda x:1+.8*x+.9*x**2+.8*x**3
ddq=lambda x:.8+1.8*x+2.4*x*x
h=lambda x,t:x**2/2+.3*x**3+.4*x**4+.2*x**5+.5*x**6+k*(1-math.cos(q(x)-t))
dh=lambda x,t:x+.9*x*x+1.6*x**3+x**4+3*x**5+k*math.sin(q(x)-t)*dq(x)
d2h=lambda x,t:1+1.8*x+4.8*x*x+4*x**3+15*x**4+k*math.cos(q(x)-t)*dq(x)**2+k*math.sin(q(x)-t)*ddq(x)
def dd(F,e):  # 4th order, Richardson
    s=lambda e:(F(e)-2*F(0)+F(-e))/e**2
    return (4*s(e/2)-s(e))/3
g=lambda t:h(newton(t),t); l=lambda t:.5*math.log(d2h(newton(t),t))
a1=k/(1+k); a0=dd(l,.01)
print("a1",a1,dd(g,.02),"a0",a0)
for b in [50,200,800,3200]:
    L=min(13/math.sqrt(b),.95);n=20000
    Z=c=f1=f2=0
    for i in range(-n,n+1):
        x=L*i/n; w=math.exp(-b*h(x,0)); Q=q(x); f=k*b*math.sin(Q)
        Z+=w;c+=w*math.cos(Q);f1+=w*f;f2+=w*f*f
    s=k*b*c/Z-(f2/Z-(f1/Z)**2)
    r=s-b*a1-a0
    print(b,r,r*b,r*b**.5)
print("SU2 one link")
for b in [50,200,800,3200]:
    # radial: weight on S^3, H=b(1-u0)+k b(1-Sc(V*U)); at V=1: density e^{b(1+k)(cos a -1)} sin^2 a ; f=k b n.Im U
    B=b*(1+k); n=20000;L=min(math.pi,14/math.sqrt(B));Z=c=s2=0
    for i in range(1,n+1):
        a=L*i/n;w=math.exp(B*(math.cos(a)-1))*math.sin(a)**2
        Z+=w;c+=w*math.cos(a);s2+=w*math.sin(a)**2/3
    s=k*b*c/Z-(k*b)**2*s2/Z; r=s-b*k/(1+k)+1.5*k/(1+k)**2
    print(b,r,r*b)
