import math

M, N = map(int, input().split())

g = math.gcd(M, N)           # UCLN
lcm = M // g * N             # BCNN, tránh tràn: (M//g)*N

# Có đúng g số: lcm, 2*lcm, ..., g*lcm (g*lcm = M*N)
ans = [str(lcm * i) for i in range(1, g + 1)]
print(" ".join(ans))
