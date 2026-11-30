import random, math, itertools


cout = [[5, 3, 4], [6, 7, 2]]     
offre = [8, 9]
demande = [4, 5, 8]

def cout_total(x):
    return sum(cout[i][j] * x[i][j] for i in range(2) for j in range(3))

def solution_initiale():
    o, d = offre[:], demande[:]
    x = [[0]*3 for _ in range(2)]
    i = j = 0
    while i < 2 and j < 3:
        q = min(o[i], d[j]); x[i][j] = q; o[i] -= q; d[j] -= q
        if o[i] == 0: i += 1
        else: j += 1
    return x

def voisins(x):
    for (i, k) in [(0, 1), (1, 0)]:
        for j in range(3):
            for l in range(3):
                if j != l and x[i][l] > 0 and x[k][j] > 0:
                    y = [r[:] for r in x]
                    y[i][j] += 1; y[k][l] += 1; y[i][l] -= 1; y[k][j] -= 1
                    yield y, (i, j, k, l)

def taboue_transport(iters=50, taille_tabou=5):
    x = solution_initiale(); best = x; fb = cout_total(x)
    tabou = []
    print("Initiale :", x, "cout =", fb)
    for it in range(iters):
        cand = [(cout_total(y), m, y) for y, m in voisins(x) if m not in tabou
                or cout_total(y) < fb]       
        if not cand: break
        c, m, x = min(cand, key=lambda t: t[0])
        tabou.append(m); tabou = tabou[-taille_tabou:]
        if c < fb: best, fb = x, c
    return best, fb


if __name__ == "__main__":
    print("=== Exercice 2 : taboue ===")
    x, c = taboue_transport()
    print("Solution :", x, " cout minimal =", c)