import random, math , itertools

INF = 10**6
n = 8
d = [[INF]*n for _ in range(n)]
aretes = {(1,2):14,(1,3):15,(1,8):17,(2,3):13,(2,4):14,(2,5):20,(2,8):21,
          (3,4):11,(3,5):21,(3,6):17,(3,7):9,(3,8):9,(4,5):11,(4,6):10,
          (4,7):8,(4,8):20,(5,6):15,(5,7):18,(6,7):9,(7,8):13}
for (a, b), v in aretes.items():
    d[a-1][b-1] = d[b-1][a-1] = v

def longueur(t):
    return sum(d[t[i]][t[(i+1) % n]] for i in range(n))
def aff(t):
    return "-".join(str(v+1) for v in t) + "-" + str(t[0]+1)
def valide(t): return longueur(t) < INF

def taboue_tsp(iters=30, taille=5):
    s = list(range(n)); best = s[:]; fb = longueur(s); tabou = []
    print("Solution initiale", aff(s), "L =", fb)
    for it in range(1, iters+1):
        cand = []
        for i in range(1, n-1):
            for j in range(i+1, n):
                t = s[:i] + s[i:j+1][::-1] + s[j+1:]
                L = longueur(t)
                if L < INF and ((i, j) not in tabou or L < fb):
                    cand.append((L, (i, j), t))
        L, m, s = min(cand, key=lambda c: c[0])
        tabou.append(m); tabou = tabou[-taille:]
        if L < fb: best, fb = s[:], L
        print(f"  it {it:2d}: {aff(s)}  L={L}  meilleur={fb}")
    return best, fb

def recuit(T0=20, alpha=0.5, paliers=5, par_palier=20):
    s = list(range(n)); L = longueur(s); best, fb = s[:], L; T = T0
    for p in range(1, paliers+1):
        for _ in range(par_palier):
            i, j = sorted(random.sample(range(1, n), 2))
            t = s[:i] + s[i:j+1][::-1] + s[j+1:]
            Lt = longueur(t)
            if Lt >= INF: continue
            delta = Lt - L
            if delta <= 0 or random.random() < math.exp(-delta/T):
                s, L = t, Lt
                if L < fb: best, fb = s[:], L
        print(f"  palier {p}: T={T:.2f}  courante={aff(s)} L={L}  meilleur={fb}")
        T *= alpha                      # variation empirique : T <- 0.5*T
    return best, fb

def ox(p1, p2):
    a, b = sorted(random.sample(range(n), 2))
    enfant = [None]*n; enfant[a:b+1] = p1[a:b+1]
    reste = [g for g in p2 if g not in enfant]
    k = 0
    for i in range(n):
        if enfant[i] is None: enfant[i] = reste[k]; k += 1
    return enfant

def genetique(taille=30, gens=60, pm=0.2):
    def fit(t): return longueur(t)     # penalite INF pour aretes absentes
    pop = [random.sample(range(n), n) for _ in range(taille)]
    best = min(pop, key=fit)
    for g in range(gens):
        pop.sort(key=fit)
        nouvelle = pop[:2]                                    # elitisme
        while len(nouvelle) < taille:
            p1 = min(random.sample(pop, 3), key=fit)          # tournoi
            p2 = min(random.sample(pop, 3), key=fit)
            e = ox(p1, p2)
            if random.random() < pm:
                i, j = random.sample(range(n), 2); e[i], e[j] = e[j], e[i]
            nouvelle.append(e)
        pop = nouvelle
        c = min(pop, key=fit)
        if fit(c) < fit(best): best = c[:]
        if g % 10 == 0: print(f"  gen {g:2d}: meilleur L={fit(best)}")
    return best, fit(best)


if __name__ == "__main__":
    print("=== Exercice 3.1 : taboue ===")
    b, L = taboue_tsp(); print("=> ", aff(b), "L =", L)
    print("\n=== Exercice 3.2 : recuit simule ===")
    b, L = recuit(); print("=> ", aff(b), "L =", L)
    print("\n=== Exercice 3.3 : genetique ===")
    b, L = genetique(); print("=> ", aff(b), "L =", L)
    opt = min((longueur([0]+list(p)), p) for p in itertools.permutations(range(1, n)))
    print("\nOptimum exact (enumeration) L =", opt[0], aff([0]+list(opt[1])))