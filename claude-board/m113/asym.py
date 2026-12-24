"""M113: larger-n values of the free seeds (continuum trend). Run: python3 asym.py"""
from free_seed_k import seed
for model in ("maxwell","twist","cmax"):
    for k,ns in ((1,(12,16,24)),(2,(12,16)),(4,(8,10))):
        print(model, k, [(n, round(seed(model,n,k)[0],4)) for n in ns], flush=True)
