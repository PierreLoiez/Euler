import time
from math import *
from itertools import product
import subprocess


def m(k):
    global progressions # Uses the previous findings to find the new best option
    if log2(k)%1 == 0: # Powers of 2 have a chain that is log_2(k) long automatically, so we establish those as baselines for the rest of the numbers
        progressions[k] = [[2**i for i in range(int(log2(k)+1))]]
        return max(log2(k), 1)
    maxChain = 100
    for k2 in range(1, k): # Go through all the numbers below the number of interest
        solutions = progressions[k2][:] # Go through all the possible solutions found for given number
        for solution in solutions:
            if len(solution)>maxChain:
                continue
            for a, b in product(solution, solution):
                if a+b == k: # Check whether it is possible to make k with any combination of numbers in the solution. If so, it takes the set and adds k to the end of it (by construction, the set has to use the biggest number in it, otherwise it would appear before)
                    toSet = solution[:]
                    toSet.append(k)
                    if len(toSet)< maxChain: # If a new shortest length is found, we start a new list
                        progressions[k] = [toSet]
                        maxChain = len(toSet)
                    elif len(toSet) == maxChain and toSet not in progressions[k]: # Otherwise we just add it to the existing list of solutions, making sure it isnt already included
                        progressions[k].append(toSet)
                
    return maxChain


def Euler122():
    global progressions
    global answer
    progressions = {i:[] for i in range(1, 201)}
    maxK = 200
    for i in range(maxK):
        m(i+1)
    for n, prog in progressions.items():
        print(f'{n} : {prog} , {len(prog[0])-1}')
    return sum(len(calc[0])-1 for calc in progressions.values())


start = time.time()
print(Euler122())
print(f'Took {time.time()-start}s')