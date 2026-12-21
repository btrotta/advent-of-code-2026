from utilities import *
import numpy as np

arr = parse_single_string()
lookup = {ch: i for i, ch in enumerate(ALPHABET)}
seed = arr[0].split(":")[1][1:]
seed = [lookup[ch] for ch  in seed]
start = int(arr[1].split(":")[1]) + 100000000000000
length = int(arr[2].split(":")[1])

# find step where password has required length
pw_len = len(seed) + 1
i = 1
while pw_len < start + length:
    pw_len += i + 1  # elements [i, 2*i + 1]
    i += 1
# only need to keep first max_len chars of password
max_len = (2 * (i - 1) + 1)

pw = np.zeros(max_len).astype(np.int16)
pw[:len(seed)] = seed
pw[len(seed)] = seed[0]
pw_len = len(seed) + 1
curr_chunk = pw[0]
prev_chunk = None
i = 1
while pw_len < start + length:
    new_len = pw_len + i + 1
    prev_chunk = curr_chunk
    curr_chunk = pw[2*i:i-1:-1]
    if new_len <= max_len:
        pw[pw_len:new_len] = curr_chunk
    pw_len = new_len
    i += 1

curr_chunk_start = pw_len - len(curr_chunk)
prev_chunk_start = curr_chunk_start - len(prev_chunk)
offset = start - prev_chunk_start - 1  # 1-based indexing
ans = np.concatenate([prev_chunk, curr_chunk])[offset:offset+length]
print("".join([ALPHABET[i] for i in ans]))
