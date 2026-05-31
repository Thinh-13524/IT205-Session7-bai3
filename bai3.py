# Phân tích & thiết kế giải pháp
# Input
# raw_data (str)
# choice (int)
# employee_id (str)
# Output
# Hiển thị chuỗi dữ liệu gốc
# Danh sách nhân viên đã chuẩn hóa dạng bảng
# Kết quả tìm kiếm theo ID
# Thông báo lỗi nếu nhập sai
# Giải pháp
# Chuẩn hóa dữ liệu
# split("|") -> tách từng nhân viên
# split(";") -> tách từng trường
# strip() -> xóa khoảng trắng
# upper() -> chuẩn hóa ID, phòng ban
# title() -> chuẩn hóa họ tên
# replace("-", "") -> xóa - trong số điện thoại
# isdigit() -> kiểm tra số hợp lệ
# che số:
# "******" + phone[-4:]
# Thuật toán
# B1: Khởi tạo raw_data
# B2: Hiển thị menu bằng while True
# B3:
# Nếu chọn 1:
# In raw_data
# Nếu chọn 2:
# Tách dữ liệu
# Chuẩn hóa từng nhân viên
# In bảng báo cáo
# Nếu chọn 3:
# Nhập mã cần tìm
# strip + upper
# Duyệt danh sách
# Nếu thấy -> in thông tin
# Không thấy -> báo lỗi
# Nếu chọn 4:
# Thoát chương trình
# Ngoài 1-4:
# Báo lựa chọn không hợp lệ

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
def normalize_phone(phone):
    phone=phone.strip().replace("-", "")
    if phone.isdigit():
        return "******" + phone[-4:]
    else:
        return "Invalid Format"

def get_employees():
    employees=[]
    records=raw_data.split("|")
    for record in records:
        parts =record.split(";")
        emp_id= parts[0].strip().upper()
        name = parts[1].strip().title()
        phone =normalize_phone(parts[2])
        department =parts[3].strip().upper()
        employees.append({"id":emp_id,"name":name,"phone":phone,"department":department})
    return employees

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice=input("Chọn chức năng: ")
    if choice=="1":
        print(raw_data)

    elif choice=="2":
        employees = get_employees()
        print("\n{:<10} {:<20} {:<15} {:<10}".format("ID", "Họ tên", "Số điện thoại", "Phòng ban"))
        for emp in employees:
            print("{:<10} {:<20} {:<15} {:<10}".format(emp["id"],emp["name"],emp["phone"],emp["department"]))

    elif choice=="3":
        search_id = input("Nhập mã nhân viên: ").strip().upper()
        found = False
        for emp in get_employees():
            if emp["id"]==search_id:
                print("\nThông tin nhân viên:")
                print("ID:", emp["id"])
                print("Họ tên:", emp["name"])
                print("SĐT:", emp["phone"])
                print("Phòng ban:", emp["department"])
                found = True
                break
        if not found:
            print("Không tìm thấy nhân viên")
    elif choice=="4":
        print("Thoát chương trình")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")