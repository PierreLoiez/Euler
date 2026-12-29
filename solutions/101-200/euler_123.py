import time
from scripts.primes import primesUntilLen
def Euler123():
    benchmark = 10
    highestRemainder = 1
    primes = primesUntilLen(100000)
    n = 0
    while highestRemainder < 10**10:
        n += 1
        p = primes[n-1]
        r = ((p+1)**n + (p-1)**n)%p**2
        if r > highestRemainder:
            highestRemainder = r
            if highestRemainder > benchmark:
                print(f'n={n}, p={p}, remainder={highestRemainder}, benchmark={benchmark}')
                benchmark = benchmark*10
                
        
    return n
            
if __name__ == "__main__":
    
    start = time.time()
    print(Euler123())
    print(f'Took {time.time()-start}s')