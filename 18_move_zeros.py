def move_zeroes(arr):
    nz = [x for x in arr if x != 0]
    return nz + [0] * (len(arr) - len(nz))