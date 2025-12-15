# Projet RP - 2025
# Guillaume Lebreton - 21109566

import numpy as np
import matplotlib.pyplot as plt
import networkx as nx

class Graph(nx.Graph):
    '''
    Classe pour représenter un graphe orienté avec des poids sur les arêtes.
    Hérite de la classe Graph de NetworkX.

    Fonctions pour les sommets :
        - Ajout de sommet : self.add_node(node)
        - Suppression de sommet : self.remove_node(node)
        - Récupération des voisins d'un sommet : self.get_voisins(node)
        - Récupération du degré d'un sommet : self.degree(node)
        - Recuperer nombre de sommets : self.number_of_nodes()

    Fonctions pour les arêtes :
        - Ajout d'une arête : self.add_route(u, v, weight)
        - Suppression d'une arête : self.remove_edge(u, v)
        - Blocage d'une arête : self.block_route(u, v)
        - Verififaction du bloquage d'une route : self.is_blocked(u, v)
        - Vérification de l'existence d'une arête : self.has_edge(u, v)
        - Récupération du poids d'une arête : self.get_poids(u, v)

    Fonctions de génération :
        - Génération d'un graphe complet aléatoire : self.random_graph(size, range_route)
        - Génération de k arêtes bloquées : self.random_block(k)
        - Génération d'un couplage minimum : self.couplage_minimum(sommets_impairs, graph)
        - Génération d'un arbre couvrant de poids minimum : self.acpm()
        - Génération du meilleur chemin à posteriori : self.tsp_optimal()
        
    Fonctions d'affichage :
        - Affichage du graphe : self.print_graph(title)
        - Affichage d'un chemin : self.print_chemin(chemin, title)
    '''

    def __init__(self, size=0, k=0, range_cout=10):
        '''
        Constructeur de la classe Graph.
        Initialise un graphe vide et génère un graphe complet de poids aléatoire si size > 0.
        Puis bloque aléatoirement k arêtes si k > 0.
        '''
        super().__init__()

        # Génération du graphe
        if size > 1:
            self.random_graph(size, range_cout)
            if k > 0:
                self.random_block(k)

    def add_route(self, u, v, weight, blocked=False):
        '''
        Ajoute une route (non bloquée) entre u et v avec un poids donné.
        '''
        if self.has_node(u) and self.has_node(v):
            self.add_edge(u, v, weight=weight, blocked=blocked)
            return True
        return False

    def get_poids(self, u, v):
        '''
        Renvoie le poids de l'arête entre u et v.
        '''
        return self[u][v]['weight']
    
    def get_matrix(self):
        '''
        Renvoie la matrice d'adjacence du graphe. 
        '''
        return nx.to_numpy_array(self, nodelist=sorted(self.nodes()), weight='weight')

    
    def block_route(self, u, v):
        '''
        Bloque l'arête entre u et v.
        '''
        if len(self.list_blocked()) >= self.number_of_nodes() - 1:
            print("Impossible de bloquer cette route : le nombre maximum de routes bloquées (n-1) est déjà atteint.")
            return False
        if self.has_edge(u, v):
            self[u][v]['blocked'] = True
            return True
        return False
    
    def unblock_route(self, u, v):
        '''
        Débloque l'arête entre u et v.
        '''
        if self.has_edge(u, v):
            self[u][v]['blocked'] = False
            return True
        return False
    
    def is_blocked(self, u, v):
        '''
        Vérifie si l'arête entre u et v est bloquée.
        '''
        if self.has_edge(u, v):
            return self[u][v]['blocked']
        else:
            raise ValueError(f"L'arête entre {u} et {v} n'existe pas.")
    
    def reset_blocked(self):
        '''
        Réinitialise tous les arêtes bloquées.
        '''
        for u, v in self.edges():
            self[u][v]['blocked'] = False
    
    def get_degree(self, u):
        '''
        Renvoie le degré du sommet u.
        On ignore les sommets bloqués car cette fonction est utilisée pour christophides.
        '''
        return self.degree(u) if self.has_node(u) else 0
    
    def sommet_impair(self):
        '''
        Renvoie les sommets de degré impair.
        '''
        return [node for node in self.nodes() if self.get_degree(node) % 2 != 0]
    
    def get_voisins(self, u):
        """
        Renvoie les voisins d'un sommet sous forme de liste.
        """
        if not self.has_node(u):
            return []
        return [v for v in self.neighbors(u) if not self.is_blocked(u, v)]
    
    def get_voisins_blocked(self, u):
        """
        Renvoie les voisins d'un sommet dont la route est bloquées sous forme de liste.
        Fonction utilisée pour CNN.
        """
        if not self.has_node(u):
            return []
        return [v for v in self.neighbors(u) if self.is_blocked(u, v)]
 
    
    def acpm(self):
        '''
        Renvoie l'arbre couvrant de poids minimum.
        '''
        return nx.minimum_spanning_tree(self, algorithm='kruskal')
    
    def random_graph(self, size, range_cout=10):
        '''
        Génère un graphe complet aléatoire avec de taille donnée.
        '''
        self.reset()
        self.add_nodes_from(range(size))
        for i in range(size):
            for j in range(i + 1, size):
                weight = np.random.randint(1, range_cout)

                # Vérifier et ajuster pour respecter l'inégalité triangulaire
                for k in range(size):
                    if k != i and k != j and self.has_edge(i, k) and self.has_edge(k, j):
                        # Vérifier l'inégalité triangulaire
                        max_allowed = self.get_poids(i, k) + self.get_poids(k, j)
                        weight = min(weight, max_allowed)
                        
                self.add_route(i, j, weight)
        return self
    
    def random_block(self, k):
        '''
        Bloque k chemin aléatoirement.
        k<n-1 avec n le nombre de sommets
        Chaque sommet doit être relié à au moins un autre sommet.
        '''
        if k >= self.number_of_nodes() - 1:
            raise ValueError("k doit être inférieur à n-1")
        
        routes = list(self.edges())
        blocked_routes = 0

        while blocked_routes < k:

            # Choisir une route aléatoire   
            u, v = routes[np.random.randint(len(routes))]

            # Vérifier si la route n'est pas déjà bloquée et si elle ne bloque pas le graphe 
            if not self.is_blocked(u, v):
                self.block_route(u, v)

                # inutile ici de vérifier qu'elle ne bloque pas le graphe puisque le graphe est complet et k<n-1 il est donc impossible de bloquer un sommet
                # if (self.degree(u) == 0 or self.degree(v) == 0):
                #     # Si le sommet devient isolé, débloquer la route  
                #     self.unblock_route(u, v)
                # else:
                blocked_routes += 1

    def list_blocked(self):
        return [(u,v) for u,v in self.edges() if self.is_blocked(u,v)]


    def reset(self):
        '''
        Réinitialise le graphe en supprimant tous les sommets et arêtes.
        '''
        self.clear()
    
    def poids_parcours(self, parcours):
        '''
        Renvoie le poids total du parcours.
        '''
        poids = 0
        for i in range(len(parcours) - 1):
            poids += self.get_poids(parcours[i], parcours[i + 1])
        return poids
    
    def tsp_optimal(self):
        '''
        Résout le problème du voyageur de commerce (TSP) sur le graphe à posteriori, en connaissant les arêtes bloquées.
        Renvoie le chemin optimal et son coût.
        '''
        # Créer une copie du graphe sans les arêtes bloquées
        graph_copy = self.copy()
        blocked_edges = self.list_blocked()
        graph_copy.remove_edges_from(blocked_edges)

        # Résoudre le TSP avec NetworkX
        tsp_path = nx.approximation.traveling_salesman_problem(graph_copy, cycle=True, weight='weight')

        # Calculer le coût total du chemin
        tsp_cost = self.poids_parcours(tsp_path)

        return tsp_path, tsp_cost

    def print_graph(self, title=None):
        '''
        Affiche le graphe.
        On affichera les routes bloquées en rouge et les routes non bloquées en bleu.
        Les poids des arêtes sont affichés en noir.
        Les sommets sont affichés en bleu.
        '''

        # Ajouter un titre
        fig = plt.figure()
        fig.canvas.manager.set_window_title(title if title else "Graphe")

        pos = nx.circular_layout(self)

        # Dessiner les sommets
        nx.draw(self, pos, with_labels=True, node_color='blue', node_size=500, font_size=16, font_color='white')

        # Dessiner les arêtes bloquées en rouge
        blocked_edges = [(u, v) for u, v in self.edges() if self.is_blocked(u, v)]
        nx.draw_networkx_edges(self, pos, edgelist=blocked_edges, edge_color='red', width=2, label="Routes bloquées")

        # Dessiner les arêtes non bloquées en noir
        non_blocked_edges = [(u, v) for u, v in self.edges() if not self.is_blocked(u, v)]
        nx.draw_networkx_edges(self, pos, edgelist=non_blocked_edges, edge_color='black', width=2, label="Routes ouvertes")

        # Dessiner les étiquettes des poids des arêtes avec un fond blanc
        edge_labels = nx.get_edge_attributes(self, 'weight')
        nx.draw_networkx_edge_labels(
        self,
        pos,
        edge_labels=edge_labels,
        font_color='black',
        font_size=10,
        bbox=dict(facecolor='white', edgecolor='none', alpha=0.8),  # Fond blanc semi-transparent
        label_pos=0.5  # Position des étiquettes au milieu des arêtes
    )

        # Ajouter une légende
        plt.legend(loc="upper right", fontsize=12)

        plt.axis('off')
        plt.show()

    def print_chemin(self, chemin, title="Chemin"):
        '''
        Affiche le graphe avec tous les sommets, mais uniquement les arêtes du chemin donné.
        Les coûts des arêtes du chemin sont affichés.
        '''
        # Ajouter un titre
        fig = plt.figure()
        fig.canvas.manager.set_window_title(title)

        # Position des sommets sur un cercle
        pos = nx.circular_layout(self)

        # Dessiner tous les sommets
        node_colors = ['red' if node == chemin[0] else 'blue' for node in self.nodes()]
        nx.draw(self, pos, with_labels=True, node_color=node_colors, node_size=500, font_size=16, font_color='white')

        # Construire les arêtes du chemin
        chemin_edges = [(chemin[i], chemin[i + 1]) for i in range(len(chemin) - 1)]

        # Dessiner les arêtes du chemin en vert
        nx.draw_networkx_edges(self, pos, edgelist=chemin_edges, edge_color='green', width=2, label=title)

        # Dessiner les étiquettes des poids des arêtes du chemin
        edge_labels = {(u, v): self.get_poids(u, v) for u, v in chemin_edges}
        nx.draw_networkx_edge_labels(
            self,
            pos,
            edge_labels=edge_labels,
            font_color='green',
            font_size=12,
            bbox=dict(facecolor='white', edgecolor='none', alpha=0.8),  # Fond blanc semi-transparent
            label_pos=0.5  # Position des étiquettes au milieu des arêtes
        )

        # Ajouter une légende
        plt.legend(loc="upper right", fontsize=12)

        # Ajouter un titre au graphe
        plt.title(title)
        plt.axis('off')
        plt.show()






    


    

    

