import networkx as nx
import matplotlib.pyplot as plt

# Crear grafo
G = nx.Graph()
edges = [
    ('g','f',{'weight':3}), ('f','e',{'weight':6}), ('e','c',{'weight':1}),
    ('g','a',{'weight':4}), ('a','h',{'weight':7}), ('h','e',{'weight':1}),
    ('a','b',{'weight':2}), ('b','d',{'weight':2}), ('d','c',{'weight':5}),
    ('f','h',{'weight':6}), ('e','d',{'weight':7}), ('h','d',{'weight':5}),
    ('e','a',{'weight':3})
]
G.add_edges_from(edges)

# Posiciones fijas para que coincida con la imagen
pos = {
    'g': (-3, 1), 'f': (-1, 3), 'e': (1, 3), 'c': (3, 3),
    'a': (-2, 0), 'h': (0, 1), 'b': (0, -1), 'd': (2, 1)
}

# Dibujar grafo base
plt.figure(figsize=(10, 8))
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1000, font_weight='bold')
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Grafo Original", fontsize=16)
plt.show()

# === Dibujar cada camino y ciclo ===
def dibujar_camino(ruta, titulo, color='red'):
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color='lightgray', node_size=800)
    path_edges = list(zip(ruta, ruta[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color=color, width=3)
    nx.draw_networkx_nodes(G, pos, nodelist=ruta, node_color=color, node_size=1000)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
    plt.title(titulo, fontsize=14, fontweight='bold')
    plt.show()

# a) Camino g a c
dibujar_camino(['g','f','e','c'], "a) Camino: g → f → e → c")

# b) Longitud 5
dibujar_camino(['g','a','h','e','d','c'], "b) Camino simple de longitud 5: g → a → h → e → d → c", 'green')

# c) Longitud 6
dibujar_camino(['g','f','h','a','b','d','c'], "c) Camino de longitud 6: g → f → h → a → b → d → c", 'purple')

# d) Ciclo cerrado en g, longitud 6
dibujar_camino(['g','f','h','e','a','g'], "d) Camino cerrado en g, longitud 6", 'orange')

# e) Ciclos
dibujar_camino(['f','e','h','f'], "e) Ciclo de longitud 3: f-e-h-f", 'blue')
dibujar_camino(['a','h','e','a'], "e) Ciclo de longitud 4: a-h-e-a", 'magenta')
dibujar_camino(['g','f','h','e','a','g'], "e) Ciclo de longitud 6: g-f-h-e-a-g", 'darkgreen')