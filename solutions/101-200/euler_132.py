import time
from math import *
from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN

def Euler132():
    primes = primesUntilN(1000000)
    print("Got primes!")
    total = 0
    count = 0
    for p in primes:
        if p in [2, 5]:
            continue
        r = 1
        k = 1
        while r != 0:
            r = (r*10+1)%p
            k += 1
        if gcd(k, 10**9) == k:
            total += p
            count += 1
            print(p, k, count)
        if count == 40:
            return total
    print("Need more primes!")

if __name__ == "__main__":
    start = time.time()
    print(Euler132())
    print(f'Took {time.time()-start}s')