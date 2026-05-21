n = int(input("Nhap n: "))

S = 0

for i in range(n):
    x = int(input("Nhap phan tu thu %d: " % (i + 1)))

    if x % 2 == 0:
        S += x

print("Tong cac phan tu chan =", S)

if S % 7 == 0 and S < 200:
    print("Tong thoa man dieu kien")
else:
    print("Tong khong thoa man dieu kien")
