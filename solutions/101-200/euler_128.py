import time
from scripts.primes import primesUntilN, isPrime

def hexagon(layer, square):
    return 1 if layer == 0 else 2 + layer * (layer-1) * 3 + square

def PD(layer, square, isPrimeDB, primes):
    n = hexagon(layer, square)
    if square%layer == 0:
        try:
            surroundCoords = [
                (layer, (square+1)%(6*layer)), 
                (layer, (square-1)%(6*layer)), 
                (layer-1, ((square)//layer*(layer-1))%(6*(layer-1))),
                (layer+1, (square//layer*(layer+1))%(6*(layer+1))), 
                (layer+1, (square//layer*(layer+1)+1)%(6*(layer+1))), 
                (layer+1, (square//layer*(layer+1)-1)%(6*(layer+1))), 
                ]
        except ZeroDivisionError:
            surroundCoords = [
                (layer, (square+1)%(6*layer)), 
                (layer, (square-1)%(6*layer)), 
                (layer-1, ((square)//layer*(layer-1))),
                (layer+1, (square//layer*(layer+1))%(6*(layer+1))), 
                (layer+1, (square//layer*(layer+1)+1)%(6*(layer+1))), 
                (layer+1, (square//layer*(layer+1)-1)%(6*(layer+1))), 
                ]
    else:
        surroundCoords = [
            (layer, (square+1)%(6*layer)), 
            (layer, (square-1)%(6*layer)), 
            (layer-1, ((square)//layer*(layer-1) + square%layer-1)%((layer-1)*6)),
            (layer-1, (square//layer*(layer-1) + square%layer)%((layer-1)*6)), 
            (layer+1, (square//layer*(layer+1) + square%layer+1)%((layer+1)*6)), 
            (layer+1, (square//layer*(layer+1) + square%layer)%((layer+1)*6)), 
            ]
    
    surroundValues = [hexagon(coord[0], coord[1]) for coord in surroundCoords]
    surroundDelta = [abs(h-n) for h in surroundValues]
    toReturn = 0
    for d in surroundDelta:
        try:
            checkPrime = isPrimeDB[d]
        except KeyError:
            checkPrime = isPrime(d, primes)
            isPrimeDB[d] = checkPrime
        toReturn += int(checkPrime)
    if toReturn == 3:
        print(n, surroundDelta, surroundValues)
    return toReturn


def Euler128():
    PD3 = 1
    layer = 1
    square = 0
    #isPrimeDatabase = {}
    primes = primesUntilN(10000)
    isPrimeDatabase = {i:i in primes for i in range(1000)}
    nth = 2000
    while PD3<nth:
        if PD(layer, square, isPrimeDatabase, primes) == 3:
            PD3+=1
        if PD3 == nth:
            break
        square += layer
        if square >= layer*6:
            square = 6*layer-1
            if PD(layer, square, isPrimeDatabase, primes) == 3:
                PD3+=1
            if PD3 == nth:
                break
            square = 0
            layer += 1
    return hexagon(layer, square)



if __name__ == "__main__":
    start = time.time()
    print(Euler128())
    print(f'Took {time.time()-start}s')