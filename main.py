"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    chon = input("Chọn: ").strip()
    if chon == "1":
        s = input("Mã vận đơn: ")
        try:
            ma = normalize(s)
            if is_valid(ma):
                print(f"Mã {ma} hợp lệ.")
            else:
                print(f"Mã {ma} sai chữ số kiểm tra.")
        except ValueError as e:
            print("Lỗi:", e)
    elif chon == "2":
        s = input("9 chữ số đầu: ").strip()
        if len(s) != 9 or not s.isdigit():
            print("Lỗi: Cần đúng 9 chữ số")
            return
        so = check_digit(s)
        print(f"Mã đầy đủ: JT{s}{so}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            check_menu()
        elif chon == "2":
            ma = input("Mã vận đơn: ")
            ten = input("Người nhận: ")
            try:
                don = receive(parcels, ma, ten)
                print(f"Đã nhận {don[0]} cho {don[1]}. Có {len(parcels)} đơn.")
            except ValueError as e:
                print("Lỗi:", e)
        elif chon == "3":
            s = input("Nhập các mã cách nhau bởi dấu phẩy: ").strip()
            if s == "":
                ds = []
            else:
                ds = s.split(",")
            sai = invalid_codes(ds)
            dung = len(ds) - len(sai)
            print(f"Hợp lệ {dung}/{len(ds)} mã.")
            if len(sai) > 0:
                print("Mã sai:", ", ".join(sai))
        elif chon == "4":
            for i in range(len(parcels)):
                print(f"{i + 1}. {parcels[i][0]} | {parcels[i][1]}")
        elif chon == "5":
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
