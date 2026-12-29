import time
from math import *
from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN
# TODO: Optimize

def A(n, database, primes, primeFactDB):
    primeFactDB = distPrimeFact(n, primes, primeFactDB)
    dpf = primeFactDB[n]
    k=1
    if sum(dpf.values()) == 1:
        r = 1
        while r != 0:
            r = (r*10+1)%n
            k += 1
        database[n] = k
    else:
        for prime, pow in dpf.items():
            k = lcm(k, database[prime] * prime**(pow-1))
    return k, database, primeFactDB
    

def Euler129():
    maxAn = 0
    global start
    goal = 1000000
    n = 1000000
    database = {}
    primes = primesUntilN(1000000)
    print("Got primes!", time.time()-start)
    primeFactDB = {p:{p:1} for p in primes}
    for i in range(1000000):
        if i%2==0 or i%5 == 0:
            continue
        primeFactDB = distPrimeFact(i, primes, primeFactDB)
    print("Created prime factor database!", time.time()-start)
    for p in primes:
        if p in [2, 5]:
            continue
        if p > 500000:
            break
        _, database, primeFactDB = A(p, database, primes, primeFactDB)
    print("Created An database!", time.time()-start)
    bench = 2
    while maxAn<goal:
        n += 1
        if gcd(n, 10) != 1:
            continue
        An, database, primeFactDB = A(n, database, primes, primeFactDB)

        if An>maxAn:
            maxAn = An

    return n

if __name__ == "__main__":
    start = time.time()
    print(Euler129())
    print(f'Took {time.time()-start}s')