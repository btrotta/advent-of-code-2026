from utilities import *
import networkx
import numpy as np
from itertools import product

arr = parse_multi_string(sep="-")
G = networkx.Graph()
for x, y in arr:
    x = int(x)
    for z in y.split(","):
        z = int(z)
        G.add_edge(x, z)


def get_possible_coords(base_coords, base_nodes, n):
    dist = np.array([networkx.shortest_path_length(G, i, n) for i in base_nodes])
    coords = []
    for signs in product([-1, 1], repeat=len(base_coords) * 2):
        A = np.ones((len(base_coords), 2))
        for i in range(len(base_coords) * 2):
            A.flat[i] *= signs[i]
        b = dist + np.sum(A * base_coords, axis=1)
        ans = np.round(np.linalg.lstsq(A, b)[0]).astype(int)
        if np.allclose(np.matmul(A, ans), b) and np.allclose(np.sum(np.abs(ans[np.newaxis, :] - base_coords), axis=1), dist):
            coords.append(ans)
    return np.unique(np.vstack(coords), axis=0)


coords = np.array([[47, 30], [29, 59], [56, 35]])
nodes = [1, 2, 3]
n = 2026
possible = get_possible_coords(coords, nodes, 2026)
new_node = 4
while len(possible) > 1:
    # find a node that has unique possible coords
    new_node_possible_coords = get_possible_coords(coords, nodes, new_node)
    while len(new_node_possible_coords) > 1:
        new_node += 1
        new_node_possible_coords = get_possible_coords(coords, nodes, new_node)
    coords = np.concatenate([coords, new_node_possible_coords[0][np.newaxis, :]], axis=0)
    nodes.append(new_node)
    possible = get_possible_coords(coords, nodes, 2026)

print(str(possible[0][0]) + "," + str(possible[0][1]))
