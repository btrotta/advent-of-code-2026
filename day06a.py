from utilities import *
import networkx
import math

arr = parse_multi_string(sep="-")
G = networkx.Graph()
for x, y in arr:
    x = int(x)
    for z in y.split(","):
        z = int(z)
        G.add_edge(x, z)

# get corner nodes
corners = []
for n in G.nodes:
    if len(G.adj[n]) == 2:
        corners.append(n)

side_length = 2 * (int(math.sqrt(len(G.nodes))) // 2)
# side length must be odd because there is a unique middle node
# distance from corner is equal to side length

# get node which is equidistant from all corners
possible_nodes = set(G.nodes)
for c in corners:
    dist_from_c = networkx.single_source_shortest_path_length(G, c, side_length)
    possible_centres = {n for n in dist_from_c if dist_from_c[n] == side_length}
    possible_nodes = possible_nodes.intersection(possible_centres)
    if len(possible_nodes) == 1:
        break

print(list(possible_nodes)[0])
