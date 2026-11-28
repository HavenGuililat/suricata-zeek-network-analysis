import csv
import networkx as nx
import matplotlib.pyplot as plt

graph = nx.DiGraph()

colors = {
    "Infrastructure": "red",
    "Server VLAN": "orange",
    "User VLAN": "blue",
    "IoT VLAN": "green",
    "VPN Pool": "purple",
    "TEST-NET External": "gray"
}

with open("nodes.csv", newline="") as file:
    for row in csv.DictReader(file):
        graph.add_node(
            row["Id"],
            label=row["Label"],
            role=row["Role"],
            segment=row["Segment"]
        )

with open("edges.csv", newline="") as file:
    for row in csv.DictReader(file):
        graph.add_edge(
            row["Source"],
            row["Target"],
            weight=int(row["Weight"]),
            protocol=row["Protocol"],
            port=row["DestinationPort"],
            alert_count=int(row["AlertCount"])
        )

node_colors = [
    colors.get(graph.nodes[node].get("segment"), "gray")
    for node in graph.nodes
]

node_sizes = [
    200 + graph.degree(node) * 40
    for node in graph.nodes
]

edge_colors = [
    "red" if graph[source][target]["alert_count"] > 0 else "lightgray"
    for source, target in graph.edges
]

position = nx.spring_layout(graph, seed=42, k=0.7)

plt.figure(figsize=(20, 14))

nx.draw_networkx_nodes(
    graph,
    position,
    node_color=node_colors,
    node_size=node_sizes,
    alpha=0.85
)

nx.draw_networkx_edges(
    graph,
    position,
    edge_color=edge_colors,
    width=0.6,
    arrows=True,
    arrowsize=7,
    alpha=0.45
)

labels = {
    node: graph.nodes[node].get("label", node)
    for node in graph.nodes
}

nx.draw_networkx_labels(
    graph,
    position,
    labels,
    font_size=6
)

plt.title("Simulated Suricata Network – 70 Systems")
plt.axis("off")
plt.tight_layout()
plt.savefig("suricata_network_graph.png", dpi=300)
nx.write_gexf(graph, "suricata_network_graph.gexf")

print("Nodes:", graph.number_of_nodes())
print("Edges:", graph.number_of_edges())
print("Created suricata_network_graph.png")
print("Created suricata_network_graph.gexf")
