import time
from scripts.primes import primesUntilN, isPrime
from scripts.divisors import distPrimeFact
def Euler131v1(): 
    """This is not a bad algorithm. It solves the problem in about 20 minutes, but is highly memory hungry and 
    is just a bit too slow to be considered a "good" solution. It find the primes p satisfying the equation n**2 * (n + p) = k**3
    by iterating on k, looking at the multiples n of k which satisfy gcd(n, k**3/n/**2)=1 (a necessary corrolary of the property above), 
    and with a few check on the nature of the powers of the prime factors of k, checking each one is very, very quick. The only problem is iterating in such 
    a way that doesn't do enormous amounts of unnecessary work (with k being in the billions at its highest, this takes significant amounts of time)
    This issue is fixed in the second version
    """
    primes = primesUntilN(1000000) # We get all the primes below 1 million
    count = 0
    lastConfirmedPrime = 1 # We keep track of which prime 
    k = 0
    n = 1
    database = {p:{p:1} for p in primes} # Create a database for the prime factors of k (the perfect cube that is the result of the property)
    while lastConfirmedPrime<1000000:
        k += 2 # k is a multiple of 2 in every case (either n is even, and n**2|k, or n is odd, and so is p, so 2|n+p and since n+p|k**3, 2|k). Problem is for the first case, which is skipped over, but since we go one over at the end, it compensates and the given answer is correct
        database = distPrimeFact(k//2, primes, database)# Update the database to include k
        database = distPrimeFact(k, primes, database)# Update the database to include k
        kdivs = database[k] # Get the divisors of k
        if all(pow%2==1 for pow in kdivs.values()):
            continue
        k_cube_divs = {p:n*3 for p, n in kdivs.items()}
        list_prime_facts = []
        for prime in k_cube_divs: 
            # The loop is in this form as it is faster than the version written with extend. It just takes the prime factors of k and takes only the even ones
            # (which will be cancelled out by n**2) to avoid un-necessary work in the checking process
            if kdivs[prime]%2 == 0:
                list_prime_facts.append(prime)
        n_prime_facts = {p: 0 for p in list_prime_facts}
        while list_prime_facts:
            n=1
            for prime, pow in n_prime_facts.items():
                n *= prime**pow
            p = k**3//n**2 - n # Get the prime
            try:
                if p<lastConfirmedPrime or p > 10000000: # Skips if the prime is too small or too big (presumed that n and p increase in tandem)
                    pass
                elif sum(database[p].values()) == 1: # If p is prime, i.e. has only one prime factor of power one, count is incremented
                    lastConfirmedPrime = p
                    print(k, n, p)
                    count+=1
                    breakLoop = True
                    break
            except KeyError:
                if isPrime(p, primes):
                    lastConfirmedPrime = p
                    print(k, n, p)
                    count+=1
                    breakLoop = True
                    break
            breakLoop = False
            prime_ind = 0
            while True: # We move to the next combination of factors for n
                n_prime_facts[list_prime_facts[prime_ind]] += k_cube_divs[list_prime_facts[prime_ind]]//2
                if n_prime_facts[list_prime_facts[prime_ind]] * 2 > k_cube_divs[list_prime_facts[prime_ind]] and prime_ind+1 <len(list_prime_facts):
                    n_prime_facts[list_prime_facts[prime_ind]] = 0
                    prime_ind += 1
                    continue 
                elif n_prime_facts[list_prime_facts[prime_ind]] * 2 > k_cube_divs[list_prime_facts[prime_ind]]:
                    breakLoop = True
                break
            if breakLoop:
                break

    return count


def Euler131():
    """Far shorter, far more elegant, and far quicker. This iterates on p, and uses the knowledge that n+p is necessarily a cube to shorten the search for a correct n. 
    Some experimental assumptions were made, e.g. the growth rate of n relative to p, but these assumptions don't impede on the result at the end (and allow for a stopping point at which we say p is not a prime of interest)
    """
    primes = primesUntilN(1000000)
    lastN = 1
    count = 0
    for p in primes:
        a = round((lastN)**(1/3))
        while a**3<p**2:
            n = a**3-p
            if n>=lastN and round((n**3 + n**2*p)**(1/3))**3 == (n**3 + n**2*p):
                count += 1
                lastN = n
                print(p, n, count)
                break
            a += 1
        

if __name__ == "__main__":
    start = time.time()
    print(Euler131())
    print(f'Took {time.time()-start}s')