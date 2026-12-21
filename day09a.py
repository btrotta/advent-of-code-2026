from utilities import *
from itertools import chain

arr = parse_multi_string(False, sep="")
arr = np.array(arr)


def update_possible(node_dict):
    nodes_to_revisit = []
    for node, new_set in node_dict.items():
        if not valid_coords(node[0], node[1], len(arr), len(arr[0])) or arr[node] == "#":
            continue
        num_old_possible = len(possible_traces[node])
        assert len(possible_traces[node].intersection(new_set)) > 0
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
    to_visit = set([(i, j) for (i, j) in to_visit if valid_coords(i, j, len(arr), len(arr[0]))])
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

time_dict = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
ans = 0
out = []
for i in range(len(arr)):
    out.append("")
    for j in range(len(arr[0])):
        if len(possible_traces[i, j]) == 1:
            trace = list(possible_traces[i, j])[0]
            out[-1] += trace
            if trace == "#":
                continue
            base = time_dict[trace]
            pos_factor = 1 + i + 1000 * j
            ans += base * pos_factor
        else:
            out[-1] += "."
    assert len(out[-1]) == len(arr[0])
for x in out:
    print(x)
print(ans)


for i, a in enumerate(out):
    print(i + 1, len([x for x in a if x == '.']))
