import math
def phi(n):
    for x in range (1  ,n) : 
        if math.gcd(n,x)==1:
            print(x)
