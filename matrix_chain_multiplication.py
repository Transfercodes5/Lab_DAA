import numpy as np
import time

def matrix_chain_multi(matrices_dim):
    
    n = len(matrices_dim)

    dim = [list(matrices_dim.values())[0][0]]
 
    for t in matrices_dim.values():
        for i in t:
            if dim[-1] != i:
                dim.append(i)
                
    print(dim)
    print()
    
    M = np.full((n, n), np.inf)

    for d in range(n):
        for i in range(n-d):
            j = i+d
            
            if i == j:
                M[i, j] = 0
                
            else:
                for k in range(i, j):
                    M[i,j] = min(M[i, j], (M[i, k] + M[k+1, j] + dim[i]*dim[k+1]*dim[j+1]))
                    
    return M

matrices_dim = {
    "A": (30, 1),
    "B": (1, 40),
    "C": (40, 10),
    "D": (10, 25)
}

start_time = time.perf_counter()

print(matrix_chain_multi(matrices_dim))

end_time = time.perf_counter()

print("\nTotal time taken: ", end_time-start_time)
