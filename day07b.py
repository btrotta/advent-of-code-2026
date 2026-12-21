import numpy as np
import sympy as sp

with open("data.txt", "r") as f:
    arr = f.readlines()

map = {}
vars = []
coeffs = []
rhs = []

i = 0
for a in arr:
    a = a.replace("\n", "")
    if "at" in a:
        words = a.split(" ")
        curr_vars = [words[0]]
        curr_rhs = [int(x) for x in words[-1].split(",")]
        curr_coeffs = [1]
    elif "from" in a:
        words = a.split(" ")
        curr_vars = [words[0], words[-1]]
        curr_rhs = [int(x) for x in words[2].split(",")]
        curr_coeffs = [1, -1]
    elif "between" in a:
        words = a.split(" ")
        curr_vars = [words[0], words[3], words[-1]]
        curr_rhs = [0, 0]
        curr_coeffs = [-1, 0.5, 0.5]
    for v in curr_vars:
        if v not in map:
            map[v] = i
            i += 1
    vars.append([map[v] for v in curr_vars])
    coeffs.append(curr_coeffs)
    rhs.append(curr_rhs)

rev_map = {v: k for k, v in map.items()}
x = np.zeros((len(vars), len(map)))
b = np.zeros((len(vars), 2))
for i in range(len(vars)):
    for j, v in enumerate(vars[i]):
        x[i, v] = coeffs[i][j]
    b[i, :] = rhs[i]

x_aug = np.concatenate([x, b], axis=1)
x_rref, pivots = sp.Matrix(x_aug).rref()
x_rref = np.array(x_rref).astype(float)
id = map["X"]
col = x_rref[:, id]
if np.allclose([col.sum(), np.abs(col).sum(), np.max(col)], [1, 1, 1]):
    row = x_rref[np.where(col == 1)[0][0], :]
    print(str(int(row[-2])) + "," + str(int(row[-1])))
