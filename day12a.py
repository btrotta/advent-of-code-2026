from utilities import *
import networkx
import numpy as np

arr = parse_multi_string(sep="")


mundane = {}
recursive = {}
curr = []

for a in arr:
    if a[:4] == list("Room"):
        ch = a[-3]
    elif a == []:
        if curr != []:
            if curr[0][0] in ["#", "."]:
                mundane[ch] = curr
            else:
                recursive[ch] = curr
        curr = []
    else:
        curr.append(a)
if curr[0][0] in ["#", "."]:
    mundane[ch] = curr
else:
    mundane[ch] = curr

width = len(curr)
mid = width // 2

# for each grid, the only entry/exit points are in the middle of each side
# find path lengths between these points
shortest_paths = {}
for ch, grid in mundane.items():
    shortest_paths[ch] = {}
    edges = set()
    for i in range(width):
        for j in range(width):
            if grid[i][j] == ".":
                neighbours = [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]
                neighbours = [(r, c) for (r, c) in neighbours if valid_coords(r, c, width, width) and grid[r][c] == "."]
                for n in neighbours:
                    edges.add(((i, j), n))
    G = networkx.from_edgelist(edges)

    edge_points = {(0, mid): "T", (width - 1, mid): "B", (mid, 0): "L", (mid, width - 1): "R"}
    for s, name_s in edge_points.items():
        for t, name_t in edge_points.items():
            if s == t:
                continue
            if s not in G.nodes or t not in G.nodes:
                shortest_paths[ch][name_s, name_t] = None
            else:
                try:
                    shortest_paths[ch][name_s, name_t] = networkx.shortest_path_length(G, s, t)
                except networkx.NetworkXNoPath:
                    shortest_paths[ch][name_s, name_t] = None  # recursion level 0

for recursion_level in range(9):
    new_shortest_paths = {}

    # check that only midpoints of edges have paths out
    for ch, grid in recursive.items():
        edges = [(i, j) for i in range(width) for j in range(width) if
                 i == 0 or j == 0 or i == width - 1 or j == width]
        edge_mid_points = [(0, mid), (width - 1, mid), (mid, 0), (mid, width - 1)]
        for i, j in edges:
            if (i, j) in edge_mid_points:
                continue
            grid_ch = grid[i][j]
            if j == 0:
                assert all(shortest_paths[grid_ch][pair] is None for pair in
                           shortest_paths[grid_ch] if pair[0][-1] == "L")
            elif j == len(grid) - 1:
                assert all(shortest_paths[grid_ch][pair] is None for pair in
                           shortest_paths[grid_ch] if pair[0][-1] == "R")
            elif i == 0:
                assert all(shortest_paths[grid_ch][pair] is None for pair in
                           shortest_paths[grid_ch] if pair[0][-1] == "T")
            else:
                assert all(shortest_paths[grid_ch][pair] is None for pair in
                           shortest_paths[grid_ch] if pair[0][-1] == "B")

    for ch, grid in recursive.items():
        # make weighted graph
        edges = set()
        for i in range(width):
            for j in range(width):
                for p in ["T", "B", "L", "R"]:
                    if p == "T":
                        neighbours = [(i - 1, j, "B"), (i, j, "L"), (i, j, "R"), (i, j, "B")]
                    elif p == "B":
                        neighbours = [(i + 1, j, "T"), (i, j, "L"), (i, j, "R"), (i, j, "T")]
                    elif p == "L":
                        neighbours = [(i, j - 1, "R"), (i, j, "R"), (i, j, "T"), (i, j, "B")]
                    elif p == "R":
                        neighbours = [(i, j + 1, "L"), (i, j, "T"), (i, j, "B"), (i, j, "L")]
                    neighbours = [(u, v, q) for (u, v, q) in neighbours if valid_coords(u, v, width, width)]
                    for u, v, q in neighbours:
                        if (u, v) == (i, j):
                            dist = shortest_paths[grid[i][j]][p, q]
                        else:
                            dist = 1
                        if dist is not None:
                            edges.add(((i, j, p), (u, v, q), dist))
        G = networkx.Graph()
        G.add_weighted_edges_from(edges)
        # get shortest paths
        new_shortest_paths[ch] = {}
        edge_points = {(0, mid): "T", (width - 1, mid): "B", (mid, 0): "L", (mid, width - 1): "R"}
        for s, name_s in edge_points.items():
            for t, name_t in edge_points.items():
                if s == t:
                    continue
                s_node, t_node = s + (name_s,), t + (name_t,)
                if s_node not in G.nodes or t_node not in G.nodes:
                    new_shortest_paths[ch][name_s, name_t] = None
                else:
                    try:
                        new_shortest_paths[ch][name_s, name_t] = networkx.shortest_path_length(G, s_node, t_node, weight="weight")
                    except networkx.NetworkXNoPath:
                        new_shortest_paths[ch][name_s, name_t] = None
    shortest_paths = new_shortest_paths

print(shortest_paths["T"]["L", "R"])
