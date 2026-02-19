def freq_count(arr):
    dicta={}
    
    for ele in arr:
        dicta[ele]= dicta.get(ele,0)+1
    
    return f"Freq is {dicta}"

print(freq_count([7,7,7]))
print(freq_count([7,-1,1,-1,0]))