import random
from collections import defaultdict

pop = [3, 3, 5, 5, 5, 5, 7, 7]
f = lambda x: x ** 3

def proba_roulette(pop):
    total = sum(f(x) for x in pop)
    return [f(x) / total for x in pop]

def proba_rang(pop):
    ordre = sorted(range(len(pop)), key=lambda i: f(pop[i]))
    rang = [0] * len(pop)
    for r, i in enumerate(ordre, start=1):
        rang[i] = r
    S = sum(rang)                       # n(n+1)/2
    return [r / S for r in rang]

def par_valeur(pop, probas):
    d = defaultdict(float)
    for x, p in zip(pop, probas):
        d[x] += p
    return dict(d)

def selection_roulette(pop):
    p = proba_roulette(pop)
    r = random.random()                 # tirage dans [0,1)
    cumul = 0.0
    for x, px in zip(pop, p):
        cumul += px
        if r <= cumul:
            return x
    return pop[-1]

def selection_rang(pop):
    p = proba_rang(pop)
    r = random.random()
    cumul = 0.0
    for x, px in zip(pop, p):
        cumul += px
        if r <= cumul:
            return x
    return pop[-1]

def bin4(x): return format(x, "04b")

def croisement(a, b, point):
    A, B = bin4(a), bin4(b)
    return A[:point] + B[point:], B[:point] + A[point:]

def mutation_dernier_bit(s):
    return s[:-1] + ("1" if s[-1] == "0" else "0")

if __name__ == "__main__":
    pr, pg = proba_roulette(pop), proba_rang(pop)
    print("Roulette (par individu):", [round(p, 4) for p in pr])
    print("Roulette (par valeur)  :", {k: round(v, 4) for k, v in par_valeur(pop, pr).items()})
    print("Rang     (par individu):", [round(p, 4) for p in pg])
    print("Rang     (par valeur)  :", {k: round(v, 4) for k, v in par_valeur(pop, pg).items()})

    print("\nExemple de generation t+1 (mutation sur le 2e enfant de chaque couple)")
    couples = [(5, 7, 2), (7, 7, 2), (5, 5, 2), (3, 5, 2)]   # (parent1, parent2, point)
    nouvelle = []
    for a, b, pt in couples:
        c1, c2 = croisement(a, b, pt)
        c2m = mutation_dernier_bit(c2)
        print(f"  {bin4(a)} x {bin4(b)} (point {pt}) -> {c1}, {c2} -> mutation -> {c1}, {c2m}")
        nouvelle += [int(c1, 2), int(c2m, 2)]
    print("Generation t+1 :", nouvelle)

    possibles = set()
    for a in (3, 5, 7):
        for b in (3, 5, 7):
            for pt in (1, 2, 3):
                possibles |= {int(c, 2) for c in croisement(a, b, pt)}
    print("\nApres croisement seul :", sorted(possibles))
    print("Apres mutation du dernier bit :", sorted(int(mutation_dernier_bit(bin4(x)), 2) for x in possibles))