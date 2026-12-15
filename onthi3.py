n = int(input("Nhập năm bất kỳ vào đấy :"))
if n % 400 == 0:
    print(f"{n} 'là năm nhuận")
else:
    n % 400 != 0
    print(f"{n} không phải năm nhuận")