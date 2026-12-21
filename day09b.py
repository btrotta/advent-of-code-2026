import networkx
from utilities import *
from itertools import chain
from numba import jit

arr = parse_multi_string(False, sep="")
arr = np.array(arr)


def is_valid(i, j):
    return valid_coords(i, j, len(arr), len(arr[0]))


def update_possible(node_dict):
    nodes_to_revisit = []
    for node, new_set in node_dict.items():
        if not is_valid(node[0], node[1]) or arr[node] == "#":
            continue
        num_old_possible = len(possible_traces[node])
        possible_traces[node] = possible_traces[node].intersection(new_set)
        if len(possible_traces[node]) < num_old_possible:
            nodes_to_revisit.append(node)
    return nodes_to_revisit


changed = {(i, j) for i in range(len(arr)) for j in range(len(arr[0]))}
possible_traces = {(i, j): {arr[i, j]} if arr[i, j] != "." else { "|", "-", "F", "J", "L", "7"} for i in range(len(arr)) for j in range(len(arr[0]))}
update_dict = {(0, 0): {"F"},
               (0, len(arr[0]) - 1): {"7"},
               (len(arr) - 1, 0):  {"L"},
               (len(arr) - 1, len(arr[0]) - 1): {"J"}}
_ = update_possible(update_dict)
while len(changed) > 0:
    to_visit = chain.from_iterable([(i, j), (i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)] for (i, j) in changed)
    to_visit = set([(i, j) for (i, j) in to_visit if is_valid(i, j)])
    changed = set()
    for i, j in to_visit:
        if i == 0:
            update_dict = {(i, j): {"-", "F", "7"}}
            changed.update(update_possible(update_dict))
        if i == len(arr) - 1:
            update_dict = {(i, j): {"-", "L", "J"}}
            changed.update(update_possible(update_dict))
        if j == 0:
            update_dict = {(i, j): {"|", "F", "L"}}
            changed.update(update_possible(update_dict))
        if j == len(arr[0]) - 1:
            update_dict = {(i, j): {"|", "7", "J"}}
            changed.update(update_possible(update_dict))
        if 0 < i < len(arr) - 1 and set(possible_traces[i - 1, j]) <= {"|", "F", "7"} and set(possible_traces[i + 1, j]) <= {"|", "J", "L"}:
            update_dict = {(i, j): {"|"}}
            changed.update(update_possible(update_dict))
        if 0 < j < len(arr[0]) - 1 and set(possible_traces[i, j - 1]) <= {"-", "F", "L"} and set(possible_traces[i, j + 1]) <= {"-", "J", "7"}:
            update_dict = {(i, j): {"-"}}
            changed.update(update_possible(update_dict))
        if possible_traces[i, j] == {"#"}:
            update_dict = {(i + 1, j): {"-", "F", "7"},
                           (i - 1, j): {"-", "L", "J"},
                           (i, j - 1): {"|", "7", "J"},
                           (i, j + 1): {"|", "F", "L"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"F"}:
            update_dict = {(i + 1, j): {"|", "L", "J"},
                           (i - 1, j): {"-", "L", "J"},
                           (i, j + 1): {"-", "7", "J"},
                           (i, j - 1): {"|", "J", "7"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"J"}:
            update_dict = {(i - 1, j): {"|", "7", "F"},
                           (i + 1, j): {"-", "7", "F"},
                           (i, j - 1): {"-", "F", "L"},
                           (i, j + 1): {"|", "F", "L"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"L"}:
            update_dict = {(i - 1, j): {"|", "F", "7"},
                           (i + 1, j): {"-", "F", "7"},
                           (i, j + 1): {"-", "7", "J"},
                           (i, j - 1): {"7", "J", "|"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"7"}:
            update_dict = {(i + 1, j): {"|", "L", "J"},
                           (i - 1, j): {"L", "J", "-"},
                           (i, j - 1): {"-", "L", "F"},
                           (i, j + 1): {"|", "L", "F"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"-"}:
            update_dict = {(i + 1, j): {"-", "7", "F"},
                           (i - 1, j): {"-", "L", "J"},
                           (i, j + 1): {"-", "7", "J"},
                           (i, j - 1): {"-", "F", "L"}}
            changed.update(update_possible(update_dict))
        elif possible_traces[i, j] == {"|"}:

            update_dict = {(i + 1, j): {"|", "L", "J"},
                           (i - 1, j): {"|", "F", "7"},
                           (i, j + 1): {"|", "L", "F"},
                           (i, j - 1): {"|", "J", "7"}}
            changed.update(update_possible(update_dict))


@jit
def valid_connection(n1, trace1, n2, trace2):
    if n1[0] == n2[0]:  # horizontal
        # wlog n1 is on the left
        if n1[1] > n2[1]:
            trace1, trace2 = trace2, trace1
        valid = {("-", "-"), ("-", "7"), ("-", "J"), ("F", "-"), ("F", "7"), ("F", "J"), ("L", "J"), ("L", "-"), ("L", "7")}
        return (trace1, trace2) in valid
    else:
        # wlog n1 is above
        if n1[0] > n2[0]:
            trace1, trace2 = trace2, trace1
        valid = {("|", "|"), ("|", "J"), ("|", "L"), ("F", "|"), ("F", "J"), ("F", "L"), ("7", "|"), ("7", "L"), ("7", "J")}
        return (trace1, trace2) in valid


@jit
def get_next_node(prev_node, node, trace):
    i, j = node
    if trace == "-":
        next_node = (i, j + 1) if prev_node == (i, j - 1) else (i, j - 1)
    elif trace == "|":
        next_node = (i + 1, j) if prev_node == (i - 1, j) else (i - 1, j)
    elif trace == "F":
        next_node = (i, j + 1) if prev_node == (i + 1, j) else (i + 1, j)
    elif trace == "7":
        next_node = (i, j - 1) if prev_node == (i + 1, j) else (i + 1, j)
    elif trace == "J":
        next_node = (i - 1, j) if prev_node == (i, j - 1) else (i, j - 1)
    elif trace == "L":
        next_node = (i - 1, j) if prev_node == (i, j + 1) else (i, j + 1)
    else:
        print("error")
    return next_node


def get_neighbours(node, trace):
    i, j = node
    if trace == "-":
        return [(i, j + 1), (i, j - 1)]
    elif trace == "|":
        return [(i + 1, j), (i - 1, j)]
    elif trace == "F":
        return [(i, j + 1), (i + 1, j)]
    elif trace == "7":
        return [(i, j - 1), (i + 1, j)]
    elif trace == "J":
        return [(i - 1, j), (i, j - 1)]
    elif trace == "L":
        return [(i - 1, j), (i, j + 1)]
    else:
        print("error")

possible_traces = {k: sorted(list(v)) for k, v in possible_traces.items()}
target_len = len([n for n in possible_traces if possible_traces[n] != ["#"]])
# find starting place
for n in possible_traces:
    i, j = n
    if len(possible_traces[n]) == 1 and possible_traces[n] != ["#"]:
        trace = possible_traces[n][0]
        neighbours = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
        neighbours = [(x, y) for (x, y) in neighbours if is_valid(x, y)]
        neighbours = [(next_n, trace_n) for next_n in neighbours for
                      (trace_n, neighbour_trace) in
                      enumerate(possible_traces[next_n]) if
                      valid_connection(n, trace, next_n, neighbour_trace)]
        if len(neighbours) == 2:
            start = n
            break
trace = possible_traces[start][0]
path = [(start, 0), neighbours[0]]  # (node, possible trace num)
path_set = np.zeros(arr.shape).astype(bool)
path_set[start] = True
path_set[path[1][0]] = True
for n in possible_traces:
    if possible_traces[n] == ["#"]:
        path_set[n] = True

# get graph
edges = set()
edge_dict = defaultdict(lambda: set())
for node in possible_traces:
    if possible_traces[node] == ["#"]:
        continue
    for trace in possible_traces[node]:
        for next_node in get_neighbours(node, trace):
            edges.add((node, next_node))
            edge_dict[node].add(next_node)
G = networkx.from_edgelist(edges)


def pop_from_path():
    node, trace_num = path.pop()
    path_set[node] = False
    G.add_node(node)
    G.add_edges_from([(node, next_node) for next_node in edge_dict[node] if not path_set[next_node]])
    return node, trace_num


def append_to_path(node, trace_num):
    path.append((node, trace_num))
    path_set[node] = True
    G.remove_node(node)


def check_neighbour_paths(node):
    # check that neighbours of removed node are all still connected to each other
    i, j = node
    neighbours = [(i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)]
    neighbours = [(x, y) for (x, y) in neighbours if is_valid(x, y) and not path_set[x, y]]
    for i, n1 in enumerate(neighbours):
        for n2 in neighbours[i:]:
            try:
                networkx.shortest_path(G, n1, n2)
            except networkx.NetworkXNoPath:
                return False
    return True


while len(path) > 0:
    node, trace_num = path[-1]
    prev_node, prev_trace_num = path[-2]
    trace = possible_traces[node][trace_num]
    prev_trace = possible_traces[prev_node][prev_trace_num]
    if not(valid_connection(prev_node, prev_trace, node, trace)) or not check_neighbour_paths(node):
        node, trace_num = pop_from_path()
        while trace_num == len(possible_traces[node]) - 1:
            node, trace_num = pop_from_path()
        append_to_path(node, trace_num + 1)
    else:
        next_node = get_next_node(prev_node, node, trace)
        if len(path) == target_len:
            if next_node == start:
                break
        if path_set[next_node]:
            node, trace_num = pop_from_path()
            while trace_num == len(possible_traces[node]) - 1:
                node, trace_num = pop_from_path()
            append_to_path(node, trace_num + 1)
        else:
            append_to_path(next_node, 0)

time_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
ans = 0
out = arr.copy()
for (i, j), trace_num in path:
    trace = possible_traces[i, j][trace_num]
    out[i, j] = trace
    base = time_dict[trace]
    pos_factor = 1 + i + 1000 * j
    ans += base * pos_factor
print(ans)

