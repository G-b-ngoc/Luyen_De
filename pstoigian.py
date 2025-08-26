# Bài 1. Phân số tối giản
from math import *
a, b = map(int, input().split())
g = gcd(a, b)
print(f'{a // g}/{b // g}')
print(g)