from utilities import *

arr = parse_01()
ans = 0
for n, row in enumerate(arr):
    row_ones = []
    for i, x in enumerate(row):
        if x == 1:
            for j in row_ones:
                diff = i - j
                if (n + diff < len(arr)) and (arr[n + diff][i] == 1) and (arr[n + diff][j] == 1):
                    ans += 1
            row_ones.append(i)
print(ans)
