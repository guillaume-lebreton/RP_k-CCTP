from graph import Graph
from christophides import christophides
import networkx as nx
import numpy as np
import matplotlib.pyplot as plt


def CR(graph, start, verbose=True, afficher=False, verbose_christophides=False, afficher_christophides=False):
    '''
    Implémente l'algorithme CR(routage cyclique)
    '''

    # Recuperation du parcours de l'algo des christophides
    chemin = christophides(graph, afficher=afficher_christophides, verbose=verbose_christophides) # On execute l'algorithme de christophides sur le graphe sans bloquage

    start_ind = chemin.index(start) # On trouve l'index du sommet de départ
    tour_christophides = [chemin[j] for j in range(start_ind, len(chemin))] + [chemin[j] for j in range(start_ind)] # On crée le tour en partant du sommet de départ

    V = set([start]) # Liste des sommets visités
    V2 = set(range(len(chemin))) - V # Liste des sommets à visiter

    # Initialisation de la liste des tours
    P = tour_christophides.copy()
    Pcr = []

    # Premiere itération
    current_tour = [start]
    current = start

    for next_node in P[1:]:
        '''
            Si l'arrête n'est pas bloquée on ajoute le sommet
            Sinon on passe au sommet suivant
        '''
        if graph.is_blocked(current, next_node):
            continue

        # print(f"{current} -> {next_node}")
        # print("Current:", current)
        # print("Next:", next_node)
        # print("V:", V)
        # print("V2:", V2)

        current_tour.append(next_node)
        V.add(next_node)
        if next_node in V2:
            V2.remove(next_node)
        else:
            print(f"Erreur: {next_node} n'est pas dans V2")
            print(f"V2:", V2)

        current = next_node

    Pcr.append(current_tour)

    if verbose:
        print("--"*20)
        print("Première itération:")
        print("P:", tour_christophides)
        print("Pcr:", current_tour)
        print("Sommets visités:", V)
        print("Sommets à visiter:", V2)
        print("--"*20)
    
    if afficher:
        graph.print_chemin(current_tour, "Première itération")
        
    # On initialise le tour final à P1
    tour_final = current_tour.copy()

    it = 1
    modif = True
    # On définit une varibale pour le sens de rotation True = sens horaire, False = sens anti-horaire
    Sens_Horaire = True

    while V2 and it < 10000:

        it +=1

        if current_tour[-1] != P[-1] or not modif:
            # Si le dernier sommet du tour ne correspond pas au dernier sommet de P ou que Vm+1=Vm
            Sens_Horaire = not Sens_Horaire # On inverse le sens de rotation
        
        # On calcule le P suivant
        ind = tour_christophides.index(current_tour[-1])
        if Sens_Horaire:
            P = [current_tour[-1]] + [s for s in tour_christophides[ind+1:] if s in V2] + [s for s in tour_christophides[:ind] if s in V2]
        else:
            P = [current_tour[-1]] + [s for s in tour_christophides[:ind] if s in V2][::-1] + [s for s in tour_christophides[ind+1:] if s in V2][::-1]


        s = P[0]
        current_tour = [s]
        current = s
        modif = False

        for next_node in P[1:]:
            '''
                Si l'arrête n'est pas bloquée on ajoute le sommet
                Sinon on cherche un raccourci interne
                Si on en trouve pas on passe au sommet suivant
            '''
            if graph.is_blocked(current, next_node):
                # Trouver un raccourci interne
                shortcut_found = False
                current_index = tour_christophides.index(current)
                next_index = tour_christophides.index(next_node)

                # Recupere indice des sommets possible pour le raccourci
                if Sens_Horaire:
                    # Parcours dans le sens horaire
                    if current_index < next_index:
                        indices = range(current_index + 1, next_index)
                    else:
                        indices = list(range(current_index + 1, len(tour_christophides))) + list(range(0, next_index))
                else:
                    # Parcours dans le sens anti-horaire
                    if current_index > next_index:
                        indices = range(current_index - 1, next_index, -1)
                    else:
                        indices = list(range(current_index - 1, -1, -1)) + list(range(len(tour_christophides) - 1, next_index, -1))

                # Test les différents sommet possible dans l'ordre
                for i in indices:
                    intermediate = tour_christophides[i]
                    if not graph.is_blocked(current, intermediate) and not graph.is_blocked(intermediate, next_node):
                        current_tour.append(intermediate)
                        shortcut_found = True
                        break
                    
                # Si on ne trouve pas de raccourci on passe au sommet suivant
                if not shortcut_found:
                    # print(f"{current} -> {next_node} est bloqué et aucun raccourci n'a été trouvé")
                    continue     

            modif = True
            current_tour.append(next_node)
            V.add(next_node)
            V2.remove(next_node)
            current = next_node

        if verbose:
            print("--"*20)
            print("Itération", it)
            print("P:", P)
            print("Pcr:", current_tour)
            print("Sommets visités:", V)
            print("Sommets à visiter:", V2)
            print("--"*20)

        if afficher:
            graph.print_chemin(current_tour, f"Itération {it}")

        tour_final += current_tour[1:] # On ajoute le tour courant au tour final

    if len(tour_final) < len(graph.nodes()):
        print("Erreur: le tour final ne contient pas tous les sommets")
        return None, None
    

    '''
    On reviens ensuite au point de départ
    '''

    arrive = False 

    # On calcule le P suivant
    current = current_tour[-1]
    P = [current, start]
    current_tour = [current]

    while not arrive and it < 10000:
        it +=1
        if graph.is_blocked(current, start):
            # Trouver un raccourci interne
            shortcut_found = False
            current_index = tour_christophides.index(current)  #start_index = 0 car on part du sommet start

            # Recupere les sommets possible pour le raccourci
            if Sens_Horaire:
                sommets = tour_christophides[current_index + 1:]
            else:
                sommets = tour_christophides[:current_index][::-1]

            # print("Sommets possible pour le raccourci:", sommets)

            # Test les différents sommet possible dans l'ordre
            for s in sommets:
                if not graph.is_blocked(current, s) and not graph.is_blocked(s, start):
                    current_tour.append(s)
                    shortcut_found = True
                    break
                    
                # Si on ne trouve pas de raccourci on inverse le sens de rotation
                if not shortcut_found:
                    Sens_Horaire = not Sens_Horaire
                    continue     

        arrive = True
        current_tour.append(start)

        if verbose:
            print("--"*20)
            print("Itération", it)
            print("Retour au point de départ")
            print("P:", P)
            print("Pcr:", current_tour)
            print("--"*20)

        if afficher:
            graph.print_chemin(current_tour, f"Itération {it}")
    
    tour_final += current_tour[1:]

    poids_final = graph.poids_parcours(tour_final)

    if verbose:
        print("--"*20)
        print("Tour final:", tour_final)
        print("Poids final:", poids_final)
        print("--"*20)

    if afficher:
        graph.print_chemin(tour_final, "Tour final")

    return tour_final, poids_final

# size = 10
# k = 8

# graph = Graph(size, k)

# # graph = Graph(5,0)
# # graph.add_route(0, 1, 1)
# # graph.add_route(0, 2, 2)
# # graph.add_route(0, 3, 3)
# # graph.add_route(0, 4, 4)
# # graph.add_route(1, 2, 1)
# # graph.add_route(1, 3, 3)
# # graph.add_route(1, 4, 4)
# # graph.add_route(2, 3, 3)
# # graph.add_route(2, 4, 4)
# # graph.add_route(3, 4, 4)

# # graph.block_route(0, 1)
# # graph.block_route(1, 2)
# # graph.block_route(2, 3)

# graph.print_graph("Graphe de test")

# print("--"*20)
# print(f"Test pour un graphe de {size} sommet et {k} route bloquées")
# # print(graph.list_blocked())
# print("--"*20)

# CR(graph, start=0)









