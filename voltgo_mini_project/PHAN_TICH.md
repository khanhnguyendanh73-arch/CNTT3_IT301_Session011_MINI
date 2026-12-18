# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Chu Đoàn Nguyên
- **Lớp:** B25DTCN195
- **Link repository:** (Sinh viên tự điền)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel(R) Core(TM) i3-7020U CPU @ 2.30GHz, Microsoft Windows 10 (10.0.19045), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue (danh sách liên kết đơn có head, tail, _size) | enqueue: O(1), dequeue: O(1), size: O(1) | Đảm bảo vào trước ra trước (FIFO) và giữ dequeue ở mức O(1) nhờ con trỏ head, tail tự cài bằng Node theo ràng buộc C-02. | list của Python: pop(0) tốn O(n) do phải dịch toàn bộ phần tử còn lại sang trái. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue (hang_uu_tien, hang_thuong) kết hợp biến đếm _lien_tiep | goi_xe: O(1) | Tách rõ hai mức ưu tiên theo FIFO nội bộ và kiểm soát được tỷ lệ tối đa 3 xe ưu tiên liên tiếp để không bỏ quên xe thường. | Một hàng đợi duy nhất hoặc list chèn giữa: phải duyệt/dịch phần tử khi chèn xe ưu tiên, tốn O(n). |
| Xe rời hàng chờ (FR-07) | Duyệt tuyến tính trên LinkedQueue (roi_hang) | roi_hang: O(n) | Giữ nguyên cấu trúc danh sách liên kết đơn theo C-02 và không dùng dict/set theo C-03; chỉ cần cập nhật head, tail khi xoá ở đầu/cuối. | dict/set hỗ trợ tra cứu nhanh O(1): bị cấm theo ràng buộc C-03. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list (ds_lich) + hai LinkedStack (_lich_su, _lam_lai) | dat_lich: O(n) (kiểm tra trùng), huy_lich: O(n), hoan_tac: O(1) cho "dat" / O(n) cho "huy", lam_lai: O(1) cho "dat" / O(n) cho "huy" | Lưu danh sách lịch theo thứ tự lượt và dùng cơ chế LIFO của hai LinkedStack để đảo ngược và lặp lại chính xác từng thao tác. | Lưu bản sao toàn bộ ds_lich mỗi lần thao tác: tốn O(n) bộ nhớ cho mỗi bước trong lịch sử. |
| Danh sách 5 xe vừa gọi (FR-06) | collections.deque(maxlen=5) | append: O(1) | Tự động giữ tối đa 5 xe gần nhất theo thứ tự cũ trước – mới sau mà không cần tự xoá thủ công khi đầy. | list kết hợp pop(0) khi vượt quá 5 phần tử: rườm rà hơn và phải quản lý giới hạn độ dài bằng tay. |
| Tính tiền theo bậc (FR-08) | Danh sách tuple bang_gia kết hợp hàm đệ quy tien_sac | tien_sac: O(k) với k là số bậc giá | Đáp ứng đúng yêu cầu dùng đệ quy trên các bậc giá, không dùng vòng lặp hay sum/map/reduce. | Vòng lặp for/while: bị cấm trực tiếp theo yêu cầu FR-08. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Gắn node mới vào sau self.tail và cập nhật tail, _size trong số bước cố định. |
| LinkedQueue.dequeue | O(1) | Lấy giá trị tại self.head và dời head sang head.next trong số bước cố định. |
| LinkedQueue.roi_hang | O(n) | Trong trường hợp xấu nhất phải duyệt qua toàn bộ n node của hàng đợi để tìm value. |
| LichSac.huy_lich | O(n) | Tìm chỉ số của biển số trong ds_lich và pop(vi_tri) đều tốn thời gian tuyến tính O(n). |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Phải gọi ds_lich.insert(vi_tri, bien_so) nên cần dịch tối đa n phần tử sang phải. |
| TramSac.xe_den | O(n) | Cần duyệt cả hang_uu_tien và hang_thuong để kiểm tra biển số đã tồn tại chưa trước khi enqueue. |
| TramSac.goi_xe | O(1) | Chỉ kiểm tra rỗng, so sánh _lien_tiep, gọi dequeue() ở đầu một trong hai hàng và append() vào gan_day. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 60.4 | 7.7 | 2.8
40000 | 296.1 | 16.4 | 6.7
80000 | 1626.1 | 180.5 | 20.8


Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Khi n tăng gấp đôi (20.000 → 40.000 → 80.000), list.pop(0) tăng khoảng 4,9 lần và 5,5 lần (tiệm cận quy luật O(n^2) cho n lần gọi vì mỗi lần pop(0) phải dịch O(n) phần tử). Trong khi đó, deque.popleft() tăng khoảng 2,4 lần và 3,1 lần (tuyến tính O(n) nhờ cấu trúc khối hai đầu cài bằng C), còn LinkedQueue.dequeue() tăng khoảng 2,1 lần từ 20.000 lên 40.000 (và tăng mạnh hơn ở 80.000 chủ yếu do chi phí cấp phát/thu hồi bộ nhớ Python cho số lượng lớn node). Với hệ thống VoltGo thực tế, nên dùng collections.deque (hoặc LinkedQueue tự cài trong bài học thuật toán) và tuyệt đối tránh list.pop(0).

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt một lượt danh sách các phiên sạc để cộng dồn phien["kwh"], trả về 0 khi rỗng và không làm thay đổi danh sách đầu vào. |
| ai_bo_phien_xong | Sai | O(n^2) | Gọi ds_phien.remove(phien) trực tiếp trên danh sách đang duyệt nên vừa làm hỏng dữ liệu gốc, vừa bỏ sót phần tử "xong" đứng ngay sau một phần tử "xong" vừa bị xoá. |
| ai_dem_luot | Đúng chức năng, chưa đạt hiệu năng | O(n^2) | Cho kết quả đúng thứ tự xuất hiện đầu tiên nhưng ở mỗi phần tử đều quét lại ket_qua ([cap[0] for cap in ket_qua]) và gọi ds_bien_so.count(bs), dẫn đến độ phức tạp O(n^2) khi dữ liệu lớn. |
