from utilities import *
from itertools import product

arr = parse_multi_string(sep=" ")[0]


def make_op(a):
    if a.isnumeric():
        op = lambda x: 10 * x + int(a)
    elif a[0] == "*":
        op = lambda x: x * int(a[1:])
    elif a[0] == "/":
        op = lambda x: x // int(a[1:])
    elif a[1:3] == "->":
        op = lambda x: int(str(x).replace(a[0], a[-1]))
    elif a == "oct":
        op = lambda x: int(oct(x)[2:])
    elif a == "bksp":
        op = lambda x: x // 10
    return op


ops = []
for a in arr:
    a = a[1:-1]
    ops.append(make_op(a))


res = {0}
to_visit = {0}
while len(to_visit) > 0:
    visit_next = set()
    for curr in to_visit:
        for op in ops:
            new = op(curr)
            if (new <= 9999) and (new not in res):
                res.add(new)
                visit_next.add(new)
    to_visit = visit_next

print(sum(res))

