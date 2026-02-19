# using sorted method
def sorted_arr(arr):
    return arr==sorted(arr)

print(sorted_arr([1,2,3]))

# logic
def sort_check(arr):
    for i in range(len(arr)-1):
        if arr[i]>arr[i+1]:
            return False
        
    return True

print(sort_check([1,2,4,0]))