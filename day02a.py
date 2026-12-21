from utilities import *

arr = parse_single_string()[0]
waypoints = {x: i for i, x in enumerate("roygbv")}
num_waypoints = len(waypoints)
prev_ind = 0
ans = 0
for curr in arr:
    curr_ind = waypoints[curr]
    if curr_ind == prev_ind:
        ans += num_waypoints
    else:
        ans += (curr_ind - prev_ind) % num_waypoints
    prev_ind = curr_ind
print(ans)

