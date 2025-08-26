# Bài 10. Hàm nguyên tố
from math import *
def nt(n):
    if n < 2: 
        return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
n = int(input())
tong = 0
for i in range(n + 1):
    if nt(i):
        tong += i
if nt(tong):
    print('YES')
else:
    print('NO')