# Probleme du voyageur de commerce (TSP) resolu par algorithme genetique
# Un individu est une permutation des villes (l'ordre de visite).
# Selection par roulette, croisement qui conserve l'ordre du 2e parent,
# mutation par echange de deux villes, elitisme sur les 2 meilleurs.

import random
import math
import itertools

# ---------- Parametres de l'algorithme ----------
taille_population = 50
nombre_generations = 200
probabilite_mutation = 0.1


def generer_villes(nombre_villes):
    """Villes placees au hasard dans un carre 100 x 100."""
    return [(random.randint(0, 100), random.randint(0, 100))
            for _ in range(nombre_villes)]


def distance(villes, depart, arrivee):
    """Distance euclidienne entre deux villes."""
    dx = villes[depart][0] - villes[arrivee][0]
    dy = villes[depart][1] - villes[arrivee][1]
    return math.sqrt(dx ** 2 + dy ** 2)


def longueur_chemin(villes, chemin):
    """Longueur du tour complet, avec retour a la premiere ville."""
    n = len(chemin)
    return sum(distance(villes, chemin[i], chemin[(i + 1) % n]) for i in range(n))


def fitness(villes, chemin):
    """Plus le chemin est court, plus la fitness est grande."""
    return 1 / longueur_chemin(villes, chemin)


def selection_roulette(population, liste_fitness):
    """Chaque individu occupe une part de la roue proportionnelle a sa fitness."""
    somme = sum(liste_fitness)
    if somme == 0:
        return random.choice(population)
    tirage = random.uniform(0, somme)          # on lance la bille
    cumul = 0
    for i in range(len(population)):
        cumul += liste_fitness[i]
        if cumul >= tirage:
            return population[i]
    return population[-1]


def croisement(parent1, parent2):
    """Debut de parent1, puis les villes restantes dans l'ordre de parent2."""
    n = len(parent1)
    point = random.randint(1, n - 1)
    enfant = parent1[:point]
    for ville in parent2:
        if ville not in enfant:
            enfant.append(ville)
    return enfant


def mutation(chemin):
    """Echange de deux villes tirees au hasard."""
    i, j = random.sample(range(len(chemin)), 2)
    chemin[i], chemin[j] = chemin[j], chemin[i]


def algorithme_genetique(villes):
    n = len(villes)
    population = [random.sample(range(n), n) for _ in range(taille_population)]

    for generation in range(1, nombre_generations + 1):
        # on calcule la fitness une seule fois par generation, on trie du meilleur au pire
        population.sort(key=lambda chemin: -fitness(villes, chemin))
        liste_fitness = [fitness(villes, chemin) for chemin in population]

        # elitisme : les 2 meilleurs passent directement a la generation suivante
        nouvelle_population = [population[0][:], population[1][:]]
        while len(nouvelle_population) < taille_population:
            parent1 = selection_roulette(population, liste_fitness)
            parent2 = selection_roulette(population, liste_fitness)
            enfant = croisement(parent1, parent2)
            if random.random() < probabilite_mutation:
                mutation(enfant)
            nouvelle_population.append(enfant)
        population = nouvelle_population

        if generation % 50 == 0:
            meilleur_actuel = max(population, key=lambda c: fitness(villes, c))
            print(f"generation {generation:3d} : meilleure longueur = "
                  f"{longueur_chemin(villes, meilleur_actuel):.2f}")

    return max(population, key=lambda c: fitness(villes, c))


if __name__ == "__main__":
    random.seed(3)
    nombre_villes = int(input("donner le nombre de villes : "))
    villes = generer_villes(nombre_villes)

    chemin = algorithme_genetique(villes)
    print("\nmeilleur chemin :", chemin)
    print("longueur :", round(longueur_chemin(villes, chemin), 2))

    # verification par enumeration (seulement si peu de villes)
    if nombre_villes <= 9:
        optimum = min(longueur_chemin(villes, [0] + list(p))
                      for p in itertools.permutations(range(1, nombre_villes)))
        print("optimum exact (enumeration) :", round(optimum, 2))
