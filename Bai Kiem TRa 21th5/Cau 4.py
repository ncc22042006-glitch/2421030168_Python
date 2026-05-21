a = int(input("Nhap a: "))
b = int(input("Nhap b: "))

S = a + b

max_digit = 0
temp = S

while temp > 0:
    digit = temp % 10

    if digit > max_digit:
        max_digit = digit

    temp //= 10

print("Tong =", S)
print("Chu so lon nhat =", max_digit)