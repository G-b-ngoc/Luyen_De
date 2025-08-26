from math import *
def nt(n):
    if n < 2: return False
    for i in range(2, isqrt(n)):
        if n % i == 0:
            return False
    return True

def tach(n):
    cnt = 0
    while n > 0:
        cnt += n % 10
        n //= 10
    return cnt

n = int(input())
a = list(map(int, input().split()))
dem, cnt = 0, 0
for x in a:
    if nt(x):
        # print(x)
        dem += 1
    if nt(tach(x)):
        cnt = x
        print(cnt, end = ' ')
print(dem)