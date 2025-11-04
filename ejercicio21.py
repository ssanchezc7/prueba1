import networkx as nx
import matplotlib.pyplot as plt
import numpy as np
graphs = []
# Grafo 1: Pentágono con estrella (falta 1-3)
G1 = nx.Graph()
G1.add_edges_from([(1,2),(1,4),(1,5),(2,3),(2,4),(2,5),(3,4),(3,5),(4,5)])
graphs.append((G1, "Grafo 1 - matriz de adyacencia"))
# Grafo 2: Pentágono + cuerda 1-3
G2 = nx.Graph()
G2.add_edges_from([(1,2),(2,3),(3,4),(4,5),(5,1),(1,3)])
graphs.append((G2, "Grafo 2 - matriz de adyacencia"))
# Grafo 3: C7
G3 = nx.cycle_graph(7)
G3 = nx.relabel_nodes(G3, {i: i+1 for i in range(7)})
graphs.append((G3, "Grafo 3 - matriz de adyacencia "))
# Grafo 4: C7 + cuerda 1-4
G4 = nx.cycle_graph(7)
G4 = nx.relabel_nodes(G4, {i: i+1 for i in range(7)})
G4.add_edge(1, 4)
graphs.append((G4, "Grafo 4 - matriz de adyacencia"))
# === DIBUJAR ===
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
axes = axes.flatten()

for idx, (G, title) in enumerate(graphs):
    # Layout circular
    pos = nx.circular_layout(G)
    
    # Dibujar
    nx.draw(G, pos, ax=axes[idx], with_labels=True, node_color='red',
            node_size=500, font_color='white', font_weight='bold', edge_color='black')
    axes[idx].set_title(title, fontsize=14, fontweight='bold')

plt.suptitle("Ejercicio 21: Representación en Python", fontsize=16, fontweight='bold')
plt.tight_layout()
plt.show()

# === MATRICES DE ADYACENCIA ===
print("\n" + "="*50)
print("MATRICES DE ADYACENCIA")
print("="*50)

for i, (G, title) in enumerate(graphs, 1):
    nodes = sorted(G.nodes())
    matrix = nx.to_numpy_array(G, nodelist=nodes)
    print(f"\n{title}:")
    print("   " + " ".join(f"{n:2}" for n in nodes))
    for row_idx, row in enumerate(matrix):
        print(f"{nodes[row_idx]:2} " + " ".join(f"{int(x):2}" for x in row))