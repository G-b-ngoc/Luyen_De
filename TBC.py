n = int(input())
a = list(map(float, input().split()))
dem = 0
res = 10**7
for x in a:
    dem += 1
for i in range(n):
    for j in range(i + 1, n):
        if abs(a[i] - a[j]) < res:
            res = abs(a[i] - a[j])
print(f'{sum(a)/dem:.2f}')
print(f'{res:.2f}')