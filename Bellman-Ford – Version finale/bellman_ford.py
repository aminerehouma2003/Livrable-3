import math
import sys

INFINI = math.inf


def lire_graphe(chemin_fichier):
    # renvoie la liste des noeuds (dans l'ordre du fichier) et la liste des aretes
    noeuds = []
    aretes = []
    with open(chemin_fichier, encoding="utf-8") as fichier:
        for ligne in fichier:
            morceaux = ligne.split()
            if len(morceaux) == 0:
                continue
            depart, arrivee, poids = morceaux
            for n in (depart, arrivee):
                if n not in noeuds:
                    noeuds.append(n)
            aretes.append((depart, arrivee, float(poids)))
    # TODO gerer les erreurs (fichier qui existe pas, ligne mal ecrite, poids pas un nombre)
    return noeuds, aretes


def bellman_ford(noeuds, aretes, source):
    distance = {n: INFINI for n in noeuds}
    predecesseur = {n: None for n in noeuds}
    distance[source] = 0

    # V - 1 tours de relaxation
    for _ in range(len(noeuds) - 1):
        for depart, arrivee, poids in aretes:
            if distance[depart] + poids < distance[arrivee]:
                distance[arrivee] = distance[depart] + poids
                predecesseur[arrivee] = depart

    # TODO tour en plus pour detecter un cycle negatif
    return distance, predecesseur


def main():
    if len(sys.argv) < 2:
        print("Utilisation : python3 bellman_ford.py fichier [source]")
        return
    noeuds, aretes = lire_graphe(sys.argv[1])
    source = sys.argv[2] if len(sys.argv) > 2 else noeuds[0]
    distance, predecesseur = bellman_ford(noeuds, aretes, source)

    # TODO afficher les chemins (remonter les predecesseurs)
    print("Plus courts chemins depuis le nœud", source, ":")
    for n in noeuds:
        if n != source:
            print("Vers", n, ": distance =", distance[n])


main()
