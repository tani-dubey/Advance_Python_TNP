def k_rotate(arr,k):
    k-=1
    return arr[k+1:]+arr[:k+1]

print(k_rotate([-1, -2, -3],1))
print(k_rotate([-1, -2, -3],0))