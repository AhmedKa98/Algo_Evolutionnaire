# Probleme du voyageur de commerce (TSP) resolu par colonie de fourmis (ACO)
# Chaque fourmi construit un tour ville par ville. Elle prefere les villes
# proches (visibilite = 1/distance) et les aretes qui portent beaucoup de
# pheromone. Apres chaque iteration, la pheromone s'evapore puis les fourmis
# renforcent les aretes de leur chemin (plus le chemin est court, plus le depot est grand).

import random
import math
import itertools

# ---------- Parametres de l'algorithme ----------
nombre_fourmis = 20
nombre_iterations = 100
alpha = 1                  # importance de la pheromone
beta = 2                   # importance de la visibilite (1 / distance)
taux_evaporation = 0.5
quantite_pheromone = 100   # un chemin de longueur L depose quantite / L


def generer_villes(nombre_villes):
    """Villes placees au hasard dans un carre 100 x 100."""
    return [(random.randint(0, 100), random.randint(0, 100))
            for _ in range(nombre_villes)]


def distance(villes, depart, arrivee):
    dx = villes[depart][0] - villes[arrivee][0]
    dy = villes[depart][1] - villes[arrivee][1]
    # le 0.0001 evite une division par zero si deux villes sont au meme endroit
    return math.sqrt(dx ** 2 + dy ** 2) + 0.0001


def longueur_chemin(villes, chemin):
    n = len(chemin)
    return sum(distance(villes, chemin[i], chemin[(i + 1) % n]) for i in range(n))


def construire_chemin(villes, pheromone):
    """Une fourmi part d'une ville au hasard et visite toutes les autres."""
    n = len(villes)
    chemin = [random.randint(0, n - 1)]
    while len(chemin) < n:
        actuelle = chemin[-1]
        possibles = [v for v in range(n) if v not in chemin]
        # attrait de chaque ville : pheromone^alpha * (1/distance)^beta
        attrait = [pheromone[actuelle][v] ** alpha
                   * (1 / distance(villes, actuelle, v)) ** beta
                   for v in possibles]
        chemin.append(random.choices(possibles, weights=attrait)[0])
    return chemin


def aco_tsp(villes):
    n = len(villes)
    pheromone = [[1.0] * n for _ in range(n)]       # meme pheromone sur toutes les aretes
    meilleur_chemin, meilleure_longueur = [], float("inf")

    for iteration in range(1, nombre_iterations + 1):
        # 1) chaque fourmi construit un chemin
        chemins = []
        for _ in range(nombre_fourmis):
            chemin = construire_chemin(villes, pheromone)
            longueur = longueur_chemin(villes, chemin)
            chemins.append((chemin, longueur))
            if longueur < meilleure_longueur:
                meilleur_chemin, meilleure_longueur = chemin, longueur

        # 2) evaporation
        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - taux_evaporation)

        # 3) depot sur les aretes de chaque chemin
        for chemin, longueur in chemins:
            depot = quantite_pheromone / longueur
            for k in range(n):
                a, b = chemin[k], chemin[(k + 1) % n]
                pheromone[a][b] += depot
                pheromone[b][a] += depot

        if iteration % 25 == 0:
            print(f"iteration {iteration:3d} : meilleure longueur = {meilleure_longueur:.2f}")

    return meilleur_chemin, meilleure_longueur


if __name__ == "__main__":
    random.seed(3)
    nombre_villes = int(input("donner le nombre de villes : "))
    villes = generer_villes(nombre_villes)

    chemin, longueur = aco_tsp(villes)
    print("\nmeilleur chemin :", chemin)
    print("longueur :", round(longueur, 2))

    # verification par enumeration (seulement si peu de villes)
    if nombre_villes <= 9:
        optimum = min(longueur_chemin(villes, [0] + list(p))
                      for p in itertools.permutations(range(1, nombre_villes)))
        print("optimum exact (enumeration) :", round(optimum, 2))