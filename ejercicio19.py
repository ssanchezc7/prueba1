import networkx as nx
import matplotlib.pyplot as plt
G = nx.Graph()
ciudades = [
    "Coruña", "Oviedo", "Bilbao", "Gerona", "Zaragoza", "Barcelona",
    "Valencia", "Murcia", "Granada", "Sevilla", "Cádiz", "Jaén",
    "Albacete", "Madrid", "Valladolid", "Vigo", "Badajoz"
]
edges = [
    ("Coruña", "Oviedo", 171), ("Coruña", "Vigo", 171),
    ("Oviedo", "Valladolid", 356), ("Oviedo", "Bilbao", 304),
    ("Vigo", "Valladolid", 356),
    ("Valladolid", "Madrid", 189),
    ("Bilbao", "Zaragoza", 296),
    ("Zaragoza", "Madrid", 325), ("Zaragoza", "Barcelona", 296),
    ("Barcelona", "Gerona", 100), ("Barcelona", "Valencia", 349),
    ("Valencia", "Albacete", 191), ("Valencia", "Murcia", 241),
    ("Murcia", "Albacete", 141), ("Murcia", "Granada", 278),
    ("Granada", "Sevilla", 256), ("Granada", "Jaén", 98),
    ("Sevilla", "Cádiz", 129), ("Sevilla", "Jaén", 242),
    ("Cádiz", "Badajoz", 403),
    ("Jaén", "Albacete", 197),
    ("Albacete", "Madrid", 257),
    ("Madrid", "Badajoz", 355)
]

G.add_weighted_edges_from(edges)
pos = {
    "Coruña": (-6, 8), "Oviedo": (-4, 8), "Bilbao": (-2, 8),
    "Gerona": (4, 7), "Zaragoza": (0, 6), "Barcelona": (2, 6),
    "Valencia": (2, 3), "Murcia": (2, 1), "Granada": (0, 0),
    "Sevilla": (-2, -1), "Cádiz": (-4, -2), "Jaén": (-1, 0),
    "Albacete": (0, 2), "Madrid": (-1, 4), "Valladolid": (-4, 6),
    "Vigo": (-6, 6), "Badajoz": (-5, 2)
}
plt.figure(figsize=(14, 10))
nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=1500,
        font_size=10, font_weight='bold', edge_color='gray')

labels = nx.get_edge_attributes(G, 'weight')
nx.draw_networkx_edge_labels(G, pos, edge_labels=labels, font_size=9)

plt.title("Grafo de Ciudades de España (Distancias en km)", fontsize=16, fontweight='bold')
plt.axis('off')
plt.tight_layout()
plt.show()



