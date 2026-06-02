# INPUT
# raw_batch  : str  — chuỗi mã vạch gốc, các sản phẩm cách nhau bởi ";"
#              VD: " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc "
# choice     : str  — lựa chọn menu (1-4)
# tail_query : str  — 2 số cuối serial cần tra cứu (chức năng 3)

# OUTPUT
# Menu 1: in raw_batch gốc
# Menu 2: bảng báo cáo kiểm kê
#   MÃ SP | XUẤT XỨ | NĂM SX | SERIAL | TRẠNG THÁI
#   Tổng kết: X hợp lệ / Y sản phẩm
# Menu 3: thông tin sản phẩm khớp đuôi serial hoặc "Không tìm thấy"
# Menu 4: thông báo thoát

# Giải pháp
# split(";")          : tách lô hàng → từng mã sản phẩm
# .strip().upper()    : làm sạch + chuẩn hóa chữ hoa
# split("-")          : tách mã → [loại, quốc gia, năm, serial]
# "20" + year         : chuyển năm 2 chữ số → 4 chữ số
# serial.isdigit()    : kiểm tra serial hợp lệ → Pass / Lỗi Serial - Reject
# serial[-2:]         : lấy 2 ký tự cuối để tra cứu
# while True + break  : vòng lặp menu vô hạn đến khi chọn 4

# Pseudocode
# Khai báo raw_batch
#
# LOOP (vô hạn):
#   In menu
#   INPUT choice
#
#   IF choice == "1":
#     In raw_batch
#
#   ELIF choice == "2":
#     products = raw_batch.split(";")
#     valid_count = 0
#     FOR each product:
#       code = product.strip().upper()
#       parts = code.split("-")
#       product_type, country, year, serial = parts[0..3]
#       full_year = "20" + year
#       status = "Pass" IF serial.isdigit() ELSE "Lỗi Serial - Reject"
#       IF status == "Pass": valid_count += 1
#       In hàng báo cáo
#     In tổng kết valid_count / total
#
#   ELIF choice == "3":
#     INPUT tail_query → strip()
#     FOR each product:
#       IF serial[-2:] == tail_query → in thông tin, BREAK
#     IF không tìm thấy → thông báo
#
#   ELIF choice == "4":
#     In "Đóng ca kiểm kho. Chào tạm biệt!"
#     BREAK
#
#   ELSE:
#     In "Chức năng không tồn tại, vui lòng nhập số từ 1-4!"

#Code hoàn chỉnh
raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "

while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()

    match choice:
        case "1":
            print("\nChuỗi mã vạch gốc:")
            print(raw_batch)

        case "2":
            products    = raw_batch.split(";")
            total_count = 0
            valid_count = 0

            # Sửa: đổi " → ' cho chuỗi bên trong f-string
            print(f"\n{'MÃ SP':<6} | {'XUẤT XỨ':<8} | {'NĂM SX':<7} | {'SERIAL':<7} | TRẠNG THÁI")
            print("-" * 60)

            for product in products:
                if not product.strip():
                    continue

                total_count += 1
                code  = product.strip().upper()
                parts = code.split("-")

                if len(parts) != 4:
                    # Sửa: đổi " → ' cho chuỗi bên trong f-string
                    print(f"{code:<31} | {'Lỗi Định Dạng - Reject'}")
                    continue

                product_type = parts[0]
                country      = parts[1]
                year         = parts[2]
                serial       = parts[3]
                full_year    = "20" + year

                if serial.isdigit():
                    status = "Pass"
                    valid_count += 1
                else:
                    status = "Lỗi Serial - Reject"

                print(f"{product_type:<6} | {country:<8} | {full_year:<7} | {serial:<7} | {status}")

            print("-" * 60)
            print(f"Đã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {total_count} sản phẩm.")

        case "3":
            tail_query = input("Nhập 2 số cuối Serial cần tìm: ").strip()
            found    = False
            products = raw_batch.split(";")

            print()
            for product in products:
                if not product.strip():
                    continue

                code  = product.strip().upper()
                parts = code.split("-")

                if len(parts) != 4:
                    continue

                product_type = parts[0]
                country      = parts[1]
                year         = parts[2]
                serial       = parts[3]
                full_year    = "20" + year

                if serial[-2:] == tail_query:
                    print(f"Tìm thấy: {product_type} | {country} | {full_year} | {serial}")
                    found = True

            if not found:
                print("Không tìm thấy sản phẩm phù hợp.")

        case "4":
            print("Đóng ca kiểm kho. Chào tạm biệt!")
            break

        case _:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")
