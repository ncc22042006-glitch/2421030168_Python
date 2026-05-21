m = int(input("Nhap m: "))
n = int(input("Nhap n: "))

S = 0
temp = n

while temp > 0:
    S += temp % 10
    temp //= 10

if m % S == 0:
    print(m, "chia het cho", S)
else:
    print(m, "khong chia het cho", S)
