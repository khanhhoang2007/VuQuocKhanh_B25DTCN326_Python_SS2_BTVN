number = int(input("Nhap so nguyen duong n: "))

factorial = 1

for i in range(1, number + 1):
    factorial *= i

print("Giai thua cua", number, "la:", factorial)