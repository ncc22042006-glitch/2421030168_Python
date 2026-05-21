a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

min_digit = 9
temp = b

while temp > 0:
    digit = temp % 10

    if digit < min_digit:
        min_digit = digit

    temp = temp // 10

print("Chu so nho nhat cua b =", min_digit)

if min_digit != 0 and a % min_digit == 0:
    print(a, "chia het cho", min_digit)
else:
    print(a, "khong chia het cho", min_digit)
