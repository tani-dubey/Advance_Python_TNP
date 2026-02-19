def majority_element(arr):
    c = 0
    cand = None
    for x in arr:
        if c == 0:
            cand = x
        c += 1 if x == cand else -1
    return cand if arr.count(cand) > len(arr)//2 else -1