# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| Kiểm tra giao dịch | Tài khoản nhận, số tiền | CHẶN nếu tài khoản có trong set; nếu không thì cho phép chuyển | Tài khoản sai định dạng hoặc số tiền không hợp lệ |
| Thêm tài khoản | Tài khoản nhận | Thêm tài khoản vào set và trả về số đã chuẩn hóa | Tài khoản sai định dạng hoặc đã tồn tại |
| Kiểm tra một lô | Chuỗi tài khoản cách nhau dấu phẩy | Số tài khoản bị chặn, tổng số tài khoản và danh sách bị chặn theo thứ tự nhập | Có tài khoản sai định dạng |
| Đo thời gian | Các kích thước dữ liệu và số lần truy vấn | Thời gian tra cứu list và set bằng timeit | Không có |
| Thoát | Lựa chọn 5 | In thông báo kết thúc chương trình | Không có |

### Các trường hợp đặc biệt

- Tài khoản có dấu cách hoặc dấu gạch được chuẩn hóa bằng cách loại bỏ các ký tự này.
- Tài khoản phải có từ 9 đến 14 chữ số.
- Tài khoản chứa chữ cái, rỗng, quá ngắn hoặc quá dài đều bị từ chối.
- Số tiền phải là số nguyên từ 10.000 trở lên.
- Không cho phép thêm tài khoản đã tồn tại trong danh sách cảnh báo.
- Khi kiểm tra một lô, các tài khoản bị chặn được giữ nguyên thứ tự nhập.
- Nếu một tài khoản trong lô không hợp lệ, hàm báo ValueError.

## 2. Luồng chương trình

1. Gọi make_blacklist() để tạo danh sách tài khoản cảnh báo mẫu.
2. Gọi build_index() để chuẩn hóa và chuyển danh sách thành set.
3. Hiển thị menu chính.
4. Người dùng chọn chức năng:
   - Chọn 1: Nhập tài khoản và số tiền, gọi check_transfer().
   - Chọn 2: Nhập tài khoản, gọi add_to_blacklist().
   - Chọn 3: Nhập danh sách tài khoản, gọi screen_batch().
   - Chọn 4: Gọi bench() để đo thời gian tra cứu list và set.
   - Chọn 5: Thông báo kết thúc và thoát chương trình.
5. Nếu xảy ra ValueError, in thông báo lỗi và tiếp tục vòng lặp.
6. Nếu nhập lựa chọn không hợp lệ, thông báo và hiển thị lại menu.

Các hàm nghiệp vụ trong danh_sach_den.py chỉ xử lý dữ liệu, không gọi input() hoặc print().

## 3. Số đo trên máy tính

Chương trình sử dụng timeit để đo thời gian tìm kiếm trên list và set.

Các kích thước dữ liệu:
- 10.000 tài khoản.
- 20.000 tài khoản.
- 40.000 tài khoản.

Mỗi kích thước thực hiện 2.000 lần tra cứu.

Dữ liệu được tạo trước khi bắt đầu đo. Trong thời gian đo chỉ thực hiện thao tác kiểm tra `in`.

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---|---:|---:|---|
| 10.000 | Chạy chương trình để lấy số đo | Chạy chương trình để lấy số đo | Mốc ban đầu |
| 20.000 | Chạy chương trình để lấy số đo | Chạy chương trình để lấy số đo | So với 10.000 |
| 40.000 | Chạy chương trình để lấy số đo | Chạy chương trình để lấy số đo | So với 20.000 |

Thời gian thực tế phụ thuộc vào máy tính và môi trường chạy Python.

## 4. Big-O của phép in trên list và set

### List

- Kiểm tra một phần tử bằng `in` trên list có độ phức tạp O(n) trong trường hợp xấu nhất.
- Python phải lần lượt kiểm tra các phần tử cho đến khi tìm thấy hoặc hết danh sách.
- Tra cứu q tài khoản trên list có độ phức tạp O(q * n).

### Set

- Kiểm tra một phần tử bằng `in` trên set có độ phức tạp trung bình O(1).
- Set sử dụng bảng băm để xác định vị trí phần tử.
- Tra cứu q tài khoản trên set có độ phức tạp trung bình O(q).

### So sánh

| Thao tác | List | Set |
|---|---|---|
| Tra cứu một tài khoản | O(n) | O(1) trung bình |
| Tra cứu q tài khoản | O(q * n) | O(q) trung bình |
| Thêm tài khoản | Không thuận tiện để kiểm tra trùng | O(1) trung bình |

## 5. Kết luận gửi ban quản lý

Nên sử dụng set để lưu danh sách tài khoản cảnh báo.

Lý do:

- Tra cứu tài khoản nhanh hơn đáng kể so với list khi dữ liệu lớn.
- Thời gian tra cứu trung bình của set gần như không tăng theo số lượng tài khoản.
- Set tự động loại bỏ phần tử trùng lặp.
- Phù hợp với hệ thống phải kiểm tra hàng triệu giao dịch mỗi ngày.

Khi số lượng tài khoản tăng gấp đôi, thời gian tìm kiếm trên list có xu hướng tăng gần gấp đôi trong trường hợp tìm kiếm ở cuối danh sách. Trong khi đó, thời gian tra cứu trên set thường thay đổi rất ít.

Vì vậy, chuyển từ list sang set là giải pháp phù hợp cho hệ thống kiểm tra tài khoản cảnh báo VietinBank.