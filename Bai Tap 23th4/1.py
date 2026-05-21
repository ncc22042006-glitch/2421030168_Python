f = open("input.txt", "r")
S = f.readlines()
for i in S:
    num = int(i)
    print("uoc so nguyen to cua", num, "la: ")
    for j in range(2, num + 1):
        if num % j == 0:
            kt = True 
            for k in range(2, int(j**0.5) + 1):
                if j % k == 0:
                    kt = False
                    break
            if kt:
                print(j, " ")
f.close()