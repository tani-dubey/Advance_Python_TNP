def product_except_self(arr):
    n = len(arr)
    res = [1] * n
    p = 1
    for i in range(n):
        res[i] = p
        p *= arr[i]
    p = 1
    for i in range(n - 1, -1, -1):
        res[i] *= p
        p *= arr[i]
    return res