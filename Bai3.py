# Input: Dữ liệu gốc (raw_data), lựa chọn menu (chuỗi nhập từ bàn phím), mã nhân viên cần tìm (chuỗi nhập từ bàn phím)
# Output: Menu điều khiển, bảng báo cáo nhân viên đã được chuẩn hóa, kết quả tìm kiếm nhân viên hoặc thông báo lỗi nếu không tìm thấy

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    if choice == "1":
        print("\n=== CHUỖI DỮ LIỆU GỐC ===")
        print(raw_data)
        print("=========================\n")
    elif choice == "2":
        print("\n=== BÁO CÁO NHÂN VIÊN ===")
        print("Mã ID      | Họ và Tên            | Số Điện Thoại   | Phòng Ban")
        print("=========================\n")

        employee_list = raw_data.split("|")
        for employee in employee_list:
            info = employee.split(";")
            if len(info) == 4:
                id = info[0].strip().upper()
                full_name = info[1].strip().title()
                department = info[3].strip().upper()

                phone = info[2].strip().replace("-", "")

                if phone.isdigit():
                    last_four_num = phone[-4:]
                    standard_phone = "******" + last_four_num
                else:
                    standard_phone = "Invalid Format"

                print(f"{id.ljust(10)} | {full_name.ljust(20)} | {standard_phone.ljust(15)} | {department.ljust(10)}")
        print("=========================\n")
    elif choice == "3":
        print("\n=== TÌM KIẾM NHÂN VIÊN ===")
        find_id = input("Nhập mã nhân viên cần tìm: ")
        find_id = find_id.strip().upper()

        find = False
        employee_list = raw_data.split("|")
        for employee in employee_list:
            info = employee.split(";")
            if len(info) == 4:
                id = info[0].strip().upper()

                if id == find_id:
                    full_name = info[1].strip().title()
                    department = info[3].strip().upper()
                    phone = info[2].strip().replace("-", "")

                    if phone.isdigit():
                        last_four_num = phone[-4:]
                        standard_phone = "******" + last_four_num
                    else:
                        standard_phone = "Invalid Format"

                    print("\nKết quả tìm kiếm:")
                    print(f"Mã ID: {id}")
                    print(f"Họ tên: {full_name}")
                    print(f"Số điện thoại: {standard_phone}")
                    print(f"Phòng ban: {department}\n")
                    find = True
                    break
        
        if find == False:
            print("\nKhông tìm thấy nhân viên")
    elif choice == "4":
        print("\nThoát chương trình")
        break
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!\n")