m = int(input("Nhap m: "))
n = int(input("Nhap n: "))

S = m + n

print("S =", s)

max_digit = 0
temp = S

while temp > 0:
    digit = temp % 10

    if digit > max_digit:
        max_digit = digit

    temp = temp // 10

print("Chu so lon nhat =", max_digit)
