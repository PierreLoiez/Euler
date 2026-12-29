from math import *
from scripts.primes import *


def divisorsOf(n):
    divs = []
    for i in range(1, int(sqrt(n))+1):
        if n%i == 0 and i != n//i:
            divs += [i, n//i]
        elif n%i == 0:
            divs.append(i)
    return divs

def properDivisorsOf(n):
    divs = []
    for i in range(2, int(sqrt(n))+1):
        if n%i == 0 and i != n//i:
            divs += [i, n//i]
        elif n%i == 0:
            divs.append(i)
    return divs + [1]

def order(m, n): # returns Ord_m(n)
    l = 1
    if gcd(m, n)!=1 or m==1 or n == 1:
        return 0
    while n**l%m!=1:
        l+=1
    return l
        
def _distPrimeFact(n, primes, facts=None):
    if facts is None:
        facts = {}
    for p in primes:

        if n == p:
            oldPow = facts.get(p, 0)
            facts[p] = oldPow+1
            return facts
        while n%p==0:
            oldPow = facts.get(p, 0)
            facts[p] = oldPow+1
            n = n//p
    return facts

def distPrimeFact(n, primes, database):
    if database=={}:
        return _distPrimeFact(n, primes, {})
    try:
        _ = database[n]
        return database
    except KeyError:
        pass
    sqrtN = sqrt(n)
    for p in primes:
        if p>sqrtN:
            database[n] = {n:1}
            break
        elif n%p==0:
            oldEntry = database[n//p].copy()
            oldEntry[p] = oldEntry.get(p, 0)+1
            database[n] = oldEntry
            
            break
        
    return database