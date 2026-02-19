def max_product_pair(arr):
    arr = sorted(arr)
    return max(arr[0] * arr[1], arr[-1] * arr[-2])