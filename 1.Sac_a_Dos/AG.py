# Probleme du sac a dos resolu par algorithme genetique
# Un individu est un sac . On selectionne deux parents par
# roulette, on les croise en un point, puis on mute quelques bits.

import random
import itertools

# ---------- Donnees ----------
poids = [10, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite_sac = 15
nb_objets = len(poids)

# ---------- Parametres de l'algorithme ----------
taille_population = 20
nb_generations = 100
proba_croisement = 0.8
proba_mutation = 0.1       # probabilite de mutation, par bit


def poids_du_sac(sac):
    return sum(poids[i] * sac[i] for i in range(nb_objets))


def valeur_du_sac(sac):
    return sum(valeurs[i] * sac[i] for i in range(nb_objets))


def fitness(sac):
    """Valeur du sac, ou 0 si le sac depasse la capacite."""
    if poids_du_sac(sac) > capacite_sac:
        return 0
    return valeur_du_sac(sac)


def selection_roulette(population):
    """Chaque individu occupe une part de la roue proportionnelle a sa fitness."""
    total = sum(fitness(sac) for sac in population)
    r = random.uniform(0, total)           # on lance la bille
    cumul = 0
    for sac in population:
        cumul += fitness(sac)
        if cumul >= r:
            return sac
    return population[-1]


def croisement_un_point(parent1, parent2):
    point = random.randint(1, nb_objets - 1)
    enfant1 = parent1[:point] + parent2[point:]
    enfant2 = parent2[:point] + parent1[point:]
    return enfant1, enfant2


def mutation(sac):
    """Chaque bit est inverse avec la probabilite proba_mutation."""
    for i in range(nb_objets):
        if random.random() < proba_mutation:
            sac[i] = 1 - sac[i]


def algorithme_genetique():
    population = [[random.randint(0, 1) for _ in range(nb_objets)]
                  for _ in range(taille_population)]

    for generation in range(1, nb_generations + 1):
        nouvelle_population = []
        while len(nouvelle_population) < taille_population:
            parent1 = selection_roulette(population)
            parent2 = selection_roulette(population)

            if random.random() < proba_croisement:
                enfant1, enfant2 = croisement_un_point(parent1, parent2)
            else:
                enfant1, enfant2 = parent1[:], parent2[:]

            mutation(enfant1)
            mutation(enfant2)
            nouvelle_population += [enfant1, enfant2]
        population = nouvelle_population

        if generation % 20 == 0:
            meilleur_actuel = max(population, key=fitness)
            print(f"generation {generation:3d} : meilleure valeur = {fitness(meilleur_actuel)}")

    return max(population, key=fitness)


if __name__ == "__main__":
    random.seed(3)
    sac = algorithme_genetique()
    print("\nObjets pris :", sac)
    print("Valeur :", fitness(sac), "| Poids :", poids_du_sac(sac), "/", capacite_sac)

    # verification : on teste les 2^8 = 256 combinaisons
    optimum = max(fitness(list(c)) for c in itertools.product([0, 1], repeat=nb_objets))
    print("Optimum exact (enumeration) :", optimum)
