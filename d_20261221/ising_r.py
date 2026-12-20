import sys
sys.path.insert(0, 'd_20261221')
from ising_D import run
for obs in ['sig', 'en']:
    for Kc in [0.3, 0.4407]:
        for s in [1, 2, 4, 8, 12]:
            d = run(8, Kc, s, s, obs)
            print(obs, ' '.join(f'{k}={v:.4g}' if isinstance(v, float) else f'{k}={v}' for k, v in d.items()), flush=True)
for Kc in [0.3, 0.4407, 0.6]:
    for N in [4, 8, 10]:
        d = run(N, Kc, 3, 3, 'en')
        print('en', ' '.join(f'{k}={v:.4g}' if isinstance(v, float) else f'{k}={v}' for k, v in d.items()), flush=True)
