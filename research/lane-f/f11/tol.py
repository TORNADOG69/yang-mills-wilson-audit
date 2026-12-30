exec(open('close.py').read().split("for name")[0])
for up in(.26,.27,.28,.29,.30,.31,.32,.34,.36):
    q=0
    for k in range(1,400):
        if ok(1.0,{up:k*5e-5})[1]: q=k*5e-5
    print("u' %.2f tolerated q at beta=1: %.5f"%(up,q))
