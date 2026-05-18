print("------- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN -------")
name_patien = input("Nhập tên bệnh nhân: ")
weight = float(input("Nhập cân nặng bệnh nhân: ")) 
# chương trình cho sẵn đang nhập cân nặng chỉ với input
# Đặc điểm khi cho người dùng nhập vào input thì biến được lưu auto là dạng chuỗi
# Để cho đúng thì cần phải ép kiểu đúng cho kiểu dữ liệu weight là float

# O phương thức nhập weight thì chúng ta có thể validate chuẩn cho kiểu dữ liệu thì mình có
# thể kết hợp cùng if else cùng với try - except... để tối ưu hóa chương trình

print("----- KIỂM TRA KIỂU DỮ LIỆU LƯU TRỮ -----")
print("Bệnh nhân: ", name_patien)
print("Cân nặng đã nhập: ", weight)

print("CẢNH BÁO - Kiểu dữ liệu đang lưu là: ", type(weight))
