# Probleme du voyageur de commerce (TSP) resolu par essaim de particules (PSO)
# Chaque particule est une liste de nombres reels (une valeur par ville).
# Pour obtenir un chemin, on trie les villes selon leur valeur : la ville
# qui a la plus petite valeur est visitee en premier ("random keys").

import random
import math
import itertools

# ---------- Parametres de l'algorithme ----------
nombre_particules = 30
nombre_iterations = 200
inertie = 0.7
coefficient_personnel = 1.5
coefficient_social = 1.5


def generer_villes(nombre_villes):
    """Villes placees au hasard dans un carre 100 x 100."""
    return [(random.randint(0, 100), random.randint(0, 100))
            for _ in range(nombre_villes)]


def distance(villes, depart, arrivee):
    dx = villes[depart][0] - villes[arrivee][0]
    dy = villes[depart][1] - villes[arrivee][1]
    return math.sqrt(dx ** 2 + dy ** 2)


def decodage(position):
    """Position (reels) -> chemin : on trie les villes par valeur croissante."""
    return sorted(range(len(position)), key=lambda ville: position[ville])


def longueur_chemin(villes, chemin):
    n = len(chemin)
    return sum(distance(villes, chemin[i], chemin[(i + 1) % n]) for i in range(n))


def longueur_position(villes, position):
    return longueur_chemin(villes, decodage(position))


def pso_tsp(villes):
    n = len(villes)

    # initialisation : positions aleatoires, vitesses nulles
    positions = [[random.random() for _ in range(n)] for _ in range(nombre_particules)]
    vitesses = [[0.0] * n for _ in range(nombre_particules)]

    meilleures_perso = [p[:] for p in positions]
    longueurs_perso = [longueur_position(villes, p) for p in positions]
    meilleure_globale = min(positions, key=lambda p: longueur_position(villes, p))[:]
    longueur_globale = longueur_position(villes, meilleure_globale)

    for iteration in range(1, nombre_iterations + 1):
        for k in range(nombre_particules):
            for d in range(n):
                r1, r2 = random.random(), random.random()

                # mise a jour de la vitesse : inertie + partie personnelle + partie sociale
                vitesses[k][d] = (inertie * vitesses[k][d]
                                  + coefficient_personnel * r1 * (meilleures_perso[k][d] - positions[k][d])
                                  + coefficient_social * r2 * (meilleure_globale[d] - positions[k][d]))

                # mise a jour de la position
                positions[k][d] += vitesses[k][d]

            # mise a jour des meilleures positions
            longueur = longueur_position(villes, positions[k])
            if longueur < longueurs_perso[k]:
                meilleures_perso[k] = positions[k][:]
                longueurs_perso[k] = longueur
                if longueur < longueur_globale:
                    meilleure_globale = positions[k][:]
                    longueur_globale = longueur

        if iteration % 50 == 0:
            print(f"iteration {iteration:3d} : meilleure longueur = {longueur_globale:.2f}")

    return decodage(meilleure_globale), longueur_globale


if __name__ == "__main__":
    random.seed(3)
    nombre_villes = int(input("donner le nombre de villes : "))
    villes = generer_villes(nombre_villes)

    chemin, longueur = pso_tsp(villes)
    print("\nmeilleur chemin :", chemin)
    print("longueur :", round(longueur, 2))

    # verification par enumeration (seulement si peu de villes)
    if nombre_villes <= 9:
        optimum = min(longueur_chemin(villes, [0] + list(p))
                      for p in itertools.permutations(range(1, nombre_villes)))
        print("optimum exact (enumeration) :", round(optimum, 2))