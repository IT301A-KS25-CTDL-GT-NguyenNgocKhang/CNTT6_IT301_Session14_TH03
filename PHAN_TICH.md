
# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng                                 | Dữ liệu nhập (kiểu)                                          | Kết quả in ra khi hợp lệ                                                          | Thông báo trong các bẫy                                                                                                                                         |
| ------------------------------------------- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `make_book()`                             | Không có                                                       | Dict gồm `orders`, `by_phone`, `next`; tạo 3 đơn mẫu                       | Không có bẫy                                                                                                                                                     |
| `parse_items(text)`                       | `text`: chuỗi các dòng thuốc, ngăn cách bằng dấu phẩy | List các tuple `(mã thuốc viết hoa, số lượng)`                               | Dòng sai dạng: `Dòng thuốc sai dạng: <phần sai>`; mã thuốc lặp: `Thuốc lặp trong đơn: <MÃ>`                                                       |
| `add_order(book, phone_text, items_text)` | `book`: dict; `phone_text`, `items_text`: chuỗi           | Mã đơn tiếp theo, ví dụ `DT0004`; cập nhật hai dict                         | Sai số điện thoại: `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`; dòng thuốc sai dạng hoặc thuốc lặp; đơn lỗi không tăng `next` |
| `orders_of(book, phone_text)`             | `book`: dict; `phone_text`: chuỗi                           | List mã đơn của khách theo thứ tự tạo                                         | `Khách <số> chưa có đơn`; số điện thoại có khoảng trắng được chuẩn hóa trước khi tra                                                          |
| `top_medicine(book, phone_text)`          | `book`: dict; `phone_text`: chuỗi                           | Tuple `(mã thuốc, tổng số lượng)`; bằng nhau lấy thuốc xuất hiện trước | `Khách <số> chưa có đơn` nếu khách không còn đơn                                                                                                      |
| `cancel_order(book, order_text)`          | `book`: dict; `order_text`: chuỗi mã đơn                 | Số điện thoại của đơn vừa hủy; xóa đơn khỏi hai dict                     | `Không có đơn <MÃ>` nếu mã không tồn tại hoặc đã hủy                                                                                                |

## 2. Luồng chương trình

1. Khởi tạo sổ bằng `make_book()`, gồm dict `orders` lưu chi tiết đơn, dict `by_phone` ánh xạ số điện thoại sang list mã đơn, và `next` lưu số thứ tự đơn kế tiếp.
2. Khi tạo đơn, chuẩn hóa và kiểm tra số điện thoại; phân tích toàn bộ dòng thuốc, kiểm tra định dạng, số lượng và mã trùng. Chỉ khi tất cả hợp lệ mới tạo mã đơn, ghi vào `orders`, thêm mã vào `by_phone` và tăng `next`.
3. Khi tra cứu, chuẩn hóa số điện thoại rồi dùng `by_phone.get(phone)` để lấy trực tiếp các mã đơn của khách. Chức năng thuốc mua nhiều nhất cộng số lượng từng mã thuốc qua các đơn theo thứ tự tạo; chỉ thay món đang dẫn đầu khi tổng mới lớn hơn để giữ món xuất hiện trước khi bằng nhau.
4. Khi hủy, chuẩn hóa mã đơn, tìm trong `orders`, xóa chi tiết đơn và xóa mã khỏi list của khách trong `by_phone`. Nếu khách không còn đơn thì xóa khóa số điện thoại.
5. Menu bắt lỗi `ValueError`, in thông báo và quay lại menu; lựa chọn 4 kết thúc chương trình.

## 3. Hai dict sau từng thao tác

Dữ liệu đơn được lưu theo dạng `mã đơn: {phone: số điện thoại, items: list (mã thuốc, số lượng)}`. Dict `by_phone` lưu `số điện thoại: list mã đơn`.

| Thao tác                                             | `orders`                                                                                                             | `by_phone`                                                   |
| ----------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------- |
| Sau `make_book()`                                   | `DT0001: (0912345678, [(PARA, 2), (VITC, 1)]); DT0002: (0987654321, [(AMOX, 1)]); DT0003: (0912345678, [(VITC, 3)])` | `0912345678: [DT0001, DT0003]; 0987654321: [DT0002]`         |
| Tra danh sách đơn của 0912345678                  | Không đổi                                                                                                           | Không đổi; kết quả `[DT0001, DT0003]`                   |
| Tra thuốc mua nhiều nhất của 0912345678           | Không đổi                                                                                                           | Không đổi; kết quả `(VITC, 4)`                          |
| Tạo đơn lỗi do `PARA` lặp                      | Không đổi                                                                                                           | Không đổi; `next` vẫn bằng 4                            |
| Tạo đơn lỗi do `AMOX 2` sai dạng               | Không đổi                                                                                                           | Không đổi; `next` vẫn bằng 4                            |
| Tạo đơn hợp lệ cho `0987 654 321`, `AMOX x2` | Thêm `DT0004: (0987654321, [(AMOX, 2)])`                                                                            | `0912345678: [DT0001, DT0003]; 0987654321: [DT0002, DT0004]` |
| Tra khách 0900000000 hoặc nhập lựa chọn phụ sai | Không đổi                                                                                                           | Không đổi                                                   |
| Hủy `DT0001`                                       | Còn `DT0002`, `DT0003`, `DT0004`                                                                                | `0912345678: [DT0003]; 0987654321: [DT0002, DT0004]`         |
| Hủy `DT0009` không tồn tại                      | Không đổi                                                                                                           | Không đổi                                                   |
| Tra lại danh sách đơn của 0912345678             | Không đổi                                                                                                           | Kết quả `[DT0003]`                                         |

## 4. Thời điểm tạo mã đơn; Big-O tra theo khách

Mã đơn chỉ được tạo **sau khi** số điện thoại và toàn bộ dòng thuốc đã được kiểm tra hợp lệ. Nếu tạo mã trước khi kiểm tra, một lần nhập sai sẽ làm `next` tăng dù không có đơn được lưu, khiến mã đơn bị nhảy. Trong cách làm này, lỗi dữ liệu không thay đổi `orders`, `by_phone` hoặc `next`.

`orders_of()` tra `by_phone` bằng khóa số điện thoại nên thao tác tìm list mã đơn có thời gian trung bình **O(1)** theo số lượng đơn toàn hệ thống, thay vì duyệt toàn bộ **O(N)** đơn trong list cũ. Hàm trả bản sao list mã của khách; nếu khách có r đơn thì chi phí sao chép kết quả là **O(r)**. Tổng chi phí là **O(1 + r)**, không phụ thuộc vào tổng N đơn ngoại trừ thao tác tra dict trung bình O(1).
