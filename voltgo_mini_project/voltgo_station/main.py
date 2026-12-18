"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        try:
            choose = input("Chọn chức năng (0-10): ").strip()
        except EOFError:
            break
        if choose == "0":
            print("Tạm biệt!")
            break
        try:
            if choose == "1":
                input_bien_so = input("Biển số: ")
                input_pin = input("Phần trăm pin: ")
                rows, bien_so = tram.xe_den(input_bien_so, input_)
                rows_name = "hàng ưu tiên" if rows == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bien_so} vào {rows_name}.")

            elif choose == "2":
                bien_so = tram.goi_xe()
                if bien_so is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bien_so} vào trụ sạc.")

            elif choose == "3":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if tram.roi_rows(bien_so):
                    print(f"Xe {bien_so} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            elif choose == "4":
                u_list = tram.rows_uu_tien.to_list()
                t_list = tram.rows_thuong.to_list()
                print(f"Ưu tiên ({len(u_list)}): {noi(u_list)}")
                print(f"Thường ({len(t_list)}): {noi(t_list)}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")

            elif choose == "5":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif choose == "6":
                bien_so = chuan_hoa_bien_so(input("Biển số: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã huỷ lịch của {bien_so}.")
                else:
                    print("Lỗi: Không có lịch của xe này")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif choose == "7":
                bien_so = lich.hoan_tac()
                if bien_so is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif choose == "8":
                bien_so = lich.lam_lai()
                if bien_so is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bien_so}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif choose == "9":
                input_kwh = input("Số kWh: ").strip()
                try:
                    kwh = int(input_kwh)
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                if kwh < 1 or kwh > 200:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")

            elif choose == "10":
                ket_qua = do_goi_het([20000, 40000, 80000])
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
