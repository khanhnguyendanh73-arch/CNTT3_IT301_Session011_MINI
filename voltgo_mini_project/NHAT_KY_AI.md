# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1  | Phần 2: tram_sac.py, tien_sac.py, do_hieu_nang.py, main.py, đánh giá ai_thong_ke.py |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}] → trả về 45; [] → trả về 0. | Cộng dồn chính xác trong một lượt duyệt O(n), không thay đổi ds_phien. |
| ai_bo_phien_xong | Sửa | Đầu vào có 2 phiên "xong" liên tiếp: [{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 15, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 20, "trang_thai": "dang_sac"}]. ai_bo_phien_xong trả về cả 51K-222.22 (sai) và làm biến đổi list đầu vào; hàm sửa bo_phien_xong chỉ trả về 51K-333.33 và giữ nguyên đầu vào. | Xoá phần tử ngay trong vòng lặp for làm chỉ số bị lệch nên bỏ sót phiên "xong" kế tiếp, làm hỏng ds_phien gốc và có độ phức tạp O(n^2). |
| ai_dem_luot | Sửa | Chạy thử với danh sách 1.000 và 4.000 biển số khác nhau (51K-000.00…): n=1000 mất 78.7 ms, n=4000 mất 1402.6 ms (tăng gấp 17.8 lần khi n tăng 4 lần). | Logic đếm đúng trên danh sách nhỏ nhưng tạo [cap[0] for cap in ket_qua] và gọi count() trong vòng lặp gây độ phức tạp O(n^2), quá chậm khi dữ liệu lớn. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- Trường hợp kiểm chứng 1 (kiểm tra kiểu dữ liệu pin_text trong TramSac.xe_den): Nếu chỉ viết isinstance(pin_text, int) hoặc int(pin_text) để kiểm tra phần trăm pin, Python xem bool là lớp con của int (isinstance(True, int) là True) và int(15.5) sẽ tự cắt phần thập phân thành 15 thay vì báo lỗi. Dữ liệu thử xe_den("51K-123.45", True) hoặc xe_den("51K-123.45", 15.5) sẽ lọt qua kiểm tra nếu thiếu nhánh chặn isinstance(pin_text, bool) và loại float; đã bổ sung kiểm tra tường minh để đều báo ValueError("Pin phải là số nguyên từ 0 đến 100").
- Trường hợp kiểm chứng 2 (hiển thị dòng Lịch sạc: ở chức năng 5–8 trong main.py): Khi nhập biển số không hợp lệ ở chức năng 5/6 hoặc đặt trùng lịch ở chức năng 5, chỉ được in Lỗi: <thông báo> mà không in kèm Lịch sạc: <ds>; trong khi chức năng 6 khi không tìm thấy xe (Lỗi: Không có lịch của xe này) vẫn in Lịch sạc: <ds>. Đã kiểm thử kịch bản nhập sai liên tiếp qua subprocess để xác nhận khớp từng dòng với mục 3.2 của SRS.
- Trường hợp kiểm chứng 3 (hàm tien_sac với kwh = 0 và bảng giá tuỳ biến): Kiểm tra với tien_sac(0) (= 0), tien_sac(35) (= 137500), và bảng giá tuỳ biến tien_sac(25, [(10, 3000), (10, 4000), (None, 5000)]) (= 95000) để bảo đảm hàm đệ quy không phụ thuộc vào bảng giá cố định BANG_GIA.
