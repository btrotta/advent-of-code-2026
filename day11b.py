from utilities import *
import operator
from itertools import chain

arr = parse_multi_string()
comp_dict = {">": operator.gt, "<": operator.lt}


def get_inv_fun(a):
    # make a function that returns all possible input ranges for the desired output
    if a[3] == "-":
        if a[2] == "acc":
            fn = lambda x: x + int(a[4])
        else:
            fn = lambda x: int(a[2]) - x
    else:
        if a[2] == "acc":
            fn = lambda x: x - int(a[4])
        else:
            fn = lambda x: x - int(a[2])
    if len(a) > 5:
        comp = a[-2]
        compare_to = int(a[-1])

        def new_fn(x, y):
            ans = []
            if comp == ">":
                if x <= compare_to:
                    ans.append([x, min(y, compare_to)])
            else:
                if y >= compare_to:
                    ans.append([max(x, compare_to), y])
            prev_x, prev_y = sorted([fn(x), fn(y)])
            if comp == ">":
                if prev_y > compare_to:
                    ans.append([max(prev_x, compare_to + 1), prev_y])
            else:
                if prev_x < compare_to:
                    ans.append([prev_x, min(prev_y, compare_to - 1)])
            return ans

    else:
        new_fn = lambda x, y: [sorted([fn(x), fn(y)])]
    return new_fn


def simplify_ranges(ranges):
    all_points = sorted([(x[0], 0) for x in ranges] + [(x[1] + 1, 1) for x in ranges])
    out_ranges = []
    num_open = 0
    for p, p_type in all_points:
        if p_type == 0:
            if num_open == 0:
                out_ranges.append([p])
            num_open += 1
        else:
            if num_open == 1:
                out_ranges[-1].append(p-1)
            num_open -= 1
    return out_ranges


fns = []
for a in arr:
    fns.append(get_inv_fun(a))

curr = [[2026, 2026]]
for i, fn in enumerate(reversed(fns)):
    curr = simplify_ranges(list(chain.from_iterable([fn(x, y) for x, y in curr])))

ans = 0
for x, y in curr:
    ans += y - x + 1
print(ans)
