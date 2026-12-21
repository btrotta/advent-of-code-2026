from utilities import *
import networkx as nx
import numpy as np
import heapq

arr = parse_multi_string(False, sep="")

graphs = []
edges = []
grids = []
start_end = []
curr_grid = []
starts = []
ends = []
i = 0
for k, a in enumerate(arr):
    if a == []:
        graphs.append(nx.from_edgelist(edges))
        grids.append(np.array(curr_grid))
        curr_grid = []
        edges = []
        start_end.append([starts, ends])
        starts = []
        ends = []
        i = 0
        continue
    for j in range(len(a)):
        if a[j] == "#":
            continue
        elif a[j] == "@":
            starts.append((i, j))
        elif a[j] == "S":
            ends.append((i, j))
        if i > 0 and arr[k - 1][j] != "#":
            edges.append([(i - 1, j), (i, j)])
        if j > 0 and a[j - 1] != "#":
            edges.append([(i, j - 1), (i, j)])
        if j < len(a) - 1 and a[j + 1] != "#":
            edges.append([(i, j), (i, j + 1)])
    curr_grid.append(a)
    i += 1
grids.append(np.array(curr_grid))
graphs.append(nx.from_edgelist(edges))
start_end.append([starts, ends])


ans = 1
for k, grid in enumerate(grids):
    graph = graphs[k]
    starts, ends = start_end[k]
    starts, ends = tuple(starts), tuple(ends)
    # A* search, implementation based on: https://en.wikipedia.org/wiki/A*_search_algorithm
    shortest_paths = {}
    end_cols = [p[1] for p in ends]
    for i in range(len(grid)):
        for j in range(len(grid[0]) - 1):  # last column is all # so we can ignore it
            closest_end = ends[np.searchsorted(end_cols, j)]
            if grid[i, j] != "#":
                shortest_paths[i, j] = nx.shortest_path_length(graph, (i, j), closest_end)
    heuristic = lambda positions: max([shortest_paths[p] for p in positions])
    prev_node = {}
    best_path_len = defaultdict(lambda: np.inf)  # shortest path length to each node
    best_path_len[starts] = 0  # lower bound of distance from node to target
    lb_path_length = [(heuristic(starts), starts)]
    heapq.heapify(lb_path_length)
    to_visit = {starts}
    while len(lb_path_length) > 0:
        dist, p = heapq.heappop(lb_path_length)
        to_visit.remove(p)
        if p == ends:
            path_len = dist
            break
        for move in ["D", "R", "L", "U"]:
            new_p = []
            for i, j in p:
                if move == "U":
                    new_node = (i - 1, j)
                elif move == "D":
                    new_node = (i + 1, j)
                elif move == "L":
                    new_node = (i, j - 1)
                else:
                    new_node = (i, j + 1)
                new_i, new_j = new_node
                new_p.append((i, j) if grid[new_i, new_j] == "#" else new_node)
            new_p = tuple(new_p)
            if new_p == p:
                continue
            estimated_path_len = best_path_len[p] + 1
            if estimated_path_len < best_path_len[new_p]:
                best_path_len[new_p] = estimated_path_len
                if new_p not in to_visit:
                    to_visit.add(new_p)
                    heapq.heappush(lb_path_length, (estimated_path_len + heuristic(new_p), new_p))
    ans *= path_len
print(ans)
