from math import gcd
import time

from scripts.divisors import distPrimeFact
from scripts.primes import primesUntilN, isPrime

def radical(n, database, primes, retDatabase=False):
    # sourcery skip: assign-if-exp, reintroduce-else
    prod=1
    
    try:
        database = distPrimeFact(n, database, primes)
        primeFacts = list(database[n].keys())
    except AttributeError:
        primeFacts = [1]
    for p in primeFacts:
        prod *= p
    if retDatabase:
        return prod, database
    return prod



def Euler127():
    answer = 0
    n_max = 120000
    database = {2:{2:1}}
    primes = primesUntilN(n_max)
    for c in range(3,n_max):
        radC, database = radical(c, database, primes, True)
        if radC >=c/2: 
            # If radC >= c/2, then either radC = c, meaning that b (always bigger than 1) will push that radical above c, 
            # or radC = c/2, meaning that c is even, and so b is necessarily odd (and larger than 1) meaning its radical is at least 3, 
            # pushing the product of the radicals above c once again
            continue
        onlyFirstIter = (c%2 == 0 and c%3 == 0 and c%5 == 0 and radC>=c/77) or (c%2 == 0 and c%3 == 0 and c%7 == 0 and radC>=c/55) or (c%2 == 0 and c%5 == 0 and c%7 == 0 and radC>=c/33) or (c%2 == 0 and c%3 == 0 and radC>=c/35) or (c%2 == 0 and c%5 == 0 and radC>=c/21) or (c%3 == 0 and c%5 == 0 and radC>=c/14) or (c%2 == 0 and radC>=c/15) or (c%3 == 0 and radC>=c/10) or (c%5 == 0 and radC>=c/6)
        # Under these conditions, the only possible option left is when a=1, since otherwise the necessity of a coprime number bigger than one forces 
        # certain values, allowing us to skip a very large proportion of cases
        step = 1
        offset = 0
        if c%2==0:
            step = 2 # When c is even, a and b are necessarily odd, meaning we can skip the even entries for them. 
            # It doesn't save much time (the gcd checks are very quick, and these cases would be failed on them) but it still amounts to some time gained
        if c%4 == 0: # A check to be sure we start on an odd number
            offset = 1
        if not onlyFirstIter:
            for b in range(c//2+offset, c, step):
                a = c-b
                # The gcd conditions are one after the other to save computing resources. Not much is saved, but it adds up
                if gcd(b, c) != 1:
                    continue
                if gcd(a, c) != 1:
                    continue
                if gcd(a, b) != 1: 
                    continue
                radA = radical(a, database, primes) # Calculating the radicals of a and b separately allows us to make use of the database we are building 
                radB = radical(b, database, primes) # up, saving enormous amounts of time. 
                if radA*radB*radC < c:
                    answer += c
        elif radical(c-1, database, primes) * radC < c: # The first iteration check for the conditions listed above
            answer += c
    return answer


if __name__ == "__main__":
    start = time.time()
    print(Euler127())
    print(f'Took {time.time()-start}s')