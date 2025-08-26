from math import *
n = int(input())
a = list(map(int, input().split()))
dem = 0
def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False 
    return True
for i in range(n):
    for j in range(i + 1, n):
        if nt(a[i] + a[j]): 
            dem += 1
print(dem)