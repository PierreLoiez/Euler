import time
from math import *
from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN

def Euler133():
    primes = primesUntilN(100000)
    print("Got primes!")
    total = 0
    count = 0
    for p in primes:
        if p in [2, 5]:
            total += p
            continue
        r = 1
        k = 1
        while r != 0:
            r = (r*10+1)%p
            k += 1
        dist_prime_facts_k = list(distPrimeFact(k, primes, {}).keys())
        if dist_prime_facts_k not in [[5], [2], [2,5]]:
            count+=1
            total += p
    return total

if __name__ == "__main__":
    start = time.time()
    print(Euler133())
    print(f'Took {time.time()-start}s')