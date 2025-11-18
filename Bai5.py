num = int(input("Nhập số của bạn: "))
temp = num
rev = 0
while num > 0:
    dig = num % 10
    rev = rev * 10 + dig
    num //= 10

if temp == rev:
    print("đối")
else:
    print("ko đối")