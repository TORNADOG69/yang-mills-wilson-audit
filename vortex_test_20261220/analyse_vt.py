# Post-checks on vt.py outputs: (a) flux-sector part of om0 <= Hol (PROVED bound) on every row,
# (b) isotropy F_xy = F_ty at P = L1 = L1 cube-like rows, (c) P->inf fate vs om0 trend, (d) MP/SQ >= om0.
import re, glob, collections
rows, heads = [], {}
for fn in sorted(glob.glob('out_*x*.txt')) + ['out_girth2.txt']:
    for line in open(fn):
        if line.startswith('# L='):
            m = re.search(r'L=(\S+) beta=(\S+) .*m_s=(\S+) 2Etor=(\S+) Amin_sec0=(\S+) Amin_flux=(\S+) P->inf:(\S+)', line)
            heads[(m[1], float(m[2]))] = dict(m_s=float(m[3]), Etor2=float(m[4]), A0=float(m[5]), Af=float(m[6]), fate=m[7])
        elif line.startswith('L='):
            line = re.sub(r'P=\s+', 'P=', line); d = dict(re.findall(r'(\w+)=(\S+)', line)); d['L'] = line.split()[0][2:]
            d['beta'] = float(d['beta']); d['P'] = int(d['P'])
            sh = [float(x) for x in d['share'].split('/')]
            d['flux'] = float(d['om0']) * (1 - sh[0]); rows.append(d)
seen = set(); rows = [r for r in rows if not ((r['L'], r['beta'], r['P']) in seen or seen.add((r['L'], r['beta'], r['P'])))]
bad = [r for r in rows if r['flux'] > float(r['Hol']) * (1 + 1e-9)]
print(f"(a) rows {len(rows)}; flux part of om0 > Hol bound: {len(bad)}")
iso = [(r['L'], r['beta'], r['P'], r['Fty'], r['Fxy']) for r in rows if r['P'] == int(r['L'].split('x')[0])
       and r['L'].split('x')[0] != r['L'].split('x')[1] or (r['P'] == int(r['L'].split('x')[0]) == int(r['L'].split('x')[1]))]
mx = max(abs(float(a) - float(b)) / max(float(a), 1e-300) for _, _, _, a, b in iso) if iso else None
print(f"(b) isotropy rows (P = L_x, so (t,y) <-> (x,y) by t<->x): {len(iso)}, max rel |F_ty - F_xy| = {mx:.2e}")
viol = [r for r in rows if float(r['om0']) > float(r['MP']) * (1 + 1e-9) or (r['SQ'] != '-' and float(r['om0']) > float(r['SQ']) * (1 + 1e-9))]
print(f"(d) rows with om0 above MP or SQ: {len(viol)}")
by = collections.defaultdict(dict)
for r in rows: by[(r['L'], r['beta'])][r['P']] = r
print("(c) fate check: L beta m_s 2Etor A0 Aflux fate | om0 at P=20,40,60 | r1 at 60 | Fty at 60 | Fxy at 60")
agree = 0; tot = 0
for key in sorted(heads):
    h = heads[key]; d = by.get(key, {})
    if 40 in d and 60 in d:
        tot += 1; up = float(d[60]['om0']) > float(d[40]['om0'])
        agree += (up == (h['fate'] == 'om0->1'))
    oms = ' '.join(d[P]['om0'] if P in d else '-' for P in (20, 40, 60))
    print(f"{key[0]} {key[1]:.2f} {h['m_s']:.3f} {h['Etor2']:.3f} {h['A0']:.3f} {h['Af']:.3f} {h['fate']} | {oms} | "
          f"{d[60]['r1'] if 60 in d else '-'} | {d[60]['Fty'] if 60 in d else '-'} | {d[60]['Fxy'] if 60 in d else '-'}")
print(f"(c) om0 trend P=40->60 agrees with predicted fate in {agree}/{tot}")
