# Probleme du sac a dos resolu par essaim de particules binaire (PSO binaire)
# Chaque particule est un sac (liste de 0/1). Sa "vitesse" donne, pour chaque
# objet, une tendance a le prendre ; la sigmoide la transforme en probabilite.

import random
import math
import itertools

# ---------- Donnees ----------
poids = [12, 2, 1, 1, 4, 7, 3, 5]
valeurs = [4, 2, 1, 2, 10, 8, 5, 6]
capacite_sac = 15
nb_objets = len(poids)

# ---------- Parametres de l'algorithme ----------
nb_particules = 20
nb_iterations = 100
inertie = 0.7          # w  : poids de la vitesse precedente
coef_perso = 1.5       # c1 : attraction vers le meilleur sac de la particule
coef_groupe = 1.5      # c2 : attraction vers le meilleur sac de l'essaim


def poids_du_sac(sac):
    return sum(poids[i] * sac[i] for i in range(nb_objets))


def valeur_du_sac(sac):
    return sum(valeurs[i] * sac[i] for i in range(nb_objets))


def fitness(sac):
    """Valeur du sac, ou 0 si le sac depasse la capacite."""
    if poids_du_sac(sac) > capacite_sac:
        return 0
    return valeur_du_sac(sac)


def sigmoide(v):
    return 1 / (1 + math.exp(-v))


def pso_binaire():
    # positions : sacs aleatoires ; vitesses initiales nulles
    positions = [[random.randint(0, 1) for _ in range(nb_objets)]
                 for _ in range(nb_particules)]
    vitesses = [[0.0] * nb_objets for _ in range(nb_particules)]

    meilleur_perso = [p[:] for p in positions]        # meilleur sac de chaque particule
    meilleur_groupe = max(positions, key=fitness)[:]  # meilleur sac de l'essaim

    for iteration in range(1, nb_iterations + 1):
        for i in range(nb_particules):
            for j in range(nb_objets):
                r1, r2 = random.random(), random.random()

                # mise a jour de la vitesse
                vitesses[i][j] = (inertie * vitesses[i][j]
                                  + coef_perso * r1 * (meilleur_perso[i][j] - positions[i][j])
                                  + coef_groupe * r2 * (meilleur_groupe[j] - positions[i][j]))

                # nouvelle position : on prend l'objet avec probabilite sigmoide(v)
                if random.random() < sigmoide(vitesses[i][j]):
                    positions[i][j] = 1
                else:
                    positions[i][j] = 0

            # mise a jour des meilleurs sacs
            if fitness(positions[i]) > fitness(meilleur_perso[i]):
                meilleur_perso[i] = positions[i][:]
                if fitness(positions[i]) > fitness(meilleur_groupe):
                    meilleur_groupe = positions[i][:]

        if iteration % 20 == 0:
            print(f"iteration {iteration:3d} : meilleure valeur = {fitness(meilleur_groupe)}")

    return meilleur_groupe


if __name__ == "__main__":
    random.seed(3)
    sac = pso_binaire()
    print("\nObjets pris :", sac)
    print("Valeur :", fitness(sac), "| Poids :", poids_du_sac(sac), "/", capacite_sac)

    # verification : on teste les 2^8 = 256 combinaisons
    optimum = max(fitness(list(c)) for c in itertools.product([0, 1], repeat=nb_objets))
    print("Optimum exact (enumeration) :", optimum)
