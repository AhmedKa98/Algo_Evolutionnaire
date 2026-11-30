import random

def selection_tournoi(pop, fitness, k=3, nb=None):
    """Pour chaque place : tirer k individus au hasard, garder le meilleur."""
    nb = nb or len(pop)
    nouvelle = []
    for _ in range(nb):
        candidats = random.sample(pop, k)
        nouvelle.append(max(candidats, key=fitness))
    return nouvelle

def selection_elitisme(pop, fitness, nb_elites=2):
    """Conserve directement les nb_elites meilleurs individus."""
    return sorted(pop, key=fitness, reverse=True)[:nb_elites]

def generation_suivante(pop, fitness, nb_elites=2, k=3):
    elites = selection_elitisme(pop, fitness, nb_elites)
    reste = selection_tournoi(pop, fitness, k, len(pop) - nb_elites)
    return elites + reste          

if __name__ == "__main__":
    random.seed(1)
    pop = [3, 3, 5, 5, 5, 5, 7, 7]
    fit = lambda x: x ** 3
    print("Tournoi (k=3)  :", selection_tournoi(pop, fit, 3))
    print("Elitisme (2)   :", selection_elitisme(pop, fit, 2))
    print("Mixte          :", generation_suivante(pop, fit))