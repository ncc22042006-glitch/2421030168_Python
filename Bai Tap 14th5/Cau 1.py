n = int(input("Nhap n: "))

S = 0
dem = 0

for i in range(n):
    x = float(input("Nhap phan tu thu %d: " % (i + 1)))

    if -1000 < x < -10:
        S += x
        dem += 1

if dem > 0:
    tbc = S / dem
    print("Trung binh cong =", tbc)
else:
    print("Khong co phan tu thoa man")