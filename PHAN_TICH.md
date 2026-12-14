# Phân tích và thiết kế: màn hình bếp Jollibee

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem màn hình | Chọn `1` | In mã và món theo thứ tự từ cũ đến mới, sau đó in `Đang hiện 5/6 đơn` nếu có 5 đơn. | Khi hết đơn, in `Đang hiện 0/6 đơn`. |
| 2. Thêm đơn | Tên món (chuỗi) | Ví dụ `Đã thêm JB006: Cơm gà sốt cay.` | Nếu đã đủ 6 đơn, in thêm mã đơn cũ nhất, ví dụ `JB001 rời màn hình.` Nếu tên trống hoặc dài hơn 40 ký tự sau khi bỏ khoảng trắng hai đầu, in `Lỗi: Tên món phải có từ 1 đến 40 ký tự` và không cấp mã. |
| 3. Bếp làm xong đơn | Mã đơn (chuỗi) | Nhập `jb004` thì xóa đơn và in `Đã xong JB004: Gà giòn 1 miếng.` | Nếu đơn không còn, in `Lỗi: Đơn JB004 không có trên màn hình`. |
| 4. Đo thời gian | Chọn `4`. Có sẵn m = 20.000 và N = 1.000, 2.000, 4.000 (số nguyên). | In thời gian chạy của ba cách theo mili giây. | Nếu m nhỏ hơn N, cả ba cách đều giữ đủ m phần tử theo thứ tự ban đầu. |
| 5. Thoát | Chọn `5` | In `Bếp đóng ca. Tạm biệt!` rồi dừng. | Không có. |

Nếu chọn sai, chương trình in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu.

## 2. Luồng chương trình

1. Tạo màn hình có sẵn 5 đơn rồi in menu.
2. Đọc lựa chọn và dùng `match case` để chạy chức năng tương ứng.
3. Khi thêm, kiểm tra tên món rồi cấp mã mới. Nếu màn hình đã đủ 6 đơn, lưu lại đơn đầu để báo cho bếp. Khi thêm vào cuối, `deque` tự bỏ đơn đầu.
4. Khi bếp làm xong, bỏ khoảng trắng hai đầu mã, đổi sang chữ hoa rồi tìm và xóa đơn. Lúc này màn hình còn chỗ nên thêm một đơn mới sẽ không làm đơn khác rời màn hình.
5. Xử lý xong hoặc gặp lỗi nhập liệu thì quay lại menu. Chọn 5 để thoát.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| `del items[0]` | O(N) khi đầy vì phải dời các phần tử còn lại sang trái. | O(m × N) |
| Cắt lát | O(N) vì phải sao chép tối đa N phần tử sang list mới. | O(m × N) |
| `deque(maxlen=N)` | O(1) vì chỉ thêm ở cuối và bỏ ở đầu khi đầy. | O(m) |

Đo ở chức năng 4 với 20.000 lần thêm trên Windows 11, Intel Core i7-13620H, Python 3.12.10.

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | 2,1 | 30,5 | 0,5 |
| 2.000 | 65,8 | 61,5 | 0,4 |
| 4.000 | 118,8 | 121,3 | 0,4 |

Lấy thời gian hàng sau chia cho hàng trước, ta được kết quả khi N gấp đôi.

| N thay đổi | `del items[0]` | Cắt lát | `deque` |
|---|---|---|---|
| 1.000 lên 2.000 | 31,33 lần | 2,02 lần | 0,80 lần |
| 2.000 lên 4.000 | 1,81 lần | 1,97 lần | 1,00 lần |

Thời gian cắt lát tăng khoảng 2 lần, còn `deque` gần như không đổi. Với `del items[0]`, thời gian tăng mạnh ở lần gấp đôi đầu tiên. O(N) mô tả số phần tử cần dời khi đầy, nên thời gian đo trên máy không nhất thiết tăng đúng 2 lần.

## 4. finish và kết luận

`finish` tìm đơn theo mã rồi dùng `remove` để xóa. Trường hợp xấu nhất mất O(N). Màn hình chỉ có 6 đơn nên tìm và xóa vẫn nhanh.

Nếu có 100.000 đơn và thường xuyên xóa theo mã, việc duyệt từng đơn sẽ chậm. Có thể dùng `dict` với mã đơn làm khóa để tìm và xóa theo mã nhanh hơn.

Với màn hình Jollibee, chọn `deque(maxlen=6)` vì thêm đơn mới nhanh và khi đầy thì đơn cũ nhất tự rời màn hình.
