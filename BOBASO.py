n = int(input())
a = list(map(int, input().split()))
dem, cv = 0, 0
for x in a:
    if x % 3 == 0:
        dem += 1
for i in range(n):
    for j in range(i + 1, n):
        for k in range(j + 1, n):
            if a[i] + a[j] + a[k] > 1:
                cv = a[i] + a[j] + a[k]
                # print(cv)         
print(dem, cv)