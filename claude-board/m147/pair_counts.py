"""M147 item 2b (own code): same-charge ordered pair counts sum_c N_A(c) N_B(c), from labels_dfs.out charge tallies."""
import re
N = {}
for line in open('labels_dfs.out'):
    m = re.match(r'D=(\d+) .*=([\d ]+)$', line.strip())
    if m: N[int(m.group(1))] = [int(x) for x in m.group(2).split()]
pc = lambda a, b: sum(x * y for x, y in zip(N[a], N[b]))
claims = {(10,4):14401395, (10,6):200754936, (10,8):4273992864, (10,10):70983730188,
          (9,3):935631, (9,5):11227572, (9,7):232972119, (9,9):3959361108}
for (a, b), c in claims.items():
    print(f"D{a}xD{b}: computed {pc(a,b):>14,}  claimed {c:>14,}  {'MATCH' if pc(a,b)==c else 'MISMATCH'}")
print("177795^2+3*114561^2 =", 177795**2 + 3*114561**2)
