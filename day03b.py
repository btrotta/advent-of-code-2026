from utilities import *

arr = parse_01()
ans = 0
ones = []
for row in range(len(arr)):
    for col in range(len(arr[row])):
        if arr[row][col] == 1:
            ones.append([row, col])

for [r1, c1] in ones:
    for [r2, c2] in ones:
        if [r1, c1] == [r2, c2]:
            continue
        if (r2 < r1) or (c2 <= c1):
            continue
        r_diff = r2 - r1
        c_diff = c2 - c1
        [r3, c3] = [r2 - c_diff, c2 + r_diff]
        [r4, c4] = [r1 - c_diff, c1 + r_diff]
        if valid_coords(r3, c3, len(arr), len(arr[0])) and valid_coords(r4, c4, len(arr), len(arr[0])) and (arr[r3][c3] == 1) and (arr[r4][c4] == 1):
            ans += 1

print(ans)
