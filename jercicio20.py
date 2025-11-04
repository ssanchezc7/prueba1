import networkx as nx
import matplotlib.pyplot as plt

G = nx.DiGraph()
edges = [
    ('B','A',15), ('A','C',13), ('C','E',3), ('E','G',9), ('G','I',10),
    ('F','B',8), ('C','F',6), ('F','E',1), ('F','G',16), ('E','I',14),
    ('B','H',12), ('H','F',17), ('H','I',11), ('D','E',18), ('D','I',99),
    ('A','D',5), ('B','C',2)
]
G.add_weighted_edges_from(edges)

in_deg = dict(G.in_degree())
out_deg = dict(G.out_degree())

print("Vértice | Interior | Exterior")
print("--------|----------|----------")
for v in 'ABCDEFGHI':
    print(f"   {v}    |    {in_deg[v]}     |    {out_deg[v]}    ")

pos = {
    'A': (-3, 2), 'B': (-3, 4), 'C': (-1, 2), 'D': (-2, 0),
    'E': (0, 1), 'F': (1, 3), 'G': (1, 0), 'H': (3, 4), 'I': (3, 1)
}
plt.figure(figsize=(10, 7))
nx.draw(G, pos, with_labels=True, node_color='lightcoral', node_size=1000,
        font_weight='bold', arrows=True, arrowstyle='->', arrowsize=20)
labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)
plt.title("Digrafo - Ejercicio 20", fontsize=14)
plt.axis('off')
plt.show()