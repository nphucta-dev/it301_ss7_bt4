# Bài 4: Ahamove Route CLI

## 1. Phân tích và thiết kế

Lộ trình là list tên điểm dừng. Vị trí người dùng nhập bắt đầu từ 1; chỉ số nội bộ bắt đầu từ 0. Các hàm nghiệp vụ sửa trực tiếp list, trả kết quả hoặc phát sinh ValueError; CLI chịu trách nhiệm nhập, xuất và bắt lỗi.

| Chức năng | Input | Output và trường hợp biên |
|---|---|---|
| Xem | Lộ trình | Chuỗi đánh số, nối bằng ` -> `; rỗng: thông báo lộ trình rỗng |
| Chèn | Vị trí 1..n+1, tên không trống | Số điểm dịch; chèn đầu n, cuối 0; sai vị trí hoặc tên báo lỗi, không sửa list |
| Xóa | Vị trí 1..n | Tên bị xóa và số điểm dịch; cuối 0; rỗng hoặc sai vị trí báo lỗi |
| Đảo | Lộ trình | Số lần đổi chỗ; rỗng hoặc một điểm trả 0 |
| Xoay | k thuộc 1..n | Số lần đổi chỗ; k=1 giữ nguyên, k=n đưa điểm cuối lên đầu; list rỗng với k=1 trả 0, k khác báo lỗi |
| Thoát | Lựa chọn 5 | Kết thúc vòng lặp |

Menu sai, menu phụ sai, vị trí không phải số nguyên: thông báo lỗi và tiếp tục vòng lặp. Lộ trình 200.000 điểm dùng thuật toán tuyến tính, không tạo bản sao.

### Luồng chương trình

1. Khởi tạo make_route(), lặp in menu chính.
2. Đọc lựa chọn; xem, chèn, xóa hoặc mở menu phụ.
3. Chèn: kiểm tra dữ liệu, thêm một ô cuối, dịch từ cuối về vị trí chèn, gán tên.
4. Xóa: kiểm tra, lưu tên, dịch từ vị trí xóa về phía cuối theo chiều tăng chỉ số, xóa ô cuối.
5. Đảo: hai chỉ số tiến về giữa, mỗi vòng đổi chỗ một cặp.
6. Xoay: nếu k=1 trả 0; nếu không đảo đoạn trước k, đoạn từ k và toàn bộ.
7. In kết quả hoặc bắt ValueError và in lỗi; quay về menu. Lựa chọn 5 kết thúc.

## 2. Chi phí dịch

Với n điểm ban đầu, i là vị trí 1-based, m là vị trí giữa hợp lệ (ví dụ m = (n+1)//2 với n >= 1).

| Vị trí | Chèn: số dịch | Xóa: số dịch |
|---|---:|---:|
| Đầu (1) | n | n-1 |
| Giữa (m) | n-m+1 | n-m |
| Cuối | 0 (i=n+1) | 0 (i=n) |

Chèn có n-i+1 lần dịch, xóa n-i lần dịch. Đầu và giữa O(n), cuối O(1) theo chi phí dịch; append có chi phí O(1) trung bình khấu hao, đôi lúc Python cấp phát lại. Bộ nhớ phụ thuật toán O(1), không tính dung lượng lưu trữ của chính list. Dịch chèn từ phải sang trái tránh ghi đè; dịch xóa từ trái sang phải để đọc phần tử kế tiếp trước khi ghi đè. Xóa ô cuối không dịch phần tử nào.

## 3. Chạy tay rotate_route với k=3

Ký hiệu A=Kho Quận 1, B=Chợ Bến Thành, C=Nhà thờ Đức Bà, D=Landmark 81, E=Thảo Điền.

| Bước | List | Đổi chỗ |
|---|---|---:|
| Ban đầu | A B C D E | 0 |
| Đảo đoạn 0..1 | B A C D E | 1 |
| Đảo đoạn 2..4 | B A E D C | 1 |
| Đảo đoạn 0..4 | C D E A B | 2 |
| Tổng | C D E A B | 4 |

Gọi X là đoạn trước k, Y là đoạn còn lại. Sau hai lần đảo được reverse(X) + reverse(Y). Đảo toàn bộ sẽ đổi thứ tự hai đoạn và khôi phục thứ tự nội bộ, thu được Y + X.

Với a=k-1, b=n-a, số lần đổi chỗ là floor(a/2)+floor(b/2)+floor(n/2) khi k>1; k=1 trả 0 nhờ tối ưu. Tổng không vượt n, thời gian O(n), bộ nhớ phụ O(1). Đảo toàn bộ riêng lẻ cần floor(n/2) lần đổi chỗ. Cắt lát và nối list cũng O(n) thời gian nhưng cần O(n) bộ nhớ phụ. Ba lần đảo không tạo list mới.

## 4. Kiểm thử

Chạy `python kiem_tra.py`. Bộ kiểm thử tự xây dựng gồm 6 nhóm, có kiểm tra CLI bằng subprocess và giới hạn 2 giây cho 200.000 điểm. Do chưa có file khung và bộ chấm gốc, chữ ký hàm, quy ước chỉ số và các thông báo chưa xuất hiện trong đề được tự xác định.
