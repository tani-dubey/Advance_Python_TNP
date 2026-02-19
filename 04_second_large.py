def second_large(arr):
    first= max(arr)
    second_lar= float('-inf')
    
    for i in range(len(arr)):
        if arr[i]<first and arr[i]>second_lar:
            second_lar= arr[i]
            
    if second_lar!=float('-inf'):
        return f"second largest is {second_lar}"
    return "No such elem"

print(second_large([3,7]))
print(second_large([5]))
print(second_large([4,4,4]))
print(second_large([-5,-2,-3]))