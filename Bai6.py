num = int(input("Nhập số của bạn: "))
count = 1
for i in range(1, num + 1):
    count *= i

print("giai thừa: " + str(count))