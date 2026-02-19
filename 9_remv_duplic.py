#by external arr
def remv_dupli(arr):
    return list(dict.fromkeys(arr))

print(remv_dupli([11,2,3,2]))

# in-place
def remv(arr):
    seen =set();i=0
    
    while i<len(arr):
        if arr[i] in seen:
            arr.pop(i)
        else:
            seen.add(arr[i])
            i+=1
    return arr

print(remv([11,2,3,2]))
