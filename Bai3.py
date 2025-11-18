num = int(input("Nhập số của bạn: "))

if num % 3 == 0 and num % 5 == 0:
    print("số vừa nhập chia hết cho cả 3 và 5")
elif num % 3 == 0:
    print("số vừa nhập chia hết cho 3")
elif num % 5 == 0:
    print("số vừa nhập chia hết cho 5")
else: 
    print("số vừa nhập không chia hết cho 3 và 5")