a = []
n = int(input("Nhap so phan tu cua day so: "))
for i in range(1, n+1):
    k = int(input("Nhap phan tu thu" + str(i) + ":"))
    a.append(k)
s = 0
for i in a:
    s = s+i
print("Tong cua day so la: " + str(s))