#Câu 8 
x = int(input("Nhap so nguyen duong x : "))
y = int(input("Nhap so nguyen duong y : "))
z = int(input("Nhap so nguyen duong z : "))
tich = x * y * z 
print(f"Tich {x} * {y} * {z} = {tich}")
so_chu_so = len(str(tich))
print(f"Tich co {so_chu_so} chu so")
chu_so_lon_nhat = 0 
temp = tich
while temp > 0:
    chu_so = temp % 10 
    if chu_so > chu_so_lon_nhat:
        chu_so_lon_nhat = chu_so
    temp //= 10

print(f"Chu so lon nhat trong tich la: {chu_so_lon_nhat}") 