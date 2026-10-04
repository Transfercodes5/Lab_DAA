import time

def knapsack_using_dp(W, V, weight):
    
    x = [[0 for _ in range(weight + 1)] for _ in range(len(W) + 1)]
    sacks = []
    
    for i in range(1, len(W) + 1):
        
        for w in range(1, weight + 1):
            
            if W[i-1] <= w:    
                x[i][w] = max( x[i-1][w], V[i-1] + x[i-1][w-W[i-1]])
            else:
                x[i][w] = x[i-1][w]
    
    i = len(W)
    j = weight
    
    while j > 0 and i > 0:
        if x[i][j] != x[i-1][j]:
            sacks.append((W[i-1], V[i-1]))
            j = j - W[i]
            i = i - 1
            
        elif x[i][j] == x[i-1][j]:
            i = i - 1
    
    return x[len(W)][weight], sacks
    
W = [2, 3, 4, 5]
V = [3, 4, 5, 6]
weight = 5

value, sacks = knapsack_using_dp(W, V, weight)

print(f"Maximum value in bag of weight {weight} with given sacks is {value}.")
print(f"\nSacks used (weight, value): ")

for sack in sacks:
    print(f"({sack[0]}, {sack[1]})")