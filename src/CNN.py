from graph import Graph
from christophides import christophides
import networkx as nx
import numpy as np



def CNN(graph, start, verbose=True, afficher=True, afficher_christophides=False, verbose_christophides=False):
    '''
    Implémente l'algorithme CNN (Christophides Nearest Neighbor)
    '''

    chemin = christophides(graph, verbose=verbose_christophides, afficher=afficher_christophides)  # On execute l'algorithme de christophides sur le graphe sans bloquage

    i = chemin.index(start)  # On trouve l'index du sommet de départ
    tour_christophides = [chemin[j] for j in range(i, len(chemin))] + [chemin[j] for j in range(i)]  # On crée le tour en partant du sommet de départ
    tour_christophides.append(start)  # On ajoute le sommet de départ à la fin du tour pour obtenir un cycle
    
    U = set(range(len(chemin))) # Liste des sommets à visiter

    # Ensemble des arrêtes bloquées
    Eb = set()

    #Exploration 
    current = start # Sommet courant
    exploration = [start]  # Liste des sommets visités
    cout_exploration = 0
    
    for next_node in tour_christophides[1:]:

        # Apprentissage des arrêtes bloquées
        voisins_blocked = graph.get_voisins_blocked(current)
        for v in voisins_blocked:
            Eb.add((current, v))

        # Si l'arrête est bloquée, on continue le parcours sinon on prend le prochain sommet
        if graph.is_blocked(current, next_node):
            continue

        exploration.append(next_node)
        cout_exploration += graph.get_poids(current, next_node)
        U.remove(next_node)
        current = next_node

        # print(f"{current} -> {next_node}")

    # Si on ne fini pas au point de départ on revient sur ses pas
    # On remonte le parcours jusqu'a trouver une route directe entre un sommet du parcours et le point de depart
    if exploration[-1] != start:
        for precedent in reversed(exploration[:-1]):
            cout_exploration += graph.get_poids(exploration[-1], precedent)
            exploration.append(precedent)
            if not graph.is_blocked(precedent, start):
                cout_exploration += graph.get_poids(precedent, start)
                exploration.append(start)
                break

        if start in U:
            U.remove(start)

    if verbose:
        print("--"*20)
        print("Exploration selon l'algorithme de Christophides")
        print("Cycle de Christophides :", chemin)
        print("Sommet explorés:", exploration)
        print("Coût de l'exploration:", cout_exploration)
        print("Sommets à explorer:", U)
        print("Routes bloquées:", Eb)
        print("--"*20)

    if afficher:
        graph.print_chemin(exploration, "Exploration")


    # Si tout les sommets ont été explorés, on retourne le chemin et le coût
    if len(U) == 0:
        if verbose:
            print("--"*20)
            print("Tous les sommets ont été explorés")
            print("Chemin final:", exploration)
            print("Coût final:", cout_exploration)
            print("--"*20)
        return exploration, cout_exploration

    # Exploration de Us
    Us = U.copy()  # Liste des sommets à explorer
    Us.add(start)  # On ajoute le sommet de départ à la liste des sommets à explorer

    # On crée un graphe H avec les routes explorées
    H = Graph()
    for s in graph.nodes():
        H.add_node(s)
    for node in H.nodes():
        if node not in U:
            for v in graph.nodes():
                if v == node:
                    continue
                H.add_route(node, v, weight=graph.get_poids(node, v), blocked=graph.is_blocked(node, v))

    if afficher:
        H.print_graph("Graphe H")  # Affichage du graphe H

    # On créer le multigraphe G avec les sommets non explorés
    G = Graph()
    for s in Us:
        G.add_node(s)

    # On ajoute la route la moins chère entre celle du graphe initial et le shortest path de H
    for x in Us:
        for y in Us:
            if x == y:
                continue
            path, cost = shortest_path(H, x, y)
            poids = graph.get_poids(x, y)
            if cost < poids or graph.is_blocked(x, y): # Si la route est bloquée ou que le cout est plus petit
                G.add_route(x, y, weight=cost)
                G[x][y]['path'] = path
            else:
                G.add_route(x, y, weight=poids)
                G[x][y]['path'] = [x, y]

    if afficher:
        G.print_graph("Graphe G'")  # Affichage du graphe G
            

    chemin_Us, cout_Us = NN(G, start, Us)  # On utilise l'algorithme du plus proche voisin sur le graphe G'

    if verbose:
        print("--"*20)
        print("Exploration des sommets non explorés")
        print("Chemin:", chemin_Us)
        print("Coût de l'exploration:", cout_Us)
        print("--"*20)

    if afficher:
        graph.print_chemin(chemin_Us, "Exploration de Us")

    chemin_final = exploration + chemin_Us[1:]
    cout_final = cout_exploration + cout_Us

    if verbose:
        print("--"*20)
        print("Chemin final:", chemin_final)
        print("Coût final:", cout_final)
        print("--"*20)

    if afficher:
        graph.print_chemin(chemin_final, "Chemin final CNN")

    return chemin_final, cout_final


def shortest_path(graphe, x, y):
    '''
    Renvoie le plus court chemin entre 2 sommet et son cout
    On utilise l'algorithme de Dijkstra pour le calcul du plus court chemin
    '''
    # ON créer une copie du graphe H en retirant les routes bloquées 
    graphe_copy = graphe.copy()
    for u,v in graphe.list_blocked():
        graphe_copy.remove_edge(u,v)
    
    path = nx.dijkstra_path(graphe_copy, x, y, weight='weight')
    cost = nx.dijkstra_path_length(graphe_copy, x, y, weight='weight')

    return path, cost

def plus_proche_voisin(graphe, current, Us):
    '''
    Renvoie le plus proche voisin d'un sommet
    '''
    min_cost = float('inf')
    next_node = None

    for node in Us:
        if node == current:
            continue
        cost = graphe[current][node]['weight']  # Coût de l'arête entre current et node
        if cost < min_cost:
            min_cost = cost
            next_node = node

    path = graphe[current][next_node]['path']

    return next_node, path

def NN(graphe, start, Us):
    '''
    Implémente l'algorithme du plus proche voisin
    '''

    Us.remove(start)
    cout = 0
    current = start
    chemin = [current] 

    # Tant qu'il reste des sommets à explorer on utilise l'algo du plus proche voisin
    while Us:
        next_node, path = plus_proche_voisin(graphe, current, Us)
        # On remet le path dans le bon sens 
        if path[0] != current:
            path = path[::-1]
        chemin.extend(path[1:])
        cout += graphe.get_poids(current, next_node)
        Us.remove(next_node)
        current=next_node

    # On reviens au sommet de départ
    path = graphe[current][start]['path']
    # On remet le path dans le bon sens 
    if path[0] != current:
        path = path[::-1]
    chemin.extend(path[1:])
    cout += graphe.get_poids(current, start)

    return chemin, cout


# TESTS

# graph = Graph(size=5, k=0)

# graph.block_route(0, 1)
# graph.block_route(0, 2)
# graph.block_route(3,4)

# path, cout = CNN(graph, 0, True, True)


    