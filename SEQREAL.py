n = int(input())
a = list(map(float, input().split()))
tong = sum(a)
tong_am = 0
tong_duong = 0
chan = 0
le = 0
for x in a:
    if x < 0:
        tong_am += x
    if x > 0:
        tong_duong += x
    if x % 2 == 0:
        chan += x
    if x  % 2 != 0:
        le += x
print(f'{tong:.2f} {tong_am:.2f} {tong_duong:.2f} {chan:.2f} {le:.2f}')