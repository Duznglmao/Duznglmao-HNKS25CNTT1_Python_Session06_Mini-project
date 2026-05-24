INVENTORY = 5

qty_laptop = 0
qty_phone = 0
qty_tablet = 0

while True:
    print("\n--- HỆ THỐNG QUẢN LÝ KHO ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = int(input("Chọn chức năng (1-5): "))
    
    match choice:
        case 1:
            print("\nBáo cáo tồn kho hiện tại:")
            
            print(f"Laptop ({qty_laptop}): ", end="")
            for i in range(qty_laptop):
                print("*", end="")
            print()
            
            print(f"Điện thoại ({qty_phone}): ", end="")
            for i in range(qty_phone):
                print("*", end="")
            print()
            
            print(f"Máy tính bảng ({qty_tablet}): ", end="")
            for i in range(qty_tablet):
                print("*", end="")
            print()

        case 2:
            print("\nChọn loại hàng muốn nhập:")
            print("1. Laptop")
            print("2. Điện thoại")
            print("3. Máy tính bảng")
            item_choice = input("Chọn loại hàng (1-3): ")
            
            if item_choice == "1" or item_choice == "2" or item_choice == "3":
                while True:
                    input_str = input("Nhập số lượng muốn nhập kho: ")
                    amount_input = int(input_str)
                    
                    if amount_input >= 0:
                        break
                    else:
                        print("Số lượng không được âm. Vui lòng nhập lại!")
                
                if item_choice == "1":
                    qty_laptop += amount_input
                    print("Đã nhập kho Laptop thành công.")
                elif item_choice == "2":
                    qty_phone += amount_input
                    print("Đã nhập kho Điện thoại thành công.")
                elif item_choice == "3":
                    qty_tablet += amount_input
                    print("Đã nhập kho Máy tính bảng thành công.")
            else:
                print("Loại hàng không hợp lệ. Quay lại menu chính.")

        case 3:
            print("\nChọn loại hàng muốn xuất:")
            print("1. Laptop")
            print("2. Điện thoại")
            print("3. Máy tính bảng")
            item_choice = input("Chọn loại hàng (1-3): ")
            
            if item_choice == "1" or item_choice == "2" or item_choice == "3":
                while True:
                    input_str = input("Nhập số lượng muốn xuất kho: ")
                    amount_output = int(input_str)
                    
                    if amount_output >= 0:
                        break
                    else:
                        print("Số lượng không được âm. Vui lòng nhập lại!")
                
                if item_choice == "1":
                    if amount_output <= qty_laptop:
                        qty_laptop -= amount_output
                        print("Đã xuất kho Laptop thành công.")
                    else:
                        print("Không đủ hàng trong kho để xuất!")
                elif item_choice == "2":
                    if amount_output <= qty_phone:
                        qty_phone -= amount_output
                        print("Đã xuất kho Điện thoại thành công.")
                    else:
                        print("Không đủ hàng trong kho để xuất!")
                elif item_choice == "3":
                    if amount_output <= qty_tablet:
                        qty_tablet -= amount_output
                        print("Đã xuất kho Máy tính bảng thành công.")
                    else:
                        print("Không đủ hàng trong kho để xuất!")
            else:
                print("Loại hàng không hợp lệ. Quay lại menu chính.")

        case 4:
            print("\nDanh sách sản phẩm sắp hết hàng (Tồn kho dưới 5):")
            has_warning = False
            
            if qty_laptop < INVENTORY:
                print(f"- Laptop hiện tại chỉ còn: {qty_laptop}")
                has_warning = True
            if qty_phone < INVENTORY:
                print(f"- Điện thoại hiện tại chỉ còn: {qty_phone}")
                has_warning = True
            if qty_tablet < INVENTORY:
                print(f"- Máy tính bảng hiện tại chỉ còn: {qty_tablet}")
                has_warning = True
                
            if not has_warning:
                print("Tất cả các mặt hàng đều an toàn (>= 5).")

        case 5:
            print("\nĐã thoát hệ thống quản lý kho. Tạm biệt!")
            break

        case _:
            print("Chọn sai chức năng. Vui lòng chọn lại từ 1 đến 5!")