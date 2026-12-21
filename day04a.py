from utilities import *

arr = parse_single_string()


def check_cycle_match(a, start, cycle_len):
    cycle = [None] * cycle_len
    for j in range(start, len(a), cycle_len):
        for k in range(cycle_len):
            if j + k >= len(a):
                break
            if (cycle[k] is None) and (a[j + k] != "?"):
                cycle[k] = a[j + k]
            elif (a[j + k] != "?") and (a[j + k] != cycle[k]) and (cycle[k] is not None):
                return False
    return True


ans = 0
for a in arr:
    for i, ch in enumerate(a):
        if ch != "?":
            break
    offset = i
    for cycle_len in range(1, len(a) - offset + 1):
        if check_cycle_match(a, offset, cycle_len):
            ans += cycle_len
            break
print(ans)
