n, x = map(int, input().split())
a = list(map(int, input().split()))
dem = 0
for i in range(n):
    for j in range(i + 1, n):
        if a[i] + a[j] == x:
            dem += 1
print(dem)