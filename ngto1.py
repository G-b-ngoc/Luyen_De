from math import *
def dem_uoc(n):
    cnt = 0
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            cnt += 1
            if i != n // i:
                cnt += 1
    return cnt
def nt(n):
    if n < 2:
        return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False 
    return True
n = int(input())
if nt(dem_uoc(n)):
    print('YES')
else:
    print('NO')