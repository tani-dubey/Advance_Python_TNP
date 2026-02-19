def kadane(arr):
    cur = mx = arr[0]
    for x in arr[1:]:
        cur = max(x, cur + x)
        mx = max(mx, cur)
    return mx