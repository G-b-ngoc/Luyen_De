# Bài 3. Số nguyên tố
from math import *
def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

def tong(n):
    temp = 0
    while n > 0:
        temp += n % 10
        n //= 10
    return temp

n = int(input())
if nt(n):
    print('YES')
else:
    print('NO')