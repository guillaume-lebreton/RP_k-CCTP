from graph import Graph
from CR import CR
from CNN import CNN
import time  # Importer le module pour mesurer le temps

# Paramètres
sizes = [5, 10, 25, 50, 100]
blockage_ratios = [0, 0.25, 0.5, 0.75, 1]  # 0%, 25%, 50%, 75%, max de routes bloquées
results = []


print("Exécution des tests...")

# Test pour chaque taille et ratio de blocage
for size in sizes:
    for ratio in blockage_ratios:

        if size == 5 and ratio == 0.75: # ça reviens au nombre max de bloquage donc on le saute pour ne pas faire 2 fois le même test
            continue

        num_blockages = int(size * ratio) if ratio != 1 else size - 2
        cr_costs, cr_lengths, cnn_costs, cnn_lengths = [], [], [], []
        cr_times, cnn_times = [], []  # Listes pour stocker les temps d'exécution
        tsp_costs, tsp_lengths = [], []  # Listes pour stocker les résultats du TSP
        cr_competitive_ratios, cnn_competitive_ratios = [], []  # Listes pour stocker les rapports de compétitivité
        
        for _ in range(10):  # Génère 10 graphes pour chaque taille et ratio
            graph = Graph(size, num_blockages)
            
            # Mesurer le temps d'exécution de CR
            start_time = time.perf_counter()
            path_CR, cost_CR = CR(graph, start=0, afficher=False, verbose=False)
            cr_times.append(1000 * (time.perf_counter() - start_time))  # Temps en millisecondes
            
            # Mesurer le temps d'exécution de CNN
            start_time = time.perf_counter()
            path_CNN, cost_CNN = CNN(graph, start=0, afficher=False, verbose=False)
            cnn_times.append(1000 * (time.perf_counter() - start_time))  # Temps en millisecondes
            
            # Calculer le meilleur tour possible (TSP)
            tsp_path, tsp_cost = graph.tsp_optimal()
            tsp_costs.append(tsp_cost)
            tsp_lengths.append(len(tsp_path))
            
            # Calculer les rapports de compétitivité
            cr_competitive_ratios.append(cost_CR / tsp_cost)
            cnn_competitive_ratios.append(cost_CNN / tsp_cost)
            
            # Stocker les coûts et longueurs
            cr_costs.append(cost_CR)
            cr_lengths.append(len(path_CR))
            cnn_costs.append(cost_CNN)
            cnn_lengths.append(len(path_CNN))
        
        # Calcul des moyennes
        avg_cr_cost = sum(cr_costs) / len(cr_costs)
        avg_cr_length = sum(cr_lengths) / len(cr_lengths)
        avg_cnn_cost = sum(cnn_costs) / len(cnn_costs)
        avg_cnn_length = sum(cnn_lengths) / len(cnn_lengths)
        avg_cr_time = sum(cr_times) / len(cr_times)
        avg_cnn_time = sum(cnn_times) / len(cnn_times)
        avg_tsp_cost = sum(tsp_costs) / len(tsp_costs)
        avg_tsp_length = sum(tsp_lengths) / len(tsp_lengths)
        avg_cr_competitive_ratio = sum(cr_competitive_ratios) / len(cr_competitive_ratios)
        avg_cnn_competitive_ratio = sum(cnn_competitive_ratios) / len(cnn_competitive_ratios)

        # Stocker les résultats
        results.append({
            "size": size,
            "num_blockages": num_blockages,
            "avg_cr_cost": avg_cr_cost,
            "avg_cr_length": avg_cr_length,
            "avg_cr_time": avg_cr_time,
            "avg_cnn_cost": avg_cnn_cost,
            "avg_cnn_length": avg_cnn_length,
            "avg_cnn_time": avg_cnn_time,
            "avg_tsp_cost": avg_tsp_cost,
            "avg_tsp_length": avg_tsp_length,
            "avg_cr_competitive_ratio": avg_cr_competitive_ratio,
            "avg_cnn_competitive_ratio": avg_cnn_competitive_ratio
        })

# Affichage des résultats
print("-" * 140)
print(f"{'Taille':<9}{'K':<9}{'CR Cost':<11}{'CNN Cost':<11}{'TSP Cost':<11}{'CR Ratio':<11}{'CNN Ratio':<11}{'CR Len':<9}{'CNN Len':<9}{'TSP Len':<9}{'CR Time':<11}{'CNN Time':<11}")
print("-" * 140)
i = 1
for result in results:
    if i % 5 == 0:
        print("-" * 140)
    print(f"{result['size']:<9}{result['num_blockages']:<9}{result['avg_cr_cost']:<11.2f}{result['avg_cnn_cost']:<11.2f}{result['avg_tsp_cost']:<11.2f}{result['avg_cr_competitive_ratio']:<11.2f}{result['avg_cnn_competitive_ratio']:<11.2f}{result['avg_cr_length']:<9.2f}{result['avg_cnn_length']:<9.2f}{result['avg_tsp_length']:<9.2f}{result['avg_cr_time']:<11.2f}{result['avg_cnn_time']:<11.2f}")
    i += 1
print("-" * 140)