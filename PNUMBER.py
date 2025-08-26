a = list(map(int, input().split()))
dem = 0
def so_dep(n):
    for ch in str(abs(n)):
        if ch not in ('6', '8'):
            return False
    return True
for x in a:
    if so_dep(x):
        dem += 1
print(dem)