qty_laptop = 0
qty_phone = 0
qty_tablet = 0
while True:
    print("\nMENU")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    try:
        choose = int(input("Nhập lựa chọn của bạn: "))
        if choose == 1:
            print("\nBÁO CÁO TỒN KHO")
            print(f"Laptop ({qty_laptop}): ", end="")
            for i in range(qty_laptop):
                print("*", end="")
            print()
            print(f"Phone ({qty_phone}): ", end="")
            for i in range(qty_phone):
                print("*", end="")
            print()
            print(f"Tablet ({qty_tablet}): ", end="")
            for i in range(qty_tablet):
                print("*", end="")
            print()
        elif choose == 2:
            print("\n1. Laptop")
            print("2. Phone")
            print("3. Tablet")
            product_in = int(input("Chọn mặt hàng cần nhập: "))
            while True:
                qty_in = int(input("Nhập số lượng cần thêm: "))
                if qty_in < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    continue
                break
            if product_in == 1:
                qty_laptop += qty_in
                print("Nhập laptop thành công!")
            elif product_in == 2:
                qty_phone += qty_in
                print("Nhập phone thành công!")
            elif product_in == 3:
                qty_tablet += qty_in
                print("Nhập tablet thành công!")
            else:
                print("Mặt hàng không hợp lệ!")
        elif choose == 3:
            print("\n1. Laptop")
            print("2. Phone")
            print("3. Tablet")
            product_out = int(input("Chọn mặt hàng cần xuất: "))
            while True:
                qty_out = int(input("Nhập số lượng cần xuất: "))
                if qty_out < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                    continue
                break
            if product_out == 1:
                if qty_out > qty_laptop:
                    print("Không đủ hàng")
                else:
                    qty_laptop -= qty_out
                    print("Xuất laptop thành công!")
            elif product_out == 2:
                if qty_out > qty_phone:
                    print("Không đủ hàng")
                else:
                    qty_phone -= qty_out
                    print("Xuất phone thành công!")
            elif product_out == 3:
                if qty_out > qty_tablet:
                    print("Không đủ hàng")
                else:
                    qty_tablet -= qty_out
                    print("Xuất tablet thành công!")
            else:
                print("Mặt hàng không hợp lệ!")
        elif choose == 4:
            print("\nCẢNH BÁO")
            if qty_laptop < 10:
                print(
                    f"[CẢNH BÁO] Laptop sắp hết "
                    f"(Chỉ còn {qty_laptop} sản phẩm)"
                )
            if qty_phone < 10:
                print(
                    f"[CẢNH BÁO] Phone sắp hết "
                    f"(Chỉ còn {qty_phone} sản phẩm)"
                )
            if qty_tablet < 10:
                print(
                    f"[CẢNH BÁO] Tablet sắp hết "
                    f"(Chỉ còn {qty_tablet} sản phẩm)"
                )
        elif choose == 5:
            print("Thoát chương trình")
            break
        else:
            print("Lựa chọn không hợp lệ!")
    except ValueError:
        print("Vui lòng nhập đúng định dạng số!")