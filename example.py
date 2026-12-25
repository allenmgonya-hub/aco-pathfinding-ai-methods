# Adapted from: ant-colony-optimization by Hasnain Roopawalla (2022), MIT License
# Source: https://github.com/hasnainroopawalla/ant-colony-optimization
# Changes by our group: removed the Dijkstra comparison, added a 10-run test

import networkx as nx
from aco_routing import ACO


G = nx.DiGraph()

G.add_edge("A", "B", cost=2)
G.add_edge("B", "C", cost=2)
G.add_edge("A", "H", cost=2)
G.add_edge("H", "G", cost=2)
G.add_edge("C", "F", cost=1)
G.add_edge("F", "G", cost=1)
G.add_edge("G", "F", cost=1)
G.add_edge("F", "C", cost=1)
G.add_edge("C", "D", cost=10)
G.add_edge("E", "D", cost=2)
G.add_edge("G", "E", cost=2)

source = "A"
destination = "D"

costs = []

for run in range(1, 11):
    aco = ACO(G, ant_max_steps=100, num_iterations=100, ant_random_spawn=True)
    aco_path, aco_cost = aco.find_shortest_path(source, destination, num_ants=100)
    costs.append(aco_cost)
    print(f"Run {run}: {aco_path}, cost: {aco_cost}")

print(f"Found the best route (cost 8): {costs.count(8)} out of 10")
print(f"Average cost: {sum(costs) / len(costs)}")