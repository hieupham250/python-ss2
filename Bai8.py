a, b, c = map(int, input("Nhập 3 cạnh: ").split())

if a + b > c and b + c > a and c + a > b:
    print("là 3 cạnh tam giác")
else:
    print("ko phải")