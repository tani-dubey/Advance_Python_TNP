def missing_num(arr):
    n= max(arr)
    return (n*(n+1))//2 - sum(arr)

print(missing_num([2,3,4,1,6]))