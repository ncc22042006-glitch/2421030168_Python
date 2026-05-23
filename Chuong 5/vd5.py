a = int(input("Nhập a: "))
b = int(input("Nhập b: "))

minn = 9
tam = b

while tam > 0:

    so = tam % 10

    if so < minn:
        minn = so

    tam = tam // 10

print("Chữ số nhỏ nhất của b là:", minn)

if minn != 0 and a % minn == 0:
    print(a, "chia hết cho", minn)
else:
    print(a, "không chia hết cho", minn)