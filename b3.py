order_list = ["GE001", "GE002", "GE003"]

while True:
    print()
    print("===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    choice = int(choice)

    if choice < 1 or choice > 4:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index in range(len(order_list)):
                    print(f"{index + 1}. {order_list[index]}")

        # Thêm đơn
        case 2:
            new_order = input("Nhập mã đơn hàng mới: ")
            new_order = (new_order.strip().upper())
            order_list.append(new_order)
            print("Đã thêm đơn hàng:", new_order)

        # Xóa đơn
        case 3:
            delete_order = input("Nhập mã cần xóa: ")
            delete_order = (delete_order.strip().upper())
            if delete_order in order_list:
                order_list.remove(delete_order)
                print("Xóa thành công!")
            else:
                print("Không tìm thấy mã đơn hàng cần xóa!")

        # Thoát
        case 4:
            print("Thoát chương trình.")
            break