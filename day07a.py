from utilities import *
import sys
from collections import defaultdict
from copy import deepcopy

arr = parse_single_string()
loc = {}
offset = defaultdict(lambda: [])
between = defaultdict(lambda: [])
before = defaultdict(lambda: [])
after = defaultdict(lambda: [])
for a in arr:
    words = a.split(" ")
    if words[2] == "at":
        loc[words[0]] = [int(x) for x in words[-1].split(",")]
    elif words[-2] == "from":
        offset[words[0]].append([words[-1], [int(x) for x in words[2].split(",")]])
        offset[words[-1]].append([words[0], [-int(x) for x in words[2].split(",")]])
    elif words[2] == "between":
        between[words[0]].append([words[-3], words[-1]])
        before[words[-3]].append([words[0], words[-1]])
        after[words[-1]].append([words[-3], words[0]])


def get_loc(x, path):
    if x in loc:
        return loc[x]
    new_path = deepcopy(path)
    new_path.add(x)
    for y, [d0, d1] in offset[x]:
        if y not in new_path:
            try:
                y0, y1 = get_loc(y, new_path)
                loc[x] = [y0 + d0, y1 + d1]
                return loc[x]
            except:
                pass
    for y, z in between[x]:
        if (y not in new_path) and (z not in new_path):
            try:
                y0, y1 = get_loc(y, new_path)
                z0, z1 = get_loc(z, new_path)
                loc[x] = [(y0 + z0) // 2, (y1 + z1) // 2]
                return loc[x]
            except:
                pass
    for y, z in before[x]:
        if (y not in new_path) and (z not in new_path):
            try:
                y0, y1 = get_loc(y, new_path)
                z0, z1 = get_loc(z, new_path)
                loc[x] = [y0 * 2 - z0, y1 * 2 - z1]
                return loc[x]
            except:
                pass
    for y, z in after[x]:
        if (y not in new_path) and (z not in new_path):
            try:
                y0, y1 = get_loc(y, new_path)
                z0, z1 = get_loc(z, new_path)
                loc[x] = [z0 * 2 - y0, z1 * 2 - y1]
                return loc[x]
            except:
                pass
    print("fail")
    return None


print(",".join(str(i) for i in get_loc("SHOVEL", set())))

