# Bài 17. Tích các thừa số nguyên tố
from math import *
n = int(input())
for i in range(2, isqrt(n) + 1):
    if n % i == 0:
        cnt = 0
        while n % i == 0:
            cnt += 1
            n //= i
        print(i, cnt)
if n > 1:
    print(n, 1)