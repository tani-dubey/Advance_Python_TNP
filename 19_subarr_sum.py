def subarray_with_sum(arr, target):
    s = 0
    l = 0
    for r in range(len(arr)):
        s += arr[r]
        while s > target and l <= r:
            s -= arr[l]
            l += 1
        if s == target:
            return [l, r]
    return [-1, -1]