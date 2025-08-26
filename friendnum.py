# Câu 11. Số bạn bè
from math import *
def tong_uoc(n):
    tong = 0
    for i in range(1, isqrt(n) + 1):
        if n % i == 0:
            tong += i
            if i != n // i:
                tong += n // i
    return tong - n

a, b = map(int, input().split())
if tong_uoc(a) == b and tong_uoc(b) == a:
    print('YES')
else:
    print('NO')