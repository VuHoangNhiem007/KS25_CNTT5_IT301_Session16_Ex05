"""Chương trình menu dòng lệnh kiểm tra tài khoản cảnh báo VietinBank. Chạy: python main.py"""
from danh_sach_den import make_blacklist, build_index, check_transfer, add_to_blacklist, screen_batch, bench

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETINBANK - CẢNH BÁO TÀI KHOẢN =====")
    print("1. Kiểm tra giao dịch")
    print("2. Thêm tài khoản cảnh báo")
    print("3. Kiểm tra một lô tài khoản")
    print("4. Đo tra cứu list và set")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    # Tạo danh sách cảnh báo và set tra cứu.
    blacklist = make_blacklist()
    index = build_index(blacklist)

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            account = input("Tài khoản nhận: ")
            amount = input("Số tiền: ")

            try:
                result = check_transfer(index, account, amount)
                print(result)
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "2":
            account = input("Tài khoản cần thêm: ")

            try:
                result = add_to_blacklist(index, account)
                print(f"Đã thêm {result}. Danh sách có {len(index)} tài khoản.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            batch = input("Nhập các tài khoản cách nhau dấu phẩy: ")

            try:
                blocked, total, blocked_accounts = screen_batch(index, batch)

                if blocked_accounts:
                    print(f"Chặn {blocked}/{total}: {', '.join(blocked_accounts)}")
                else:
                    print(f"Chặn {blocked}/{total}: không có")

            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("n | list (ms) | set (ms)")

            # Chạy đo thời gian với ba kích thước dữ liệu.
            results = bench(SIZES)

            for n, list_ms, set_ms in results:
                print(f"{n} | {list_ms:.2f} | {set_ms:.2f}")

        elif choice == "5":
            print("Đã đóng công cụ kiểm tra. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()