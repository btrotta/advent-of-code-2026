from utilities import *
import operator

arr = parse_multi_string(True)
op_dict = {"+": operator.add, "-": operator.sub}
comp_dict = {">": operator.gt, "<": operator.lt}


def get_fun(a):
    op = op_dict[a[3]]
    if a[2] == "acc":
        fn = lambda x: op(x, int(a[4]))
    else:
        fn = lambda x: op(int(a[2]), x)
    if len(a) > 5:
        comp = comp_dict[a[-2]]
        new_fn = lambda x: fn(x) if comp(x, int(a[-1])) else x
    else:
        new_fn = fn
    return new_fn


fns = []
for a in arr:
    fns.append(get_fun(a))

acc = 2026
for fn in fns:
    acc = fn(acc)
print(acc)