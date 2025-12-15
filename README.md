# Algorithmes CR et CNN - Démo

Ce projet implémente et compare les algorithmes **CR (Routage Cyclique)** et **CNN** pour résoudre des problèmes **k-CCTP** de parcours sur des graphes avec des arêtes bloquées, avec au plus k-blocage $k<n-1$. Ce fichier explique comment exécuter le programme de démonstration.

---

## **Prérequis**

Avant d'exécuter le programme, assurez-vous d'avoir installé les dépendances nécessaires. Ce projet utilise les bibliothèques suivantes :

- **Python 3.8+**
- **NetworkX** (pour la manipulation des graphes)
- **Matplotlib** (pour l'affichage des graphes)

### Installation des dépendances
Vous pouvez installer les dépendances avec la commande suivante :
```bash
pip install networkx matplotlib
```

## **Exécution**

### **1. Lancer le programme**
Pour exécuter le programme, ouvrez un terminal dans le répertoire contenant le fichier `Demo.py` et lancez la commande suivante :
```bash
python Demo.py
```

### **2. Instructions interactives**
Le programme vous guidera à travers une série de questions pour configurer la démonstration :

1. **Taille du graphe :**
   - Entrez le nombre de sommets du graphe (par exemple, `5`).
   - La taille doit être un entier supérieur à 1.

2. **Intervalle de coût des routes :**
   - Entrez le coût maximal possible d'une route (par exemple, `10`)
   - Le cout maximal doit être d'au moins 5.
   - Le coût des routes sera tiré aléatoirement entre 1 et cette valeur.

3. **Nombre d'arêtes bloquées :**
   - Entrez le nombre d'arêtes bloquées (par exemple, `2`).
   - Le nombre d'arêtes bloquées doit être compris entre `0` et `taille - 2`.

4. **Sommet de départ :**
   - Entrez le sommet de départ (par exemple, `0`).
   - Le sommet doit être compris entre `0` et `taille - 1`.

5. **Afficher les graphes intermédiaires :**
   - Indiquez si vous souhaitez afficher les graphes intermédiaires (entrez `o` pour oui ou `n` pour non).

6. **Afficher les détails des algorithmes :**
   - Indiquez si vous souhaitez afficher les détails des algorithmes (entrez `o` pour oui ou `n` pour non).

---

### **3. Résultats affichés**
Le programme exécutera les algorithmes suivants :
- **Christophides :** Génère un tour initial basé sur l'algorithme de Christophides.
- **CR :** Exécute l'algorithme de Routage Cyclique.
- **CNN :** Exécute l'algorithme Nearest Neighbor amélioré.
- **TSP optimal :** Calcule le chemin optimal (a posteriori) pour comparaison.

Les résultats suivants seront affichés dans le terminal :
- Les tours générés par chaque algorithme.
- Les coûts associés à chaque tour.
- Les rapports de compétitivité pour CR et CNN par rapport au TSP optimal.

Si la taille du graphe est inférieure à 25, le graphes et les chemins seront également affichés avec matplotlib.

