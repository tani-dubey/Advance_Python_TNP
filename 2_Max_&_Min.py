def max_min(arr):
    maxim=float('-inf')
    mini=float('inf')
    
    for ele in arr:
        if ele>maxim:
            maxim= ele
            
    for ele in arr:
        if ele<mini:
            mini= ele
            
    return f"-> In arr {arr} :\n Maximum element is {maxim}\n Minimum is {mini}"

print(max_min([1,2,3,4]))
print(max_min([-5,-1,-9]))
print(max_min([10]))