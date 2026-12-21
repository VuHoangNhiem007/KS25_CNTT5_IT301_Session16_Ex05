"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    # Xóa dấu cách và dấu gạch trong số tài khoản.
    account = text.replace(" ", "").replace("-", "")

    # Kiểm tra độ dài và chỉ chứa chữ số.
    if not (9 <= len(account) <= 14) or not account.isdigit():
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")

    return account


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    # Chuẩn hóa tất cả tài khoản và đưa vào set.
    return {normalize_account(account) for account in accounts}


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    # Chuẩn hóa tài khoản nhận.
    account = normalize_account(account_text)

    # Kiểm tra số tiền là số nguyên từ 10.000 trở lên.
    # Kiểm tra số tiền phải là chuỗi chữ số hợp lệ.
    amount_text = amount_text.strip()

    if not amount_text.isdigit():
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    amount = int(amount_text)

    if amount < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")
    
    # Kiểm tra tài khoản có trong danh sách cảnh báo không.
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"

    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    # Chuẩn hóa tài khoản trước khi thêm.
    account = normalize_account(account_text)

    # Không cho phép thêm tài khoản đã tồn tại.
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")

    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    # Tách các tài khoản theo dấu phẩy.
    accounts = batch_text.split(",")

    blocked_accounts = []

    # Kiểm tra từng tài khoản theo thứ tự nhập.
    for item in accounts:
        account = normalize_account(item.strip())

        if account in index:
            blocked_accounts.append(account)

    return len(blocked_accounts), len(accounts), blocked_accounts


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    results = []

    for n in sizes:
        # Dựng dữ liệu ngoài phần đo thời gian.
        accounts = [str(1000000000000 + i) for i in range(n)]
        account_set = set(accounts)

        # Tạo các truy vấn ngoài phần đo thời gian.
        search_values = [accounts[-1] for _ in range(queries)]

        # Chỉ đo thao tác in trên list.
        list_time = timeit.timeit(
            lambda: [value in accounts for value in search_values],
            number=1
        )

        # Chỉ đo thao tác in trên set.
        set_time = timeit.timeit(
            lambda: [value in account_set for value in search_values],
            number=1
        )

        results.append((n, list_time * 1000, set_time * 1000))

    return results