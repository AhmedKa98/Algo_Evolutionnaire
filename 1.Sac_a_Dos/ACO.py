# Probleme du sac a dos resolu par colonie de fourmis (ACO)
# Chaque fourmi remplit le sac objet par objet, en choisissant au hasard
# parmi les objets qui rentrent encore, avec une preference pour ceux qui
# ont beaucoup de pheromone et un bon rapport valeur/poids.

import random
import itertools

# ---------- Donnees ----------
poids = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite_sac = 15
nb_objets = len(poids)

# ---------- Parametres de l'algorithme ----------
nb_fourmis = 10
nb_iterations = 50
alpha = 1          # poids de la pheromone dans le choix
beta = 2           # poids de la visibilite dans le choix
rho = 0.5          # taux d'evaporation
dose_depot = 100   # une solution de valeur V depose V / dose_depot

# visibilite : un objet est interessant si il vaut cher pour son poids
visibilite = [valeurs[i] / poids[i] for i in range(nb_objets)]


def construire_solution(pheromone):
    """Une fourmi construit un sac : retourne la liste des objets pris (0/1)."""
    sac = [0] * nb_objets
    place_restante = capacite_sac
    while True:
        # objets pas encore pris et qui tiennent dans la place restante
        possibles = [i for i in range(nb_objets)
                     if sac[i] == 0 and poids[i] <= place_restante]
        if not possibles:
            return sac
        attrait = [(pheromone[i] ** alpha) * (visibilite[i] ** beta)
                   for i in possibles]
        choix = random.choices(possibles, weights=attrait)[0]
        sac[choix] = 1
        place_restante -= poids[choix]


def valeur_du_sac(sac):
    return sum(valeurs[i] for i in range(nb_objets) if sac[i] == 1)


def poids_du_sac(sac):
    return sum(poids[i] for i in range(nb_objets) if sac[i] == 1)


def aco():
    pheromone = [1.0] * nb_objets
    meilleur_sac, meilleure_valeur = None, 0

    for iteration in range(1, nb_iterations + 1):
        # 1) chaque fourmi construit une solution
        solutions = []
        for _ in range(nb_fourmis):
            sac = construire_solution(pheromone)
            val = valeur_du_sac(sac)
            solutions.append((sac, val))
            if val > meilleure_valeur:
                meilleur_sac, meilleure_valeur = sac, val

        # 2) evaporation de la pheromone
        pheromone = [(1 - rho) * t for t in pheromone]

        # 3) depot : les objets des bonnes solutions sont renforces
        for sac, val in solutions:
            for i in range(nb_objets):
                if sac[i] == 1:
                    pheromone[i] += val / dose_depot

        if iteration % 10 == 0:
            print(f"iteration {iteration:2d} : meilleure valeur = {meilleure_valeur}")

    return meilleur_sac, meilleure_valeur


if __name__ == "__main__":
    random.seed(3)
    sac, val = aco()
    print("\nObjets pris :", sac)
    print("Valeur :", val, "| Poids :", poids_du_sac(sac), "/", capacite_sac)

    # verification : on teste les 2^8 = 256 combinaisons
    optimum = max(valeur_du_sac(c) for c in itertools.product([0, 1], repeat=nb_objets)
                  if poids_du_sac(c) <= capacite_sac)
    print("Optimum exact (enumeration) :", optimum)