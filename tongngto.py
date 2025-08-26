# Bài 4. Tổng nguyên tố
from math import *
def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
n = int(input())
tong = 0
for i in range(n):
    if nt(i):
        tong += i
print(tong)