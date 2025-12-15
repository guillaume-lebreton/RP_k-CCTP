from graph import Graph
import networkx as nx
import numpy as np

def christophides(graph, verbose=True, afficher=False):
    '''
    Implemente l'algorithmes des christophides
    '''

    if verbose:
        print("--"*20)
        print("Algorithme de christophides")

    #Etape 1: ACPM
    acpm = graph.acpm()

    if verbose:
        print("--"*20)
        print("ACPM:", acpm.edges())

    if afficher:
        acpm.print_graph("ACPM")

    #Etape 2: Sommets de degré impair
    sommets_impairs = acpm.sommet_impair()

    if verbose:
        print("--"*20)
        print("Sommets de degré impair:", sommets_impairs)

    #Etape 3: Couplage minimum des sommet de degré impair
    couplage = couplage_minimum(sommets_impairs, graph)
    if verbose:
        print("--"*20)
        print("Couplage minimum:", couplage)

    #Etape 4: Ajout des arêtes du couplage à l'arbre couvrant
    for i in range(len(couplage)):
        acpm.add_route(couplage[i][0], couplage[i][1], graph.get_poids(couplage[i][0], couplage[i][1]))

    if afficher:
        acpm.print_graph("Couplage")

    #Etape 5: Parcours Eulerien
    cycle = cycle_eulerien(acpm)
    if verbose:
        print("--"*20)
        print("cycle eulérien:", cycle)


    #Etape 6: Elimination des doublons
    chemin = eliminer_doublons(cycle)
    if verbose:
        print("--"*20)
        print("Chemin hamiltonien:", chemin)
        print("--"*20)

    return chemin

def couplage_minimum(sommets, graph):
    """
    Calcule le couplage parfait de poids minimum pour les sommets impairs avec l'utilisation de max_weight_matching.
    """

    # Créer un sous-graphe modifiable avec seulement les sommets impairs
    copy_graph = nx.Graph()
    for u in sommets:
        for v in sommets:
            if u != v and graph.has_edge(u, v) and not graph.is_blocked(u, v):
                poids = graph.get_poids(u, v)
                copy_graph.add_edge(u, v, weight=-poids)  # Inverser les poids pour le couplage maximum

    # Calculer le couplage parfait de poids maximum
    couplage = nx.max_weight_matching(copy_graph, maxcardinality=True)

    return list(couplage)


def cycle_eulerien(graph):
    """
    Renvoie un cycle eulérien du graphe.
    """
    # On créer une copie du graphe 
    graph_copy = graph.copy()

    # Initialiser le cycle
    cycle = []
    pile = [list(graph_copy.nodes)[0]]  # Commencer par un sommet arbitraire

    while pile:
        sommet = pile[-1]
        voisins = list(graph_copy.neighbors(sommet))  # Obtenir les voisins du sommet courant

        if voisins:
            voisin = voisins[0]
            pile.append(voisin)
            graph_copy.remove_edge(sommet, voisin)

        else:
            cycle.append(pile.pop()) # On ajoute le sommet à la fin du cycle et on le retire de la pile

    return cycle

def eliminer_doublons(cycle):
    """
    Elimine les doublons dans le parcours eulérien.
    """
    chemin = []
    for sommet in cycle:
        if sommet not in chemin:
            chemin.append(sommet)
    return chemin