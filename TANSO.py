n = int(input())
a = list(map(int, input().split()))
cnt = [0] * (10**7+1)
for x in a:
    cnt[x] += 1
l, r = min(a), max(a)
for i in range(l, r + 1):
    print(i, cnt[i])