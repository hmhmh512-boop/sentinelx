
import math
def entropy(data):
    freq = {}
    for b in data:
        freq[b] = freq.get(b,0)+1
    e = 0
    for c in freq.values():
        p = c/len(data)
        e -= p*math.log2(p)
    return e
