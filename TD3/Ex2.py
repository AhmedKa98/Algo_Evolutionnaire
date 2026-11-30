import random, math

A, B = 0.0, 10.0
PRECISION = 1                                  
f = lambda x: x ** 2 - 1                       

m = math.ceil(math.log2((B - A) * 10 ** PRECISION + 1))

def codage(x):
    return format(round((x - A) * 10 ** PRECISION), f"0{m}b")

def decodage(s):
    return A + int(s, 2) / 10 ** PRECISION

def adaptations(valeurs):
    fv = [f(x) for x in valeurs]
    fmax = max(fv)
    return [fmax - y + 1 for y in fv]

def roue_biaisee(individus, adapt, nb_tirages, tirages=None):
    n = len(individus)
    total = sum(adapt)                       
    cumul, c = [], 0.0
    for a in adapt:                            
        c += a / total
        cumul.append(c)
    choisis = []
    for k in range(nb_tirages):                
        r = tirages[k] if tirages else random.random()
        i = 0
        while i < n - 1 and r > cumul[i]:       
            i += 1
        choisis.append(individus[i])
    return choisis, cumul

if __name__ == "__main__":
    valeurs = [0.5, 1.2, 2.2, 6.5, 7.6, 9.9]
    print(f"Taille du codage : m = {m} bits")
    adapt = adaptations(valeurs)
    total = sum(adapt)
    print(f"{'x':>5} {'binaire':>8} {'f(x)':>8} {'adapt':>8} {'proba':>7}")
    for x, a in zip(valeurs, adapt):
        print(f"{x:>5} {codage(x):>8} {f(x):>8.2f} {a:>8.2f} {a/total:>7.3f}")

    tirages = [0.10, 0.45, 0.62, 0.80, 0.93, 0.99]
    choisis, cumul = roue_biaisee(valeurs, adapt, len(tirages), tirages)
    print("\nProbabilites cumulees :", [round(c, 3) for c in cumul])
    for r, x in zip(tirages, choisis):
        print(f"  r = {r:.2f} -> x = {x} ({codage(x)})")