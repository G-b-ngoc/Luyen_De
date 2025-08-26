n = int(input())
a = list(map(float, input().split()))
for x in a:
    print(f'{max(a):.2f} {min(a):.2f}')
    break