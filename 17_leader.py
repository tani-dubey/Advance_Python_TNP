def leaders(arr):
    res = []
    mx = float('-inf')
    for x in reversed(arr):
        if x > mx:
            res.append(x)
            mx = x
    return res[::-1]