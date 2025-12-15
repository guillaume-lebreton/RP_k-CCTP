from graph import Graph
from CR import CR
from CNN import CNN
from christophides import christophides

def demo(size, k, start, range_cout, afficher=True, verbose=True):
    '''
    Fonction de démonstration un graphe de taile size et de k arêtes bloquées.
    '''

    print("--"*20)
    print(f"Test pour un graphe de {size} sommet et {k} route bloquées")
    print("--"*20)

    # Création du graphe
    print("Création du graphe")
    graph = Graph(size, k, range_cout)
    if size < 25:
        graph.print_graph("Graphe initial")
    else:
        print("Graphe initial trop grand pour l'affichage")
    print("--"*20)

    # Algorithme de christophides
    chemin = christophides(graph, afficher=afficher, verbose=verbose)
    start_ind = chemin.index(start) # On trouve l'index du sommet de départ
    tour_christophides = [chemin[j] for j in range(start_ind, len(chemin))] + [chemin[j] for j in range(start_ind+1)]
    cout_christophides = graph.poids_parcours(tour_christophides)

    if verbose:
        print("Tour de christophides:", tour_christophides)
        print("Coût de christophides:", cout_christophides)
        print("--"*20)

    # Algorithme de CR
    print("--"*20)
    print("Algorithme de CR")
    tour_CR, cout_CR = CR(graph, start=start, verbose=verbose, afficher=afficher)

    # Algorithme de CNN
    print("--"*20)
    print("Algorithme de CNN")
    tour_CNN, cout_CNN = CNN(graph, start=start, verbose=verbose, afficher=afficher)

    # TSP a posteriori
    print("--"*20)
    print("TSP a posteriori")
    tsp_path, tsp_cost = graph.tsp_optimal()
    if afficher:
        graph.print_chemin(tsp_path, "TSP optimal")

    # Affichage des résultats
    print("--"*20)
    print("-"*15,"Résultat","-"*15)
    print("--"*20)
    print("Tour de christophides:", tour_christophides)
    print("Coût de christophides:", cout_christophides)
    print("--"*20)
    print("Tour de CR:", tour_CR)
    print("Taille du chemin:", len(tour_CR))
    print("Coût de CR:", cout_CR)
    print("--"*20)
    print("Tour de CNN:", tour_CNN)
    print("Taille du chemin:", len(tour_CNN))
    print("Coût de CNN:", cout_CNN)
    print("--"*20)
    print("Tour optimal:", tsp_path)
    print("Taille du chemin:", len(tsp_path))
    print("Coût optimal:", tsp_cost)
    print("--"*20)
    print("Rapport de compétitivité CR:", round(cout_CR / tsp_cost, 2))
    print("Rapport de compétitivité CNN:", round(cout_CNN / tsp_cost, 2))
    print("--"*20)

    # Affichage des chemin dans le graphe
    if size < 25:
        graph.print_chemin(tour_christophides, "Christophides")
        graph.print_chemin(tour_CR, "CR")
        graph.print_chemin(tour_CNN, "CNN")
        graph.print_chemin(tsp_path, "TSP optimal")
    else:
        print("Graphe trop grand pour l'affichage des chemins")
        print("Pour afficher les chemins, il faut un graphe de taille inférieure à 25")

    print("--"*20)
    print("Fin de la démonstration")
    print("--"*20)
    


if __name__ == "__main__":
    print("Bienvenue dans la démonstration de l'algorithme CR et CNN !")

    # Demande de la taille du graphe
    while True:
        try:
            size = int(input("Entrez la taille du graphe (nombre de sommets) : "))
            if size <= 1:
                print("La taille du graphe doit être un entier positif supérieur à 1.")
                continue
            break
        except ValueError:
            print("Veuillez entrer un entier valide.")

    # Demande l'interval du cout des routes
    while True:
        try:
            range_route = int(input("Entrez le maximum de coût d'une route : "))
            if range_route <= 5:
                print("La taille du graphe doit être un entier positif supérieur ou égal à 5.")
                continue
            break
        except ValueError:
            print("Veuillez entrer un entier valide.")

    # Demande du nombre d'arêtes bloquées
    while True:
        try:
            k = int(input(f"Entrez le nombre d'arêtes bloquées (k < {size - 1}) : "))
            if k < 0 or k >= size - 1:
                print(f"Le nombre d'arêtes bloquées doit être compris entre 0 et {size - 2}.")
                continue
            break
        except ValueError:
            print("Veuillez entrer un entier valide.")

    # Demande du sommet de départ
    while True:
        try:
            start = int(input(f"Entrez le sommet de départ (entre 0 et {size - 1}) : "))
            if start < 0 or start >= size:
                print(f"Le sommet de départ doit être compris entre 0 et {size - 1}.")
                continue
            break
        except ValueError:
            print("Veuillez entrer un entier valide.")

    if size > 25:
        print("Le graphe est trop grand pour les affichages")
        print("Les graphes et les chemins ne seront pas affichés")
        print("Pour afficher les graphes, il faut un graphe de taille inférieure à 25")
        afficher = False
    else:
        # Demande si l'utilisateur veut afficher les graphes intermédiaires
        while True:
            try:
                afficher = input("Voulez-vous afficher les graphes intermédiaires ? (o/n) : ").strip().lower()
                if afficher not in ['o', 'n']:
                    print("Veuillez entrer 'o' pour oui ou 'n' pour non.")
                    continue
                afficher = True if afficher == 'o' else False
                break
            except ValueError:
                print("Veuillez entrer 'o' ou 'n'.")

    while True:
        try:
            verbose = input("Voulez-vous afficher les détails de l'algorithme ? (o/n) : ").strip().lower()
            if verbose not in ['o', 'n']:
                print("Veuillez entrer 'o' pour oui ou 'n' pour non.")
                continue
            verbose = True if verbose == 'o' else False
            break
        except ValueError:
            print("Veuillez entrer 'o' ou 'n'.")

    # Exécution de la fonction demo
    demo(size, k, start, range_route, afficher=afficher, verbose=verbose)



