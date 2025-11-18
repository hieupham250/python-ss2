from math import sqrt

num1, num2 = map(int, input("Nhập khoảng: ").split())

for i in range(num1, num2 + 1):
    if i < 2:
        continue
    check = True

    for j in range(2, int(sqrt(i)) + 1):
        if i % j == 0:
            check = False
            break
    if check:
        print(i)