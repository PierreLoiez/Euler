import time
from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN

def radical(n, primes):
    try:
        primeFacts = list(distPrimeFact(n, primes, {}).keys())
    except AttributeError:
        primeFacts = [1]
    prod=1
    for p in primeFacts:
        prod *= p
    return prod

def Euler124():
    N = 100000
    primes = primesUntilN(N)
    radsAndN = []
    radsAndN.extend((radical(n, primes), n) for n in range(1, N+1))
    radsAndN.sort()
    return radsAndN[9999]
    
if __name__ == "__main__":
    start = time.time()
    print(Euler124())
    print(f'Took {time.time()-start}s')