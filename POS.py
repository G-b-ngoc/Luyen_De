from math import * 
n, x = map(float, input().split())
a = list(map(float, input().split()))
for x in a:
    if x < 1:
        print(f'{x:.2f}')
        break
a.reverse()
print(a)
    # if a > 0:
    #     print(a)
    #     break