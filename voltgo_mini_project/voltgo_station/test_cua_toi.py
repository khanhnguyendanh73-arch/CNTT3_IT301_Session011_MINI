"""Phần 1 (AI-0): bộ test tự viết cho ctdl.py và lich_sac.py (FR-01 – FR-03).
Chạy trong thư mục voltgo_station: python -m pytest -q
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.to_list() == []

    # dequeue và peek khi rỗng phải báo IndexError đúng thông báo
    for thao_tac in (q.dequeue, q.peek):
        da_bao_loi = False
        try:
            thao_tac()
        except IndexError as e:
            da_bao_loi = str(e) == "hàng đợi rỗng"
        assert da_bao_loi

    # 1 phần tử: lấy hết phải đặt lại head = tail = None để thêm lại hoạt động đúng
    q.enqueue("51K-111.11")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.peek() == "51K-111.11"
    assert q.dequeue() == "51K-111.11"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None

    # Thêm lại sau khi rỗng
    q.enqueue("51K-222.22")
    q.enqueue("51K-333.33")
    assert q.size() == 2
    assert q.peek() == "51K-222.22"
    assert q.to_list() == ["51K-222.22", "51K-333.33"]


def test_queue_roi_hang_cac_vi_tri_bien():
    q = LinkedQueue()
    assert q.roi_hang("X") is False

    # Rời phần tử duy nhất rồi thêm lại
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    q.enqueue("B")
    assert q.to_list() == ["B"]

    # Rời đầu, cuối, trùng lặp (chỉ bỏ đầu tiên), và không tồn tại
    q = LinkedQueue()
    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)

    # Không tồn tại
    assert q.roi_hang("Z") is False
    assert q.size() == 5

    # Rời đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "B", "D"]
    assert q.size() == 4
    assert q.peek() == "B"

    # Rời cuối và kiểm tra tail cập nhật đúng bằng cách enqueue tiếp
    assert q.roi_hang("D") is True
    assert q.to_list() == ["B", "C", "B"]
    assert q.size() == 3
    q.enqueue("E")
    assert q.to_list() == ["B", "C", "B", "E"]
    assert q.size() == 4

    # Giá trị xuất hiện nhiều lần: chỉ bỏ node đầu tiên
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B", "E"]
    assert q.size() == 3


def test_stack_rong_clear_va_ngoai_le():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0

    for thao_tac in (s.pop, s.peek):
        da_bao_loi = False
        try:
            thao_tac()
        except IndexError as e:
            da_bao_loi = str(e) == "ngăn xếp rỗng"
        assert da_bao_loi

    # Một phần tử rồi pop hết, sau đó push lại
    s.push(10)
    assert s.size() == 1
    assert s.peek() == 10
    assert s.pop() == 10
    assert s.is_empty() is True
    assert s.size() == 0

    # Clear khi có nhiều phần tử
    s.push(1)
    s.push(2)
    s.push(3)
    s.clear()
    assert s.is_empty() is True
    assert s.size() == 0

    da_bao_loi = False
    try:
        s.pop()
    except IndexError as e:
        da_bao_loi = str(e) == "ngăn xếp rỗng"
    assert da_bao_loi

    s.push(99)
    assert s.peek() == 99
    assert s.size() == 1


def test_lich_sac_rong_va_trung_lap():
    lich = LichSac()
    assert lich.ds_lich == []
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    da_bao_loi = False
    try:
        lich.dat_lich("51K-111.11")
    except ValueError as e:
        da_bao_loi = str(e) == "Xe đã có lịch sạc"
    assert da_bao_loi
    assert lich.ds_lich == ["51K-111.11"]

    # Đặt trùng thất bại không tạo thêm lịch sử hoàn tác
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() is None


def test_lich_sac_huy_cac_vi_tri_va_hoan_tac_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    lich.dat_lich("D")

    # Huỷ giữa (vị trí 1) và cuối (vị trí 2 sau khi bỏ B) và đầu (vị trí 0)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich.huy_lich("D") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich.huy_lich("A") is True
    assert lich.ds_lich == ["C"]

    # Hoàn tác theo đúng thứ tự ngược và khôi phục đúng vị trí
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A", "C"]
    assert lich.hoan_tac() == "D"
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C", "D"]

    # Làm lại lại các thao tác huỷ
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C", "D"]
    assert lich.lam_lai() == "D"
    assert lich.ds_lich == ["A", "C"]
    assert lich.lam_lai() == "A"
    assert lich.ds_lich == ["C"]
    assert lich.lam_lai() is None


def test_lich_sac_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A"]

    # Thao tác thất bại KHÔNG xoá _lam_lai
    assert lich.huy_lich("Z") is False
    da_bao_loi = False
    try:
        lich.dat_lich("A")
    except ValueError:
        da_bao_loi = True
    assert da_bao_loi
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]

    # Thao tác đặt mới thành công sau hoàn tác phải xoá _lam_lai
    assert lich.hoan_tac() == "B"
    lich.dat_lich("C")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["A", "C"]

    # Thao tác huỷ thành công sau hoàn tác cũng phải xoá _lam_lai
    assert lich.hoan_tac() == "C"
    assert lich.huy_lich("A") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A"]
