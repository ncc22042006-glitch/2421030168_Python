# Câu 9
a = int(input("Nhap so nguyen duong a : "))
b = int(input("Nhap so nguyen duong b : "))
c = int(input("Nhap so nguyen duong c : "))
tong = a + b + c
print(F" Tong {a} + {b} + {c} = {tong}")
dem_chan = 0
temp = tong 
while temp > 0:
    chu_so = temp % 10
    if chu_so % 2 == 0:
        dem_chan += 1
        temp //= 10

print(f" Trong tong co {dem_chan} chu so chan")