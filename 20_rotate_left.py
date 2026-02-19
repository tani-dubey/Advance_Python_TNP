def rotate_left(arr, k):
    n = len(arr)
    k %= n
    return arr[k:] + arr[:k]