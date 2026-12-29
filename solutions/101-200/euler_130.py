import time
from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN
from math import *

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
    

def Euler130():
    primes = primesUntilN(1000000)
    primeFactDB = {p:{p:1} for p in primes}
    database = {}
    n = 2
    nonPrimeDCount = 0
    total = 0
    while nonPrimeDCount<25:
        n += 1
        if n%5==0 or n%2 == 0:
            continue
        k, database, primeFactDB = A(n, database, primes, primeFactDB)
        try:
            primeFactsN = primeFactDB[n]
            if sum(primeFactsN.values()) == 1:
                continue
            elif (n-1)%k == 0:
                print(n)
                nonPrimeDCount += 1
                total += n
                
        except KeyError:
            if (n-1)%k == 0:
                print(n)
                nonPrimeDCount += 1
                total += n
    return total


if __name__ == "__main__":
    start = time.time()
    print(Euler130())
    print(f'Took {time.time()-start}s')