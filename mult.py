# Bài 7.  Nhân kiểu mới 
a, b = map(int, input().split())
ch1 = str(a)
ch2 = str(b)
tong = 0
for i in range(len(ch1)):
    s1 = int(ch1[i])
    for j in range(len(ch2)):
        s2 = int(ch2[j])
        tong += s1 * s2

print(tong)