from utilities import *
import networkx as nx

arr = parse_multi_string(sep="")

graphs = []
start_end = []
i = 0
edges = []
starts = []
ends = []
i = 0
for k, a in enumerate(arr):
    if a == []:
        graphs.append(nx.from_edgelist(edges))
        start_end.append([starts, ends])
        edges = []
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
    i += 1
graphs.append(nx.from_edgelist(edges))
start_end.append([starts, ends])

ans = 1
for i, G in enumerate(graphs):
    starts, ends = start_end[i]
    start_set = set(list(range(len(starts))))
    end_set = set(list(range(len(ends))))
    # each source has a path to exactly one target
    curr_count = 0
    for source in starts:
        for target in ends:
            try:
                curr_count += nx.shortest_path_length(G, source, target)
            except nx.NetworkXNoPath:
                continue
    ans *= curr_count

print(ans)