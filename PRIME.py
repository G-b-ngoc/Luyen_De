from math import *
n = int(input())
a = list(map(int, input().split()))
dem, tong = 0, 0

def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

for x in a:
    if nt(x):
        dem += 1
        tong += x
print(dem, tong)