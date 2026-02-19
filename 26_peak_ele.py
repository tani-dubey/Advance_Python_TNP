def peak_element(arr):
    n = len(arr)
    for i in range(n):
        left = i == 0 or arr[i] > arr[i - 1]
        right = i == n - 1 or arr[i] > arr[i + 1]
        if left and right:
            return i
    return -1