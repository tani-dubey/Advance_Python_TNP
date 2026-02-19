def given_sum_pair(arr,sum):
    if len(arr)<2:
        return "len is < 2"
    
    seen= set()
    
    for ele in arr:
        compli=sum-ele
        
        if compli in seen:
            return (compli,ele)
        seen.add(ele)
    return "No such pair"

print(given_sum_pair([1],10))
print(given_sum_pair([9,10,1],10))
print(given_sum_pair([9,10,1],11))
print(given_sum_pair([9,10,12],11))