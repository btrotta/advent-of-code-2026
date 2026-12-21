from utilities import *
from collections import Counter

arr = parse_single_string()[0]
waypoints = {x: i for i, x in enumerate("roygbv")}
counts = Counter([waypoints[x] for x in arr])
num_waypoints = len(waypoints)
prev_ind = 0
ans = 0
remaining_steps = sum(counts.values())
while remaining_steps > 0:
    best = prev_ind
    for offset in range(6):
        if counts[best] > 0:
            remaining_steps -= counts[best]
            ans += (num_waypoints - offset)
            ans += num_waypoints * (counts[best] - 1)
            counts[best] = 0
            break
        best = (best - 1) % num_waypoints
    prev_ind = best
print(ans)

