from utilities import *
from collections import Counter
from math import prod
import heapq

arr = parse_single_int()
counts = Counter(arr)
top3 = heapq.nsmallest(3, counts.keys(), key=lambda x: counts[x])
print(prod(top3))
