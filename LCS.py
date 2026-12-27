# Longest common subsequence

import numpy as np
import time

def LCS(str1:str, str2:str):
    
    if len(str1) > len(str2):
        str2, str1 = str1, str2
        
    n = len(str1)
    m = len(str2)
    
    f = np.full((n+1, m+1), 0)
    
    for i in range(1, n+1):
        for j in range(1, m+1):
            if str1[i-1] == str2[j-1]:        
                f[i, j] = f[i-1, j-1]+1
            else:
                f[i, j] = max(f[i, j-1], f[i-1, j])

    cs = []

    i = n
    
    for j in range(m, 0, -1):
        
        if f[i, j] != f[i, j-1]:
            i = i-1
            cs.append(str2[j-1])
    
    sep = ""
    
    return sep.join(cs[::-1])
                     
str1 = "accbadcb"
str2 = "bacad"

start_time = time.perf_counter()

print("Longest common subsequence:", LCS(str1, str2))

end_time = time.perf_counter()

print("\nTotal time taken: ", end_time-start_time)