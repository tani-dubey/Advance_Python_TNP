def sum_arr(arr):
    sum=0
    for ele in arr:
        sum+=ele
    return f"sum is {sum}"

print(sum_arr([]))
print(sum_arr([10**9,10**9]))
print(sum_arr([-2,-3,-4]))