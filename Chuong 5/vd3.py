m = int(input("Nhập m: "))
n = int(input("Nhập n: "))

tong = m + n

print("Tổng =", tong)

maxx = 0
tam = tong

while tam > 0:

    so = tam % 10

    if so > maxx:
        maxx = so

    tam = tam // 10

print("Chữ số lớn nhất là:", maxx)