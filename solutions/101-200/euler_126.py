import numpy as np
import time

def cubesToCover(start_dims, layer_num):
    base = (start_dims[0]*start_dims[1] + start_dims[2]*start_dims[1] + start_dims[0]*start_dims[2])*2
    return (
        base
        + (layer_num - 1) * (layer_num - 2) * 4
        + 4 * (layer_num - 1) * sum(start_dims)
    )
    
def Euler126():
    C = {}
    a, b, c, layer = 1, 1, 1, 1
    cubeLimit = 20232 # After a longer (but less complete) run, found this figure as reaching 100 examples. Allows me to set a limit to the search scope
    while True:
        cubes = cubesToCover(np.asarray((a, b, c)), layer) 
        try:
            C[cubes] += 1
        except KeyError:
            C[cubes] = 1
        c += 1
        if c > b or cubeLimit < cubesToCover((a,b,c),layer):
            c = 1
            b += 1
            if b > a or cubeLimit < cubesToCover((a,b,c),layer):
                b = 1
                a += 1
                if cubeLimit < cubesToCover((a,b,c),layer):
                    
                    a = 1
                    layer += 1
                if cubeLimit < cubesToCover((a,b,c),layer):
                    break
    return next(
        (
            int(cubes)
            for cubes in sorted(list(C.keys()))
            if C[cubes] == 1000
        ),
        "Need higher limit",
    )
    
    
if __name__ == "__main__":
    start = time.time()
    print(Euler126())
    print(f'Took {time.time()-start}s')