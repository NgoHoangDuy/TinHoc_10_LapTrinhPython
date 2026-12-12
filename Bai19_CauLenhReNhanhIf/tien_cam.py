m = float(input("Nhập số kg cam mua: "))
if m < 5:
    t = m*12000
else:
    t = m*10000
print("Số tiền phải trả là:", t, "đồng")