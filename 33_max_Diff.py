def max_difference(arr):
    mn = arr[0]
    ans = float('-inf')
    for x in arr[1:]:
        ans = max(ans, x - mn)
        mn = min(mn, x)
    return ans