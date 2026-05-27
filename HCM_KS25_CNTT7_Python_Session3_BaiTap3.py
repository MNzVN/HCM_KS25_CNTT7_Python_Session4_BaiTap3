total_bill = int(input("Nhập tổng số lượng hóa đơn: "))
for i in range(total_bill):
    bill_value=int(input(f"Nhập giá trị hóa đơn thứ {i+1}: "))
    if i == 0:
        max = bill_value
        min = bill_value
    if(bill_value > max):
        max = bill_value
    if(bill_value < min):
        min = bill_value   
print(f"Hóa đơn có giả trị lớn nhất là {max} VND")
print(f"Hóa đơn có giá trị thấp nhất là {min} VND")