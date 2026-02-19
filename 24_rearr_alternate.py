def rearrange_alternate(arr):
    arr = sorted(arr)
    res = []
    l, r = 0, len(arr) - 1
    while l <= r:
        if l != r:
            res.append(arr[r])
            res.append(arr[l])
        else:
            res.append(arr[l])
        l += 1
        r -= 1
    return res