from utilities import *

arr = parse_single_string()
seed = arr[0].split(":")[1][1:]
start = int(arr[1].split(":")[1])
length = int(arr[2].split(":")[1])

pw = seed
i = 0
while len(pw) < start + length:
    if i == 0:
        pw = pw + pw[0]
    else:
        pw = pw + pw[2*i:i-1:-1]
    i += 1

print(pw[start-1:start+length-1])

