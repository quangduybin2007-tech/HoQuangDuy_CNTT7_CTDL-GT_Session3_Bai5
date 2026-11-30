# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

Nhật ký `logs` là danh sách các lượt `[mã thẻ, phút]`, trong đó mã thẻ có kiểu `str`, phút có kiểu `int` từ 0 đến 1439. Các lượt được xếp theo thời gian không giảm.

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Số lượt cần xem `k` (`int` dương) | In tối đa k lượt, mới nhất trước, ví dụ `1. 13:30 \| VT4096`. | `Lỗi: Số lượt phải là số nguyên dương` nếu k không hợp lệ. Nếu k lớn hơn n thì in tất cả. |
| 2 | Mã thẻ và giờ HH:MM (`str`) | Thêm lượt vào cuối nhật ký. Ví dụ: `Đã ghi lượt VT5000 lúc 14:00. Tổng 9 lượt.` | `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`; `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`; `Lỗi: Giờ quẹt không được sớm hơn lượt trước (13:30)` nếu lượt cuối là 13:30. Bằng giờ lượt cuối vẫn hợp lệ. |
| 3 (2 tra cứu) | Lựa chọn (`str`); mã thẻ (`str`) nếu chọn đếm lượt | Tra cứu 1: `Thẻ VT1024 quẹt 3 lượt.` Tra cứu 2: `Giờ đông nhất: 08:00-08:59 với 3 lượt.` | Mã thẻ sai: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`. Thẻ chưa quẹt trả 0 lượt; nếu các giờ có số lượt bằng nhau thì chọn giờ sớm hơn. Nhật ký rỗng khi tìm giờ: `Chưa có lượt quẹt.` Hai tra cứu với 200.000 lượt phải hoàn thành trong 3 giây. |
| 4 | Không cần nhập thêm; chương trình dùng n = 20.000, 40.000, 80.000 (`int`) | In bảng thời gian trung bình mỗi lần gọi của hai thao tác (ms) và tỉ lệ so với n trước. | Số đo thay đổi theo máy và tải hệ thống; không tính thời gian tạo nhật ký giả lập. |
| Menu chính, menu phụ | Lựa chọn (`str`); chính từ 1 đến 5, phụ từ 1 đến 2 | Thực hiện chức năng và quay lại menu chính. Chọn 5: `Đã lưu nhật ký. Tạm biệt!` rồi thoát. | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` Menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

```text
logs ← make_logs()
LẶP:
    In menu chính và đọc lựa chọn
    NẾU chọn 1:
        Đọc k, kiểm tra k là số nguyên dương
        Duyệt tối đa min(k, n) lượt từ cuối về đầu và in
    NGƯỢC LẠI NẾU chọn 2:
        Đọc mã thẻ và giờ HH:MM
        Chuẩn hóa mã thẻ, kiểm tra VT + 4 chữ số
        Kiểm tra định dạng và chuyển giờ thành phút
        Kiểm tra phút mới không nhỏ hơn phút của lượt cuối
        Nếu hợp lệ, thêm lượt vào cuối nhật ký và in xác nhận
    NGƯỢC LẠI NẾU chọn 3:
        In menu phụ và đọc lựa chọn tra cứu
        Nếu chọn 1:
            Đọc, chuẩn hóa và kiểm tra mã thẻ
            Duyệt nhật ký, đếm lượt có mã thẻ tương ứng và in
        Nếu chọn 2:
            Tạo mảng đếm gồm 24 phần tử bằng 0
            Với mỗi lượt, tăng bộ đếm tại vị trí phút DIV 60
            Tìm giờ có số lượt lớn nhất, ưu tiên giờ sớm hơn
            In kết quả
        Nếu lựa chọn phụ sai, in thông báo lỗi
    NGƯỢC LẠI NẾU chọn 4:
        Với mỗi n trong 20000, 40000, 80000:
            Tạo nhật ký giả lập bằng make_big_logs(n)
            Dùng timeit đo riêng hai thao tác tra cứu
            Tính ms mỗi lần gọi và tỉ lệ so với n trước
        In bảng kết quả
    NGƯỢC LẠI NẾU chọn 5:
        In thông báo tạm biệt và thoát
    NGƯỢC LẠI:
        In thông báo menu chính không hợp lệ
    Nếu dữ liệu nhập sai, in thông báo lỗi và trở lại menu
```

Hàm nghiệp vụ trong `quet_the.py` không gọi `input()` hoặc `print()`. Việc nhập, in và xử lý lỗi thuộc `main.py`. Dữ liệu sai không làm thay đổi nhật ký. Bản triển khai hiện tại giữ nhật ký trong bộ nhớ, chưa lưu ra tệp vì đề không quy định định dạng lưu trữ.

## 3. Big-O

Gọi n là số lượt trong nhật ký và k là số lượt cần xem. Mã thẻ và giờ có độ dài cố định.

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem k lượt gần nhất | O(min(k, n)) | O(1) ngoài kết quả; O(min(k, n)) nếu tính list trả về | Duyệt từ cuối danh sách, tối đa min(k, n) lượt. Hàm `latest` tạo list kết quả. |
| Ghi lượt mới | O(1) phân bổ | O(1) ngoài vùng lưu nhật ký | Chỉ kiểm tra mã, giờ và lượt cuối, sau đó `append`. Một lần cấp phát lại list có thể tốn O(n). |
| Đếm lượt một thẻ | O(n) | O(1) | Duyệt toàn bộ n lượt, chỉ dùng biến đếm và không tạo list phụ. |
| Tìm giờ đông nhất | O(n + 24) = O(n) | O(24) = O(1) | Duyệt n lượt và tìm giá trị lớn nhất trong 24 ô đếm cố định; duyệt giờ từ sớm đến muộn để ưu tiên giờ sớm khi bằng nhau. |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.13.5; Linux x86_64; AMD EPYC 9V74 80-Core Processor (môi trường kiểm thử tham khảo, không phải máy cá nhân của người học).

Đo thực tế bằng hàm `benchmark` trong `quet_the.py`: mỗi thao tác được gọi 10 lần bằng `timeit`, lấy tổng thời gian chia 10 rồi nhân 1000 để đổi sang ms/lần. Lặp lại 5 đợt, lấy trung vị của 5 kết quả cho mỗi thao tác. Không tính thời gian sinh dữ liệu.

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---:|---:|
| 20.000 | 0,729 | 0,769 |
| 40.000 | 1,476 (x2,02) | 1,567 (x2,04) |
| 80.000 | 2,911 (x1,97) | 3,214 (x2,05) |

Nhận xét:

- Khi n tăng gấp đôi, thời gian đếm lượt tăng khoảng 1,97–2,02 lần và thời gian tìm giờ đông nhất tăng khoảng 2,04–2,05 lần. Kết quả phù hợp với độ phức tạp O(n) của hai thao tác.
- Không kết luận từ một lần chạy vì tải CPU, tiến trình nền, bộ nhớ đệm và sai số đo có thể ảnh hưởng đến thời gian. Nên đo nhiều lần trong cùng điều kiện và lấy trung vị để giảm ảnh hưởng của kết quả bất thường.
- Với 200.000 lượt, đo trung bình 5 lần gọi cả hai thao tác mất khoảng 0,0169 giây mỗi lần, thấp hơn giới hạn 3 giây trên máy đo. Kết quả này không thay thế kiểm thử bằng `kiem_tra.py` chính thức.
- Để ghi số đo trên máy cá nhân, chạy `python main.py`, chọn chức năng 4 và cập nhật bảng cùng phiên bản Python, cấu hình máy thực tế.
