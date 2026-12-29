import time
from math import *

def isPalindrome(n):
    return str(n) == str(n)[::-1]

def Euler125():
    M = 10**8
    total = 0
    listOfPals = []
    for l in range(2, 680): # The formula for the sum of squares is n*(n+1)*(2*n+1)/6, which exceeds 10**8 for n>680. Thus we place a limit here (could place it earlier, this is a manual check of sorts)

        for n0 in range(1, int(sqrt(M))): # Cannot be bigger than sqrt(M) for obvious reasons
            n = sum(i**2 for i in range(n0, n0+l))
            if isPalindrome(n) and n<M:
                print(n, l, n0)
                listOfPals.append(n) if n not in listOfPals else None
    
        
    
    return sum(listOfPals)


if __name__ == "__main__":
    start = time.time()
    print(Euler125())
    print(f'Took {time.time()-start}s')