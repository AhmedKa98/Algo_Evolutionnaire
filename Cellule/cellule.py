"""Cedule de maintenance de centrales electriques par algorithme genetique.
Selection : roue de loterie  |  Mutation : par inversion
"""
import random, itertools


CAPACITE   = [20, 15, 35, 40, 15, 15, 10]      
DEMANDE    = [80, 90, 65, 70]                   
NB_UNITES, NB_INTERV = len(CAPACITE), len(DEMANDE)
TOTAL      = sum(CAPACITE)                     

GENES_2_INTERV = ["1100", "0110", "0011"]       
GENES_1_INTERV = ["1000", "0100", "0010", "0001"]  
GENES = [GENES_2_INTERV] * 2 + [GENES_1_INTERV] * 5

def chromosome_aleatoire():
    return [random.choice(GENES[u]) for u in range(NB_UNITES)]

def reserves(chrom):
    res = []
    for t in range(NB_INTERV):
        perdue = sum(CAPACITE[u] for u in range(NB_UNITES) if chrom[u][t] == "1")
        res.append(TOTAL - perdue - DEMANDE[t])
    return res

def performance(chrom):
    return max(0, min(reserves(chrom)))

def selection_loterie(pop, perfs):
    total = sum(perfs)
    if total == 0:                              
        return random.choice(pop)
    r = random.uniform(0, total)                 
    cumul = 0.0
    for chrom, p in zip(pop, perfs):
        cumul += p                               
        if r <= cumul:
            return chrom
    return pop[-1]

def croisement(p1, p2):
    point = random.randint(1, NB_UNITES - 1)     # coupure entre deux genes
    return p1[:point] + p2[point:], p2[:point] + p1[point:]

def mutation_inversion(chrom, pm=0.15):
    """Pour chaque gene, avec proba pm, on inverse l'ordre de ses 4 bits
    (1100->0011, 0100->0010, ...). Le gene reste toujours valide."""
    nouveau = chrom[:]
    for u in range(NB_UNITES):
        if random.random() < pm:
            nouveau[u] = nouveau[u][::-1]
    return nouveau

def algorithme_genetique(taille=45, generations=60, pc=0.8, pm=0.15, elites=1):
    pop = [chromosome_aleatoire() for _ in range(taille)]
    historique = []
    for g in range(generations + 1):
        perfs = [performance(c) for c in pop]
        i_best = max(range(taille), key=lambda i: perfs[i])
        historique.append(perfs[i_best])
        if g % 10 == 0:
            print(f"  generation {g:3d} : meilleure performance = {perfs[i_best]} MW")
        if g == generations:
            break
        tries = sorted(zip(perfs, pop), key=lambda t: t[0], reverse=True)
        nouvelle = [c[:] for _, c in tries[:elites]]       # elitisme
        while len(nouvelle) < taille:
            a = selection_loterie(pop, perfs)
            b = selection_loterie(pop, perfs)
            if random.random() < pc:
                a, b = croisement(a, b)
            nouvelle += [mutation_inversion(a, pm), mutation_inversion(b, pm)]
        pop = nouvelle[:taille]
    perfs = [performance(c) for c in pop]
    meilleur = max(pop, key=performance)
    return meilleur, performance(meilleur), historique

def afficher(chrom):
    return " ".join(chrom)

if __name__ == "__main__":
    exemple = ["0110", "0011", "0001", "1000", "0100", "0010", "1000"]
    print("Exemple du cours :", afficher(exemple))
    print("  reserves =", reserves(exemple), "-> performance =", performance(exemple))

    p1 = ["0110", "0011", "0001", "1000", "0100", "0010", "1000"]
    p2 = ["1100", "0110", "0100", "0001", "0010", "1000", "0100"]
    print("\nCroisement (point apres le 4e gene) :")
    print("  rejeton 1 :", afficher(p1[:4] + p2[4:]))
    print("  rejeton 2 :", afficher(p2[:4] + p1[4:]))

    print("\nMutation par inversion du gene 2 :", p1[1], "->", p1[1][::-1])

    print("\nAlgorithme genetique :")
    best, perf, hist = algorithme_genetique()
    print("\nMeilleure cedule :", afficher(best))
    print("Reserves par intervalle :", reserves(best), "-> performance =", perf, "MW")
    for u in range(NB_UNITES):
        ints = [t + 1 for t in range(NB_INTERV) if best[u][t] == "1"]
        print(f"  Unite {u+1} ({CAPACITE[u]} MW) : maintenance aux intervalles {ints}")

    opt = max(performance(list(c)) for c in itertools.product(*GENES))
    print("\nOptimum exact (enumeration) =", opt, "MW")