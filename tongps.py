from math import *
a, b = map(int, input().split())
c, d = map(int, input().split())

tu = a * d + c * b
mau = b * d

g = gcd(tu, mau)
print(f'{tu // g}/{mau // g}')