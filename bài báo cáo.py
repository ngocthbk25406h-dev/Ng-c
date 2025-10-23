def BMI (a,b):#lập hàm tính BMI
    BMI= a/ (b*b) # công thức tính BMI
    BMI = round(BMI, 2) # làm tròn đến số thập phân thứ nhất
    #phân loại kết quả
    if BMI < 18.5:
        ket_luan = 'Bạn bị thiếu cân'
    elif BMI < 25:
        ket_luan = 'Bạn có cơ thể khỏe mạnh'
    elif BMI < 30:
        ket_luan = 'Bạn bị thừa cân'
    else:
        ket_luan = 'Bạn bị béo phì'
    return f"Chỉ số BMI của bạn là {BMI} {ket_luan}" # gửi kết quả ra khỏi hàm
while True:
    a=int(input('Nhập cân nặng của bạn (kg):  '))
    b=float(input('Nhập chiều cao của bạn (m):  '))
    if a <=0 or b<=0:
        BMI= 'Dữ liệu không hợp lệ'
    else:
        ket_qua= BMI(a,b)
    print(ket_qua)
    break