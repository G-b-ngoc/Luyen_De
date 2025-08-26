# Bài 6. Số chẵn lẻ
def check(n):
    s = str(n)            # đổi số thành chuỗi để duyệt từng chữ số
    for i in range(len(s)):
        digit = int(s[i])
        print(digit, end = ' ')
        pos = i + 1       # vị trí tính từ 1 (trái sang phải)
        if pos % 2 == 1:  # vị trí lẻ → chữ số phải lẻ
            if digit % 2 == 0:
                return False
        else:             # vị trí chẵn → chữ số phải chẵn
            if digit % 2 == 1:
                return False
    return True
n = int(input())
if check(n):
    print('YES')
else:
    print('NO')