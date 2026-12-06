# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | chọn 1 hoặc 2, nhập mã hoặc 9 số (str) | báo mã đúng / sai, hoặc in ra mã đầy đủ JT... | nhập sai dạng thì báo Lỗi: Mã vận đơn phải gồm JT và 10 chữ số, sai 9 số báo Lỗi: Cần đúng 9 chữ số |
| 2 | mã vận đơn, tên người nhận (str) | Đã nhận MÃ cho TÊN. Có n đơn. | mã sai, trùng mã hay quên nhập tên đều báo Lỗi và không thêm đơn |
| 3 | nhiều mã cách nhau dấu phẩy (str) | Hợp lệ a/n mã. và danh sách Mã sai | nếu đúng hết thì không in dòng Mã sai |
| 4 | không nhập | in các đơn đã nhận | không có |
| Menu | số 1-5 hoặc 1-2 (str) | chạy đúng mục đã chọn, bấm 5 để thoát | chọn sai báo Lựa chọn không hợp lệ |

## 2. Luồng chương trình

Mở lên sẽ tạo sẵn 3 đơn mẫu, rồi hiện menu cho chọn từ 1 đến 5. Chọn mục nào thì gọi hàm làm mục đó, nhập sai dữ liệu thì in lỗi rồi quay lại menu chứ không tắt chương trình. Bấm 5 thì thoát.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| clean | chuỗi rỗng thì trả về "" | bỏ dấu cách với gạch ngang, còn lại viết hoa chữ đầu rồi nối với phần sau | chuỗi cứ cắt bớt từng chữ một sẽ hết |
| luhn_sum | chuỗi rỗng thì trả về 0 | lấy số cuối tính theo luật Luhn rồi cộng với phần số bên trái | cắt dần từng số cuối sẽ về rỗng |
| invalid_codes | list rỗng thì trả về [] | xem mã đầu có sai không, nếu sai thì giữ lại rồi nối với kết quả phần còn lại | list cứ bớt dần từng phần tử sẽ rỗng |

Chạy tay luhn_sum("8402193752", False):

| Tầng | Chữ số | Gấp đôi? | Giá trị cộng |
|---|---|---|---|
| 1 | 2 | Không | 2 |
| 2 | 5 | Có (10 - 9) | 1 |
| 3 | 7 | Không | 7 |
| 4 | 3 | Có | 6 |
| 5 | 9 | Không | 9 |
| 6 | 1 | Có | 2 |
| 7 | 2 | Không | 2 |
| 8 | 0 | Có | 0 |
| 9 | 4 | Không | 4 |
| 10 | 8 | Có (16 - 9) | 7 |

Cộng hết lại ra 40, chia hết cho 10 nên mã đúng.

## 4. Chi phí chép chuỗi khi cắt text[1:]

Mỗi lần cắt text[1:] là tạo ra chuỗi mới dài n - 1, rồi n - 2, ..., đến 1. Cộng lại tổng số ký tự phải chép là n * (n - 1) / 2, nên tốn O(n^2).
